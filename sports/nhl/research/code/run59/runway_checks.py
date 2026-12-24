"""Descriptive checks on early_gap_long_runway (not registered tests, no bar). Same usage as runway.py.
The split turned out to repeat Q21a (HYPOTHESES.md), so this is extra evidence on Q21a, not a new idea."""
import datetime, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from runway import BANDS, bets, diff, info, line, statistics

graded = [b for b in bets if b["pl"] is not None]
for b in bets:
    b["clock"] = b["at"][11:13]
    b["puck"] = info[b["date"]][0][b["game"]].astimezone(datetime.datetime.fromisoformat(b["at"]).tzinfo).strftime("%H")
    b["period"] = "1 Oct 19-29" if b["date"] < "2026-10-30" else "2 Oct 30-Nov 24" if b["date"] < "2026-11-25" else "3 Nov 25-Dec 22"
print("\nCHECKS (descriptive)")
for f in ("period", "clock"):
    for v in sorted({b[f] for b in bets}):
        for tag, long in (("LONG", True), ("rest", False)):
            s = [b for b in bets if b[f] == v and (b["band"] == BANDS[2]) == long]
            if s: print(line(f"{v} {tag}", s))
for v in sorted({b["puck"] for b in bets if b["clock"] == "13"}):
    print(line(f"1 PM read, puck {v}h", [b for b in bets if b["clock"] == "13" and b["puck"] == v]))
fwd = [b for b in bets if b["date"] >= "2026-10-30"]
print(line("Oct 30+ LONG", [b for b in fwd if b["band"] == BANDS[2]])); print(line("Oct 30+ rest", [b for b in fwd if b["band"] != BANDS[2]]))
nights = {}
for b in graded:
    if b["band"] == BANDS[2]: nights[b["date"]] = nights.get(b["date"], 0) + b["pl"]
top = sorted(nights.values(), reverse=True)
print("LONG nights %d, up %d, total %+.1fu, without best 5 %+.1fu" % (len(top), sum(x > 0 for x in top), sum(top), sum(top[5:])))
obs, rng = diff(graded), random.Random(7)
games = sorted({(b["date"], b["game"], b["band"]) for b in graded})
hits = 0
for _ in range(2000):
    lab = [g[2] for g in games]; rng.shuffle(lab); m = {g[:2]: x for g, x in zip(games, lab)}
    a = [b["pl"] for b in graded if m[b["date"], b["game"]] == BANDS[2]]; r = [b["pl"] for b in graded if m[b["date"], b["game"]] != BANDS[2]]
    hits += statistics.mean(a) - statistics.mean(r) >= obs
print("placebo (bands shuffled across games, 2000x): one-sided p %.4f" % (hits / 2000))
