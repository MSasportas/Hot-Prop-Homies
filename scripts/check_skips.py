#!/usr/bin/env python3
"""Report every skipped test in pytest JUnit XML files and fail on a skip nobody expected.

  python scripts/check_skips.py junit-root.xml junit-nhl.xml junit-nba.xml     exit 0 = only expected skips. Stdlib only.

In CI a missing browser fails (tests/browser_guard.py), so a skip there means a test silently did not run. EXPECTED lists the
reasons that are known and accepted; add one only with the reason it is acceptable."""
import sys
import xml.etree.ElementTree as ET
from collections import Counter

EXPECTED = (
    "fixtures not committed",       # tests/test_tile_fit.py: long-name and record fixtures were never committed (tracked gap, docs/ux-ui)
)


def skips(path):
    for case in ET.parse(path).getroot().iter("testcase"):
        s = case.find("skipped")
        if s is not None:
            yield "%s::%s" % (case.get("classname"), case.get("name")), (s.get("message") or "").strip()


def main(paths):
    seen, bad = Counter(), []
    for p in paths:
        for name, why in skips(p):
            seen[why] += 1
            if not any(why.startswith(e) for e in EXPECTED):
                bad.append("%s  (%s)" % (name, why))
    for why, n in seen.most_common():
        print("%4d skipped: %s" % (n, why))
    if bad:
        print("UNEXPECTED skips (a test did not run):\n  " + "\n  ".join(bad))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
