#!/usr/bin/env python3
"""Keep clock-only rewrites of the Lab files out of the timer's commits (stdlib only).

The Lab re-score rewrites sports/nhl/config/lab_state.json and sports/nhl/research/fwd/{lab,q24}.json every cycle, and most
cycles change nothing but their `updated` / `updated_at` / `generated_at` stamp. Committing each one made ~700 commits a day.

Run from the sport folder after `git add`, before the "anything staged?" check:

    python -I ../../scripts/skip_stamp_only.py [--max-age-min N] PATH...

For each PATH staged against HEAD, when the staged JSON equals the committed JSON once every STAMP_KEYS value is dropped
AND the committed stamp is younger than --max-age-min (default DEFAULT_MAX_AGE_MIN), the file is unstaged and restored to HEAD.
Anything else is left staged: real data changes, a file with no readable stamp, a committed stamp that has aged out
(so the Lab freshness checks, lab_retire's 24 h limit and the page's 36 h LAB_STALE_MS, always have a recent stamp), and any
file that is new, deleted, or not JSON. It never touches a PATH it was not given, so status.json, slate.json and the Record
(which run.py already de-duplicates with its own heartbeat) are out of its reach.
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone

STAMP_KEYS = frozenset({"updated", "updated_at", "generated_at"})
DEFAULT_MAX_AGE_MIN = 60


def strip_stamps(node):
    """(the node without any STAMP_KEYS entry, every stamp string found)."""
    stamps = []

    def walk(n):
        if isinstance(n, dict):
            out = {}
            for k, v in n.items():
                if k in STAMP_KEYS:
                    stamps.append(v)
                else:
                    out[k] = walk(v)
            return out
        if isinstance(n, list):
            return [walk(v) for v in n]
        return n

    return walk(node), stamps


def newest_stamp(stamps):
    """Latest timezone-aware time among the stamps, or None when none can be read."""
    times = []
    for s in stamps:
        try:
            t = datetime.fromisoformat(str(s))
        except ValueError:
            continue
        if t.tzinfo is not None:
            times.append(t)
    return max(times) if times else None


def is_skippable(committed_text, staged_text, now, max_age_min):
    """True when only stamps differ and the committed stamp is still fresh."""
    try:
        old, old_stamps = strip_stamps(json.loads(committed_text))
        new, _ = strip_stamps(json.loads(staged_text))
    except ValueError:
        return False
    if old != new:
        return False
    last = newest_stamp(old_stamps)
    if last is None:
        return False
    age_min = (now - last).total_seconds() / 60
    return 0 <= age_min < max_age_min


def git(*args, check=True):
    r = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8")
    if check and r.returncode:
        raise RuntimeError("git %s failed: %s" % (" ".join(args[:2]), r.stderr.strip()[:200]))
    return r


def skip_stamp_only(paths, max_age_min=DEFAULT_MAX_AGE_MIN, now=None):
    """Unstage and restore each skippable path; return the list of paths skipped."""
    now = now or datetime.now(timezone.utc)
    staged = set(git("diff", "--cached", "--name-only", "--relative", "--", *paths).stdout.split("\n"))
    skipped = []
    for p in paths:
        if p not in staged:
            continue
        committed = git("show", "HEAD:./" + p, check=False)
        current = git("show", ":./" + p, check=False)
        if committed.returncode or current.returncode:
            continue
        if is_skippable(committed.stdout, current.stdout, now, max_age_min):
            git("restore", "--source=HEAD", "--staged", "--worktree", "--", p)
            skipped.append(p)
    return skipped


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--max-age-min", type=float, default=DEFAULT_MAX_AGE_MIN)
    ap.add_argument("paths", nargs="+")
    a = ap.parse_args(argv)
    for p in skip_stamp_only(a.paths, a.max_age_min):
        print("stamp-only change skipped:", p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
