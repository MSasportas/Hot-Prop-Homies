#!/usr/bin/env python3
"""Deterministic check of the TEAM.md layout (core file + team/NN-*.md detail files) for sports/nhl and sports/nba.

  python scripts/check_team_layout.py              structure and size checks (also run by sports/nhl/tests/test_team_layout.py)
  python scripts/check_team_layout.py --base REF   also proves nothing was lost versus the single-file TEAM.md at git REF
                                                  (every old section is identical, trailing blank lines aside, in the core or a detail file)
Exit 0 = pass. Stdlib only.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPORTS = ("nhl", "nba")
CORE_CAP = 8192                      # bytes; the core TEAM.md is loaded in every session, so it must not grow back
DETAIL = {"4": "04-rules", "5": "05-how-it-runs", "7": "07-gaps-risks", "8": "08-rule-log", "9": "09-session-log"}
INDEX = re.compile(r"<!-- TEAM-INDEX:START -->.*?<!-- TEAM-INDEX:END -->\n*", re.S)


def sections(text):
    """(header, [section texts]); a section starts at a line beginning '## '."""
    parts = re.split(r"(?m)^(?=## )", text)
    return parts[0], parts[1:]


def num(sec):
    m = re.match(r"## (\d)\.", sec)
    return m.group(1) if m else None


def check(sport, base=None):
    errs, d = [], ROOT / "sports" / sport
    core = (d / "TEAM.md").read_text(encoding="utf8")
    size = len(core.encode("utf8"))
    if size > CORE_CAP:
        errs.append(f"{sport}: core TEAM.md is {size} B, cap {CORE_CAP} B; move detail into team/")
    m = INDEX.search(core)
    if not m:
        errs.append(f"{sport}: index block missing")
        return errs
    idx = m.group(0)
    head, secs = sections(INDEX.sub("", core, count=1))
    for s in secs:
        if num(s) in DETAIL:
            errs.append(f"{sport}: core holds section {num(s)}; it belongs in team/{DETAIL[num(s)]}.md")
    files = {p.name for p in (d / "team").glob("*") if p.is_file()}
    want = {v + ".md" for v in DETAIL.values()}
    if files != want:
        errs.append(f"{sport}: team/ files {sorted(files)} != {sorted(want)}")
    detail = {}
    for n, stem in DETAIL.items():
        p = d / "team" / (stem + ".md")
        if not p.exists():
            continue
        t = p.read_text(encoding="utf8")
        detail[n] = t
        h, ss = sections(t)
        if h or len(ss) != 1 or num(t) != n:
            errs.append(f"{sport}: {p.name} must be exactly section {n} (one '## {n}.' heading, nothing before it)")
        if idx.count(f"`team/{stem}.md`") != 1:
            errs.append(f"{sport}: {p.name} must appear exactly once in the index map")
    if base:
        orig = subprocess.run(["git", "show", f"{base}:sports/{sport}/TEAM.md"], cwd=ROOT, capture_output=True,
                              text=True, encoding="utf8", check=True).stdout
        ohead, osecs = sections(orig)
        new = {num(s) or s.split("\n")[0]: s for s in secs}
        new.update(detail)
        if ohead.rstrip() != head.rstrip():
            errs.append(f"{sport}: header text differs from {base}")
        for s in osecs:
            k = num(s) or s.split("\n")[0]
            if k not in new:
                errs.append(f"{sport}: section '{k}' missing")
            elif new[k].rstrip() != s.rstrip():
                errs.append(f"{sport}: section '{k}' differs from {base}")
        if len(new) != len(osecs):
            errs.append(f"{sport}: {len(new)} sections now vs {len(osecs)} at {base}")
    return errs


def main(argv):
    base = argv[argv.index("--base") + 1] if "--base" in argv else None
    errs = [e for s in SPORTS for e in check(s, base)]
    for e in errs:
        print("FAIL", e)
    if not errs:
        print("OK", "(lossless vs " + base + ")" if base else "(structure)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
