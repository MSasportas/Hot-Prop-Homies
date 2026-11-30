"""kill_gate.py: live-rule kill-gate monitor. Checks thresholds and alerts Matt via Discord."""
import json
import os
import urllib.error
import urllib.request

import common
import record

# First 50 live bets; after that, the late thresholds apply
THRESHOLDS_EARLY = {"roi_pct": -15.0, "consec_l": 8, "n_cutoff": 50}
THRESHOLDS_LATE  = {"roi_pct":  -5.0, "consec_l": 10}
# Tighter thresholds for auto-promoted rules (promoted via lab_retire)
THRESHOLDS_EARLY_AUTO = {"roi_pct": -10.0, "consec_l": 5, "n_cutoff": 50}
THRESHOLDS_LATE_AUTO  = {"roi_pct":  -3.0, "consec_l": 7}
# Second, harder threshold for full removal of a suspended auto-promoted rule
THRESHOLDS_FULL_REMOVE = {"roi_pct": -10.0, "consec_l": 15}
ALERT_REPEAT_H = 24
TIMEOUT = 5

# JSON Pointer path to the live rule block in rules.json
RULE_PATH = "/ops/gap_guard"


def _get_auto_promoted_event(sport_dir, rule_id):
    """Return the auto_promoted archive event for rule_id, or None."""
    base = sport_dir or getattr(common, "ROOT", None)
    if not base or not rule_id:
        return None
    arch = os.path.join(base, "config", "lab_retired.jsonl")
    try:
        with open(arch, encoding="utf-8") as fh:
            for line in fh:
                try:
                    ev = json.loads(line.strip())
                    if ev.get("event") == "auto_promoted" and ev.get("rule") == rule_id:
                        return ev
                except (ValueError, KeyError):
                    pass
    except OSError:
        pass
    return None


def _is_auto_promoted(sport_dir, rule_id):
    """Return True if rule_id was promoted via the lab auto-promote gate."""
    return _get_auto_promoted_event(sport_dir, rule_id) is not None


def _is_suspended_in_archive(sport_dir, rule_id):
    """Return True if rule is currently in the suspended state (suspended but not yet fully_removed)."""
    base = sport_dir or getattr(common, "ROOT", None)
    if not base or not rule_id:
        return False
    arch = os.path.join(base, "config", "lab_retired.jsonl")
    suspended = False
    try:
        with open(arch, encoding="utf-8") as fh:
            for line in fh:
                try:
                    ev = json.loads(line.strip())
                    if ev.get("rule") == rule_id:
                        if ev.get("event") == "suspended":
                            suspended = True
                        elif ev.get("event") == "fully_removed":
                            suspended = False
                except (ValueError, KeyError):
                    pass
    except OSError:
        pass
    return suspended


def _is_fully_removed_in_archive(sport_dir, rule_id):
    """Return True if rule was fully_removed."""
    base = sport_dir or getattr(common, "ROOT", None)
    if not base or not rule_id:
        return False
    arch = os.path.join(base, "config", "lab_retired.jsonl")
    try:
        with open(arch, encoding="utf-8") as fh:
            for line in fh:
                try:
                    ev = json.loads(line.strip())
                    if ev.get("rule") == rule_id and ev.get("event") == "fully_removed":
                        return True
                except (ValueError, KeyError):
                    pass
    except OSError:
        pass
    return False


def _set_rule_key(rules, json_pointer, key, value):
    """Navigate json_pointer and set key=value on the found dict object."""
    parts = [p for p in json_pointer.strip("/").split("/") if p]
    obj = rules
    for p in parts:
        obj = obj.setdefault(p, {})
    obj[key] = value


def _archive_kg_event(base, event_type, rule_id, reason, now):
    """Append a kill-gate event to lab_retired.jsonl. Never raises."""
    arch_path = os.path.join(base, "config", "lab_retired.jsonl")
    ev = {"ts": common.iso(now), "event": event_type, "rule": rule_id, "reason": reason}
    try:
        with open(arch_path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(ev) + "\n")
    except Exception as e:
        print("kill_gate: archive write failed: %s" % e)


def _suspend_rule(sport, rule_id, sport_dir, n, roi_pct, consec_l, trigger, now):
    """Set suspended=true in rules.json, archive event, ping Discord."""
    base = sport_dir or getattr(common, "ROOT", None)
    rules_path = os.path.join(base, "config", "rules.json")
    try:
        rules = common.read_json(rules_path, {}) or {}
        _set_rule_key(rules, RULE_PATH, "suspended", True)
        common.write_json(rules_path, rules)
    except Exception as e:
        print("kill_gate: rules.json suspend write failed: %s" % e)
    _archive_kg_event(base, "suspended", rule_id, trigger, now)
    _send_auto_action_alert(sport, rule_id, n, roi_pct, consec_l, trigger, "SUSPENDED")


def _fully_remove_rule(sport, rule_id, sport_dir, n, roi_pct, consec_l, trigger, now):
    """Set active=false (and clear suspended) in rules.json, archive event, ping Discord."""
    base = sport_dir or getattr(common, "ROOT", None)
    rules_path = os.path.join(base, "config", "rules.json")
    try:
        rules = common.read_json(rules_path, {}) or {}
        _set_rule_key(rules, RULE_PATH, "active", False)
        _set_rule_key(rules, RULE_PATH, "suspended", False)
        common.write_json(rules_path, rules)
    except Exception as e:
        print("kill_gate: rules.json full-remove write failed: %s" % e)
    _archive_kg_event(base, "fully_removed", rule_id, trigger, now)
    _send_auto_action_alert(sport, rule_id, n, roi_pct, consec_l, trigger, "FULLY REMOVED")


def _state_path():
    return common.dpath("state", "kill_gate.json")


def _load_state():
    s = common.read_json(_state_path(), {}) or {}
    return s if isinstance(s, dict) else {}


def check(sport, rule_id, now, sport_dir=None):
    """Return kill-gate state dict. Sends Discord alert if newly triggered or after ALERT_REPEAT_H.

    rule_id: "gap_guard" (NHL) or None to match all single graded picks.
    sport_dir: sport root path — used to detect auto-promoted rules (tighter kill thresholds).
    """
    items = record.fold(record.read_events())
    graded = [it for it in items.values()
              if it["kind"] == "single"
              and it.get("graded") is not None
              and it["graded"].get("result") in ("WIN", "LOSS")]
    if not graded:
        return {"active": False, "rule": rule_id, "n": 0}
    graded.sort(key=lambda x: x.get("shown_at", ""))
    n = len(graded)
    total_units = sum(it["graded"]["units"] for it in graded)
    roi_pct = round(total_units / n * 100, 1) if n > 0 else 0.0
    consec_l = 0
    for it in reversed(graded):
        if it["graded"]["result"] == "LOSS":
            consec_l += 1
        else:
            break
    promo_ev = _get_auto_promoted_event(sport_dir, rule_id)
    is_auto = promo_ev is not None
    t_early = THRESHOLDS_EARLY_AUTO if is_auto else THRESHOLDS_EARLY
    t_late = THRESHOLDS_LATE_AUTO if is_auto else THRESHOLDS_LATE
    t = t_late if n > t_early["n_cutoff"] else t_early
    trigger = None
    if roi_pct < t["roi_pct"]:
        trigger = "ROI %.1f%% (threshold %.1f%%)" % (roi_pct, t["roi_pct"])
    elif consec_l >= t["consec_l"]:
        trigger = "%d consecutive losses (threshold %d)" % (consec_l, t["consec_l"])
    state = _load_state()
    old = state.get(rule_id or "_all") or {}
    result = {"active": bool(trigger), "rule": rule_id, "n": n, "roi_pct": roi_pct,
              "consec_l": consec_l, "trigger": trigger, "at": common.iso(now)}
    if trigger:
        if is_auto:
            already_fully_removed = _is_fully_removed_in_archive(sport_dir, rule_id)
            if not already_fully_removed:
                already_suspended = _is_suspended_in_archive(sport_dir, rule_id)
                if already_suspended:
                    t_fr = THRESHOLDS_FULL_REMOVE
                    full_remove_trigger = None
                    if roi_pct < t_fr["roi_pct"]:
                        full_remove_trigger = "ROI %.1f%% (full-remove threshold %.1f%%)" % (roi_pct, t_fr["roi_pct"])
                    elif consec_l >= t_fr["consec_l"]:
                        full_remove_trigger = "%d consecutive losses (full-remove threshold %d)" % (consec_l, t_fr["consec_l"])
                    if full_remove_trigger:
                        _fully_remove_rule(sport, rule_id, sport_dir, n, roi_pct, consec_l, full_remove_trigger, now)
                        result["auto_removed_at"] = common.iso(now)
                else:
                    _suspend_rule(sport, rule_id, sport_dir, n, roi_pct, consec_l, trigger, now)
                    result["auto_suspended_at"] = common.iso(now)
        else:
            old_trigger = old.get("trigger")
            last_at = old.get("last_alert_at")
            hours_since = ((now - common.parse_iso(last_at)).total_seconds() / 3600) if last_at else 999
            if old_trigger != trigger or hours_since >= ALERT_REPEAT_H:
                _send_alert(sport, rule_id or "gap_guard", n, roi_pct, consec_l, trigger)
                result["last_alert_at"] = common.iso(now)
            else:
                result["last_alert_at"] = last_at
        state[rule_id or "_all"] = result
        common.write_json(_state_path(), state)
    elif old.get("active"):
        state[rule_id or "_all"] = result
        common.write_json(_state_path(), state)
    return result


def _send_alert(sport, rule_id, n, roi_pct, consec_l, trigger):
    hook = (os.environ.get("DISCORD_WEBHOOK_URL") or "").strip()
    if not hook:
        return
    common.register_secret(hook)
    text = (
        "⚠️ RULE REVIEW — %s %s\n"
        "Live bets: %d  |  Live ROI: %.1f%%  |  Consecutive L: %d\n"
        "Trigger: %s\n"
        'Reply: "keep %s" or "pause %s"'
    ) % (sport, rule_id, n, roi_pct, consec_l, trigger, rule_id, rule_id)
    _discord_post(text)


def _send_auto_action_alert(sport, rule_id, n, roi_pct, consec_l, trigger, action):
    hook = (os.environ.get("DISCORD_WEBHOOK_URL") or "").strip()
    if not hook:
        return
    common.register_secret(hook)
    text = (
        "🔴 AUTO-RULE %s — %s %s\n"
        "Live bets: %d  |  Live ROI: %.1f%%  |  Consecutive L: %d\n"
        "Trigger: %s\n"
        "Matt: check the page."
    ) % (action, sport, rule_id, n, roi_pct, consec_l, trigger)
    _discord_post(text)


def _discord_post(text):
    hook = (os.environ.get("DISCORD_WEBHOOK_URL") or "").strip()
    if not hook:
        return
    common.register_secret(hook)
    body = json.dumps({"content": text[:1990], "allowed_mentions": {"parse": []}}).encode("utf-8")
    for attempt in range(2):
        try:
            req = urllib.request.Request(hook, data=body, method="POST",
                                         headers={"Content-Type": "application/json",
                                                  "User-Agent": "prop-check-kill-gate"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                if 200 <= r.status < 300:
                    return
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code < 500:
                return
        except Exception:
            pass
