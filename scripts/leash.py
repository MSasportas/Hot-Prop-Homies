"""leash.py: the live leash, one implementation for both sports (DS spec P1 section 3; Matt 2026-12-07: aggressive when a rule
looks good, a tight leash once it is live).

Each scope (the live rule, or one market of it) is watched by a price-aware CUSUM on the graded singles it produced since its
`live_from`. A trigger suspends the scope: no NEW picks, a Discord line to Matt, and only the Sharp restores it. Picks already
shown stay on the page and are graded as always; the Record is never touched. Everything is recomputed from the Record on every
run (idempotent): the state file only remembers what was done (suspended, last alert), never a running total.

sports/<sport>/scripts/kill_gate.py is a thin wrapper that hands this module the sport's record, common and odds modules.
"""
import json
import os

import clv_store
import pc_stats
import reentry

CONFIG_FILE = "leash.json"
STATE_FILE = "leash.json"
WARN_REPEAT_H = 24
DISCORD_TIMEOUT_S = 5
CLV_DIR = "clv"
GRADED_RESULTS = ("W", "L")
STREAK_INFO_MIN = 8             # "N losses in a row" is shown only from this many, no action is taken on it

BASE_RULES = ("gap_guard", "pin_solo")   # the sports' original live rules: their whole-rule scope reads "all picks"

ACTIVE, PROBATION, WATCH, SUSPENDED = "ACTIVE", "PROBATION", "WATCH", "SUSPENDED"


def load_config(sport_dir):
    with open(os.path.join(sport_dir, "config", CONFIG_FILE), encoding="utf-8") as fh:
        return json.load(fh)


def market_of(item, default_market):
    return item["shown"].get("market") or default_market


def scope_rule(scope, default_rule):
    """The pick rule a scope watches: its own `rule`, else the sport's original live rule (env default_rule; None = any)."""
    return scope.get("rule") or default_rule


def scope_bets(items, scope, live_from, default_market, decimal, default_rule=None):
    """Graded W/L singles of one scope since live_from, in grade order (grade time, then id). Voids and pushes carry no
    information and are left out. A pick belongs to the scope whose rule tagged it (`shown.rule`; an untagged pick is the
    sport's original rule, default_rule). -> [{"id", "dec", "win", "units", "market"}]"""
    rows = []
    rule = scope_rule(scope, default_rule)
    for it in items.values():
        g = it.get("graded")
        if it["kind"] != "single" or g is None or g.get("result") not in GRADED_RESULTS or it["shown"].get("replay"):
            continue
        if rule is not None and (it["shown"].get("rule") or default_rule) != rule:
            continue
        if (it.get("slate") or "") < live_from:
            continue
        market = market_of(it, default_market)
        if scope["markets"] != "*" and market not in scope["markets"]:
            continue
        rows.append({"id": it["id"], "dec": decimal(g["price"]), "win": g["result"] == "W", "units": g["units"],
                     "market": market, "at": g.get("at") or ""})
    rows.sort(key=lambda r: (r["at"], r["id"]))
    return rows


def clv_series(bets, clv_rows):
    """The closing-line values (F-CLV-2) of a scope's bets in grade order. A bet with no usable close adds nothing: never imputed."""
    xs = []
    for b in bets:
        row = clv_rows.get(b["id"])
        if row and row.get("status") == "ok" and row.get("clv_ev_pin") is not None:
            xs.append(row["clv_ev_pin"])
    return xs


def clv_warning(xs, cfg_clv, fixed_baseline=None):
    """-> (C, baseline, n_closes). The baseline is frozen from the scope's first `baseline_min_n` closes (or given); C only
    accrues on the closes after them, so no scope can warn before 50 closes exist."""
    n_base = cfg_clv["baseline_min_n"]
    if fixed_baseline is None:
        if len(xs) <= n_base:
            return 0.0, None, len(xs)
        head = xs[:n_base]
        mean = sum(head) / n_base
        baseline = max(cfg_clv["baseline_floor"], mean - 0.5 * cfg_clv["sigma_default"] / n_base ** 0.5)
        tail = xs[n_base:]
    else:
        baseline, tail = fixed_baseline, xs
    sigma = cfg_clv["sigma_default"]
    if len(xs) >= 30:
        mean_all = sum(xs) / len(xs)
        sd = (sum((x - mean_all) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5
        sigma = min(max(sd, cfg_clv["sigma_floor"]), cfg_clv["sigma_cap"])
    path = pc_stats.clv_warn_path(tail, baseline, sigma, cfg_clv["k_pts"] / cfg_clv["sigma_default"])
    return (path[-1] if path else 0.0), baseline, len(xs)


def evaluate_scope(bets, scope, cfg, clv_rows):
    """Pure verdict for one scope from its bets. -> {n, units, S, S_max, h, C, status, trigger}. Never suspends anything itself."""
    u, ccfg = cfg["units"], cfg["clv"]
    market_level = scope.get("level") == "market"
    n = len(bets)
    path = pc_stats.cusum_path([(b["dec"], b["win"]) for b in bets], u["r0"], u["r1"])
    s = path[-1] if path else 0.0
    probation = bool(scope.get("probation")) and n <= u["probation_bets"]
    h = u["h_market_probation" if probation else "h_market"] if market_level else u["h_rule_probation" if probation else "h_rule"]
    h = scope.get("h_probation" if probation else "h", h)
    c, baseline, closes = clv_warning(clv_series(bets, clv_rows), ccfg, scope.get("clv_baseline"))
    warn = c >= ccfg["h"]
    threshold = h * ccfg["warn_threshold_mult"] if warn else h
    min_bets = scope.get("min_bets", u["min_bets_market"] if market_level else u["min_bets"])
    trigger = n >= min_bets and s >= threshold
    status = SUSPENDED if trigger else WATCH if warn else PROBATION if probation else ACTIVE
    return {"n": n, "units": round(sum(b["units"] for b in bets), 2), "S": round(s, 4),
            "S_max": round(max(path), 4) if path else 0.0, "h": round(threshold, 4), "C": round(c, 4),
            "clv_closes": closes, "clv_baseline": None if baseline is None else round(baseline, 4),
            "status": status, "trigger": trigger, "warn": warn}


def losing_streak(bets):
    streak = 0
    for b in reversed(bets):
        if b["win"]:
            break
        streak += 1
    return streak


def rule_held(rules, rule_path):
    """True when the rule's own switch is off (`active` false): built and on the leash, but not making picks (held for tuning)."""
    block = rules
    for part in [p for p in rule_path.strip("/").split("/") if p]:
        block = block.get(part) if isinstance(block, dict) else None
    return isinstance(block, dict) and block.get("active") is False


def scope_label(scope_id, rule_labels=None):
    """Plain words for the page: "gap_guard:points" -> "points", "gap_guard:*" -> "all picks", "np1:*" -> the rule's Record label
    ("pro books vs casual"). `rule_labels` is the sport's record.RULE_LABEL; a rule without one reads as its code."""
    rule, market = scope_id.split(":", 1) if ":" in scope_id else (scope_id, scope_id)
    if market != "*":
        return market
    if rule in BASE_RULES:
        return "all picks"
    label = (rule_labels or {}).get(rule)
    return label.lower() if label else rule.upper()


def probation_text(n, limit):
    """The page's plain line for a scope on probation (a newly promoted or restored rule or market). No rule code: the page shows it to Matt."""
    return "New rule, still on trial: first %d bets (%d so far)." % (limit, n)


def suspend_text(sport, scope_id, n, units):
    return ('LEASH: %s %s suspended. Last %d live bets %+.1fu. Stopped new picks. '
            'Reply "restore %s" to put it back on probation.') % (sport, scope_id, n, units, scope_id)


def watch_text(sport, scope_id, h):
    return ("LEASH WATCH: %s %s closing prices are running worse than usual. The pull line is now tighter (%.2f). "
            "Nothing is stopped.") % (sport, scope_id, h)


def _ensure_path(obj, pointer):
    for part in [p for p in pointer.strip("/").split("/") if p]:
        obj = obj.setdefault(part, {})
    return obj


def apply_suspension(rules, rule_path, scope, suspended):
    """Set or clear the flag the engines already honour: rule level -> `suspended`; market level -> `suspended_markets`."""
    block = _ensure_path(rules, rule_path)
    if scope.get("level") == "market":
        markets = [m for m in block.get("suspended_markets", []) if m not in scope["markets"]]
        block["suspended_markets"] = sorted(markets + (list(scope["markets"]) if suspended else []))
    else:
        block["suspended"] = suspended


def archive_event(base, event, scope_id, reason, now, common, **extra):
    """Append to config/lab_retired.jsonl (append-only archive). Never raises."""
    path = os.path.join(base, "config", "lab_retired.jsonl")
    ev = dict({"ts": common.iso(now), "event": event, "rule": scope_id, "reason": reason}, **extra)
    try:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(ev) + "\n")
    except OSError as e:
        print("leash: archive write failed: %s" % e)


def discord_post(text, common):
    import urllib.error
    import urllib.request
    hook = (os.environ.get("DISCORD_WEBHOOK_URL") or "").strip()
    if not hook:
        return
    common.register_secret(hook)
    body = json.dumps({"content": text[:1990], "allowed_mentions": {"parse": []}}).encode("utf-8")
    for _ in range(2):
        try:
            req = urllib.request.Request(hook, data=body, method="POST",
                                         headers={"Content-Type": "application/json", "User-Agent": "prop-check-leash"})
            with urllib.request.urlopen(req, timeout=DISCORD_TIMEOUT_S) as r:
                if 200 <= r.status < 300:
                    return
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code < 500:
                return
        except Exception:
            pass


def _hours_since(stamp, now, common):
    return (now - common.parse_iso(stamp)).total_seconds() / 3600 if stamp else float("inf")


def pulls_of(base, scope_id):
    """How many times the scope has been suspended, this one included (config/lab_retired.jsonl)."""
    try:
        with open(os.path.join(base, "config", "lab_retired.jsonl"), encoding="utf-8") as fh:
            events = [json.loads(line) for line in fh if line.strip()]
    except OSError:
        return 0
    return sum(1 for ev in events if ev.get("event") == "suspended" and ev.get("rule") == scope_id)


def scope_live_from(scope, st):
    return st.get("live_from_override") or scope["live_from"]


def check(sport, rule_id, now, sport_dir, env, post=None):
    """Run the leash for one sport. env: dict(common, record, odds, rule_path, default_market).
    Returns the old kill-gate keys for the rule-level scope plus `scopes`. Sends Discord once per suspension (never repeated while
    it stays suspended), and a WATCH at most once per WARN_REPEAT_H."""
    common, record, odds = env["common"], env["record"], env["odds"]
    post = post or (lambda text: discord_post(text, common))
    base = sport_dir or common.ROOT
    cfg = load_config(base)
    items = record.fold(record.read_events())
    clv_rows = clv_store.read_rows(common.dpath(CLV_DIR))
    state_path = common.dpath("state", STATE_FILE)
    state = common.read_json(state_path, {}) or {}
    st_scopes = state.get("scopes") if isinstance(state.get("scopes"), dict) else {}
    rules_path = os.path.join(base, "config", "rules.json")
    rules_doc = common.read_json(rules_path, {}) or {}
    out_scopes, new_state, changed_rules = {}, {}, False
    rules = None
    rule_bets = []
    default_rule = env.get("default_rule")
    primary = next(s["id"] for s in cfg["scopes"] if s.get("level") != "market" and scope_rule(s, default_rule) == default_rule)
    for scope in cfg["scopes"]:
        sid = scope["id"]
        st = dict(st_scopes.get(sid) or {})
        live_from = scope_live_from(scope, st)
        bets = scope_bets(items, scope, live_from, env["default_market"], odds.decimal, default_rule)
        if sid == primary:
            rule_bets = bets
        res = evaluate_scope(bets, dict(scope, probation=st.get("probation", scope.get("probation"))), cfg, clv_rows)
        res["live_from"] = live_from
        was_suspended = bool(st.get("suspended"))
        if was_suspended:
            res["status"] = SUSPENDED
        elif res["trigger"]:
            res["status"] = SUSPENDED
            st.update(suspended=True, suspended_at=common.iso(now), last_alert_at=None)
            if rules is None:
                rules = common.read_json(rules_path, {}) or {}
            apply_suspension(rules, scope.get("rule_path") or env["rule_path"], scope, True)
            changed_rules = True
            archive_event(base, "suspended", sid, "live leash: S %.2f >= %.2f after %d bets" % (res["S"], res["h"], res["n"]), now,
                          common, S=res["S"], C=res["C"], n=res["n"], units=res["units"])
            st["pulled_on"] = common.slate_date(now)
            reentry.add_track(os.path.join(base, "config"), sid, sport, st["pulled_on"], pulls_of(base, sid))
        if st.get("suspended"):
            if env.get("paper_bets"):
                reentry.write_summary(common.dpath(), sid, env["paper_bets"](scope, st["pulled_on"]), common.iso(now))
            if not st.get("last_alert_at"):
                post(suspend_text(sport, sid, res["n"], res["units"]))
                st["last_alert_at"] = common.iso(now)
        elif res["warn"]:
            if _hours_since(st.get("last_warn_at"), now, common) >= WARN_REPEAT_H:
                post(watch_text(sport, sid, res["h"]))
                st["last_warn_at"] = common.iso(now)
        res["suspended"] = bool(st.get("suspended"))
        res["held"] = rule_held(rules_doc, scope.get("rule_path") or env["rule_path"])
        res.pop("trigger"), res.pop("warn")
        out_scopes[sid] = res
        new_state[sid] = st
    if changed_rules:
        common.write_json(rules_path, rules)
    if new_state != st_scopes or state.get("scopes") is None:
        common.write_json(state_path, {"updated": common.iso(now), "scopes": new_state})
    top = out_scopes.get(primary, {})
    streak = losing_streak(rule_bets)
    roi = round(top.get("units", 0.0) / top["n"] * 100, 1) if top.get("n") else 0.0
    suspended = [sid for sid, r in out_scopes.items() if r["suspended"]]
    probation = [probation_text(r["n"], cfg["units"]["probation_bets"]) for sid, r in out_scopes.items()
                 if r["status"] == PROBATION and not r["held"]]
    return {"active": bool(suspended), "rule": rule_id, "probation_lines": probation, "n": top.get("n", 0), "roi_pct": roi,
            "consec_l": streak if streak >= STREAK_INFO_MIN else None,
            "trigger": ("leash: %s" % ", ".join(suspended)) if suspended else None, "at": common.iso(now),
            "suspended_scopes": suspended, "scopes": out_scopes}


def restore(sport, scope_id, now, sport_dir, env):
    """The Sharp's restore: clear the suspension flag, restart the scope's count from today on probation, archive it.
    Returns True when the scope was suspended."""
    common = env["common"]
    base = sport_dir or common.ROOT
    cfg = load_config(base)
    scope = next((s for s in cfg["scopes"] if s["id"] == scope_id), None)
    if scope is None:
        raise ValueError("unknown scope %r" % scope_id)
    state_path = common.dpath("state", STATE_FILE)
    state = common.read_json(state_path, {}) or {}
    scopes = state.setdefault("scopes", {})
    st = scopes.get(scope_id) or {}
    was = bool(st.get("suspended"))
    rules_path = os.path.join(base, "config", "rules.json")
    rules = common.read_json(rules_path, {}) or {}
    apply_suspension(rules, scope.get("rule_path") or env["rule_path"], scope, False)
    common.write_json(rules_path, rules)
    scopes[scope_id] = {"live_from_override": common.slate_date(now), "probation": True, "restored_at": common.iso(now)}
    state["updated"] = common.iso(now)
    common.write_json(state_path, state)
    archive_event(base, "restored", scope_id, "restored by the Sharp; count restarts on probation", now, common)
    reentry.drop_track(os.path.join(base, "config"), scope_id)
    return was
