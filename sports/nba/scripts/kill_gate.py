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
ALERT_REPEAT_H = 24
TIMEOUT = 5


def _is_auto_promoted(sport_dir, rule_id):
    """Return True if rule_id was promoted via the lab auto-promote gate."""
    base = sport_dir or getattr(common, "ROOT", None)
    if not base or not rule_id:
        return False
    arch = os.path.join(base, "config", "lab_retired.jsonl")
    try:
        with open(arch, encoding="utf-8") as fh:
            for line in fh:
                try:
                    ev = json.loads(line.strip())
                    if ev.get("event") == "auto_promoted" and ev.get("rule") == rule_id:
                        return True
                except (ValueError, KeyError):
                    pass
    except OSError:
        pass
    return False


def _state_path():
    return common.dpath("state", "kill_gate.json")


def _load_state():
    s = common.read_json(_state_path(), {}) or {}
    return s if isinstance(s, dict) else {}


def check(sport, rule_id, now, sport_dir=None):
    """Return kill-gate state dict. Sends Discord alert if newly triggered or after ALERT_REPEAT_H.

    rule_id: "pin_solo" (NBA) or "gap_guard" (NHL). Pass None to match all single graded picks.
    sport_dir: sport root path — used to detect auto-promoted rules (tighter kill thresholds).
    """
    items = record.fold(record.read_events())
    if rule_id is None:
        graded = [it for it in items.values()
                  if it["kind"] == "single"
                  and it.get("graded") is not None
                  and it["graded"].get("result") in ("WIN", "LOSS")]
    else:
        graded = [it for it in items.values()
                  if it["kind"] == "single"
                  and (it.get("shown") or {}).get("rule") == rule_id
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
    is_auto = _is_auto_promoted(sport_dir, rule_id)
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
        old_trigger = old.get("trigger")
        last_at = old.get("last_alert_at")
        hours_since = ((now - common.parse_iso(last_at)).total_seconds() / 3600) if last_at else 999
        if old_trigger != trigger or hours_since >= ALERT_REPEAT_H:
            _send_alert(sport, rule_id or "live rule", n, roi_pct, consec_l, trigger)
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
