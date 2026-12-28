"""Run 65: early_under_matched_control. Registered in HYPOTHESES.md (Run 65) before any run.
Usage, from sports/nhl: python -I research/code/run65/eu.py. Stored data only; reads, grading and EV come from fwd/score_fwd.py."""
import collections, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "fwd"))
sys.argv = [sys.argv[0], os.getcwd()]
import score_fwd as f
FWD = "2026-12-28"; Q16_START = "2026-11-04"; EDGES = (-.06, -.03, -.01, .01, .03)
NAMES = ("below -6%", "-6 to -3%", "-3 to -1%", "-1 to +1%", "+1 to +3%", "+3% up")

rows = []
for d in f.dates():
    res, start = f.shadow(d); seen = set()
    for r in f.reads_for(d):
        k = (r["game"], r["pid"], r["line"]); st = start.get(r["game"])
        if r["pull"] != "A" or r["cons"] is None or r["under"] < -200 or k in seen or st is None or r["at"] >= st: continue
        seen.add(k); pl = f.grade(res.get(k), "under", r["line"], r["under"])
        if pl is None: continue
        rows.append(dict(g=(d, r["game"]), day=d, h=(st - r["at"]).total_seconds() / 3600, pl=pl, ev=f.ev(1 - r["cons"], r["under"]),
                         cell=(r["line"], int(20 / f.dec(r["under"])))))


def excess(rs):
    """(gap bets used, mean gap profit, mean matched control profit)"""
    c = collections.defaultdict(lambda: [0.0, 0])
    for r in rs:
        if r["ev"] < .01 - 1e-12: c[r["cell"]][0] += r["pl"]; c[r["cell"]][1] += 1
    g = [r for r in rs if r["ev"] >= .01 - 1e-12 and c[r["cell"]][1]] if rs else []
    if not g: return 0, 0.0, 0.0
    return len(g), sum(r["pl"] for r in g) / len(g), sum(c[r["cell"]][0] / c[r["cell"]][1] for r in g) / len(g)
def boot(rs, fn, n=2000):
    by = collections.defaultdict(list)
    for r in rs: by[r["g"]].append(r)
    v = list(by.values()); rng = random.Random(7)
    o = sorted(fn([r for x in rng.choices(v, k=len(v)) for r in x]) for _ in range(n)); return 100 * o[n // 20], 100 * o[-n // 20 - 1]
def diff(rs): _, a, b = excess(rs); return a - b
def roi(rs): return sum(r["pl"] for r in rs) / len(rs) if rs else 0.0


out = ["early unders, read A, graded %d, nights %d, last %s" % (len(rows), len({r["day"] for r in rows}), max(r["day"] for r in rows))]
for per, sel in (("all nights to 12-27", lambda r: r["day"] < FWD), ("Q16a nights 11-04 to 12-27", lambda r: Q16_START <= r["day"] < FWD), ("fwd", lambda r: r["day"] >= FWD)):
    for band, hs in ((">= 6.5 h", lambda h: h >= 6.5), ("< 6.5 h", lambda h: h < 6.5), ("any", lambda h: True)):
        rs = [r for r in rows if sel(r) and hs(r["h"])]
        if not rs: out.append("%s | %s: none" % (per, band)); continue
        n, a, b = excess(rs); out.append("%s | %s: gap n %d (of %d) ROI %+.1f%% | matched control %+.1f%% (pool %d, raw %+.1f%%) | excess %+.1f [%+.1f, %+.1f]" % (
            (per, band, n, sum(r["ev"] >= .01 - 1e-12 for r in rs), 100 * a, 100 * b, sum(r["ev"] < .01 - 1e-12 for r in rs),
             100 * roi([r for r in rs if r["ev"] < .01 - 1e-12]), 100 * (a - b)) + boot(rs, diff)))
        if per == "fwd": continue
        for i, nm in enumerate(NAMES):
            x = [r for r in rs if sum(r["ev"] >= e - 1e-12 for e in EDGES) == i]
            if x: out.append("      EV %-10s n %5d ROI %+.1f%% [%+.1f, %+.1f]" % ((nm, len(x), 100 * roi(x)) + boot(x, roi)))
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "eu_results.txt"), "w", newline="\n").write(txt + "\n")
