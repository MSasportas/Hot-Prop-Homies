#!/usr/bin/env python3
"""Deterministic docs-vs-rules.json check. config/rules.json is the executable truth; the docs must follow it.

  python scripts/check_rules_sync.py      exit 0 = in sync; prints each mismatch otherwise. Stdlib only.
Checks (add one per rule state that has ever drifted):
  NBA  04-rules.md LIVE STATE box says the under-avg-skip filter is OFF iff pin_solo.under_avg_skip.active is false.
  NHL  04-rules.md LIVE STATE box says points are LIVE iff a watch track `points` has live_from_at; no sec-1 text
       that still says parlays 2-3 legs / goalie saves only / points research-only.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def box(sport):
    t = (ROOT / "sports" / sport / "team" / "04-rules.md").read_text(encoding="utf8")
    m = re.search(r"> \*\*LIVE STATE.*?(?=\n\n)", t, re.S)
    return m.group(0) if m else ""


def check():
    errs = []
    nba = json.loads((ROOT / "sports/nba/config/rules.json").read_text(encoding="utf8"))
    active = bool(nba["pin_solo"]["under_avg_skip"]["active"])
    b = box("nba")
    m = re.search(r"under-avg-skip filter:[^\n·]*", b)
    says_off = bool(m and re.search(r"\bOFF\b", m.group(0)))
    if active and (not m or says_off):
        errs.append("nba: under_avg_skip.active is true but the LIVE STATE box does not say it is on")
    if not active and not says_off:
        errs.append("nba: under_avg_skip.active is false but the LIVE STATE box does not say OFF")
    nhl = json.loads((ROOT / "sports/nhl/config/rules.json").read_text(encoding="utf8"))
    live = any(w.get("id") == "points" and w.get("live_from_at") for w in nhl["ops"]["gap_guard"]["watch"])
    b = box("nhl")
    says_live = bool(re.search(r"Points:\s*(LIVE|live) picks", b))
    if live != says_live:
        errs.append("nhl: points live_from_at is %s but the LIVE STATE box says %s" % ("set" if live else "unset", "live" if says_live else "not live"))
    core = (ROOT / "sports/nhl/TEAM.md").read_text(encoding="utf8")
    for bad in ("parlays 2-3 legs", "goalie saves only", "plus 2-3 leg parlays"):
        if bad in core:
            errs.append("nhl: TEAM.md still says %r" % bad)
    return errs


if __name__ == "__main__":
    e = check()
    print("\n".join(e) if e else "rules/docs in sync")
    sys.exit(1 if e else 0)
