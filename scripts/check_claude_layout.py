#!/usr/bin/env python3
"""Light size and consistency guard for the CLAUDE.md files (root + sports/nhl + sports/nba).

  python scripts/check_claude_layout.py     (also run by sports/nhl/tests/test_claude_layout.py and sports/nba/tests/test_claude_layout.py)

Root CLAUDE.md is loaded in every session; the nested files must stay short and must not repeat it
or hand-copy state that lives in TEAM.md / rules.json. Exit 0 = pass. Stdlib only.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAPS = {"CLAUDE.md": 7168, "sports/nhl/CLAUDE.md": 3072, "sports/nba/CLAUDE.md": 2048}  # bytes
NESTED = [f for f in CAPS if f != "CLAUDE.md"]
ROOT_PHRASES = ("Shipping rule", "Fixed", "NO SHIP", "secret")
NESTED_BANNED = (
    (re.compile(r"v\d+\.\d+"), "rule version (e.g. v2.6); versions live in team/04-rules.md and rules.json"),
    (re.compile(r"(?im)^#+\s*current state"), 'a "Current state" block; it goes stale, point to TEAM.md instead'),
    (re.compile(r"(?i)mobile-phone first"), "the phone-first paragraph; it lives in the root CLAUDE.md"),
    (re.compile(r"git pull --rebase"), "the generic pull/push block; say 'see root' instead"),
)


def check():
    errs = []
    for rel, cap in CAPS.items():
        text = (ROOT / rel).read_text(encoding="utf8")
        size = len(text.encode("utf8"))
        if size > cap:
            errs.append(f"{rel} is {size} B, cap {cap} B. Move detail into TEAM.md/team/, or raise CAPS in "
                        f"scripts/check_claude_layout.py deliberately (and say why in the PR)")
        if rel in NESTED:
            errs += [f"{rel}: contains {why}" for rx, why in NESTED_BANNED if rx.search(text)]
        else:
            errs += [f'{rel}: required phrase "{p}" missing' for p in ROOT_PHRASES if p not in text]
    return errs


def main():
    errs = check()
    for e in errs:
        print("FAIL:", e)
    if not errs:
        print("OK: CLAUDE.md layout")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
