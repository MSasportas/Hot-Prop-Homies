#!/usr/bin/env python3
"""Run 30 forward scorer: R30a cross-book consensus gap, unders only (research/HYPOTHESES.md, registered 2026-12-23 before testing).
Judged nights >= 2026-12-23. Reads data/shadow. Every bet is the Hard Rock under at its posted price on the open (A) read.
Read-only on data/; writes research/fwd/r30.md and research/fwd/r30.json.  python3 -I score_r30.py [repo_root]"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "fwd"))
sys.path.insert(0, os.path.join(HERE, "..", "r28"))
import score_fwd as F  # noqa: E402

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", ".."))
F.ROOT = ROOT
import score_r28 as R28  # noqa: E402

R28.ROOT = ROOT
START = "2026-12-23"
VARIANT = "R30a gap under"
EPS = 1e-12
PRICE_MIN = -200
MIN_BOOKS = 5
GAP_MIN = 0.05            # consensus median fair under minus Hard Rock's no-vig fair under (equals fair_over - cons_fair_over_med)
F.BONF = 1


def gap_under(night, row):
    """R30a: shots, open read, >= MIN_BOOKS books quoting, consensus fair under beats Hard Rock's fair under by >= GAP_MIN, under priced >= PRICE_MIN."""
    blk = row["open"]
    cons, fair = blk.get("cons_fair_over_med"), blk.get("fair_over")
    if cons is None or fair is None or (blk.get("cons_books") or 0) < MIN_BOOKS or blk["under"] < PRICE_MIN:
        return None
    gap = fair - cons
    if gap < GAP_MIN - EPS:
        return None
    return R28.bet_record(night, row, blk, "under", F.ev(1 - cons, blk["under"]))


def score():
    """Graded-or-pending bets over the judged nights: the first read per game/player/line/night."""
    bets = []
    for night, rows in R28.shadow_nights():
        if night < START:
            continue
        done = set()
        for r in rows:
            if r.get("src") != "live" or r["market"] != "shots" or not r.get("open"):
                continue
            key = (r["game_id"], r["pid"], r["line"])
            b = None if key in done else gap_under(night, r)
            if b:
                done.add(key)
                bets.append(b)
    return bets


def main():
    bets = score()
    s = F.summarize(bets)
    row = "| %s | %d | %d | %d | %+.2f | %s |" % (VARIANT, s["bets"], s["graded"], s["w"], s["units"],
                                                   "-" if not s["graded"] else "%+.1f%%" % (100 * s["roi"]))
    out = ["# Run 30 forward (research/code/r30/score_r30.py): R30a, nights >= %s. Bar: n >= 300 graded, ROI > 0, p < 0.05, mean CLV > 0." % START,
           "", "| variant | bets | graded | W | units | ROI |", "|---|---|---|---|---|---|", row]
    with open(os.path.join(ROOT, "research/fwd/r30.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    with open(os.path.join(ROOT, "research/fwd/r30.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({VARIANT: s}, fh, indent=1)
    print("\n".join(out))


if __name__ == "__main__":
    main()
