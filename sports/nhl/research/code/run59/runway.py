"""early_gap_long_runway. Registered in HYPOTHESES.md Run 59 before any run.
Usage, from sports/nhl: python -I research/code/run59/runway.py [scores.json]
Needs a fresh research/fwd/scores.json (run score_fwd.py first), or pass the path to one."""
import collections, json, os, random, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
scores = sys.argv[1] if len(sys.argv) > 1 else "research/fwd/scores.json"
sys.argv = [sys.argv[0], "."]
sys.path.insert(0, os.path.join(HERE, "..", "fwd"))
import score_fwd as sf

BANDS = ("SHORT <5h", "MID 5-6.5h", "LONG >6.5h")
bets = [b for b in json.load(open(scores))["bets"]["Q1b"] if b["pull"] == "A"]
info = {d: (sf.shadow(d)[1], {(r["game"], r["pid"], r["line"], r["over"], r["under"]): r["at"] for r in sf.reads_for(d) if r["pull"] == "A"})
        for d in {b["date"] for b in bets}}
no_start = 0
for b in bets:
    start, reads = info[b["date"]]
    at = [t for (g, p, l, o, u), t in reads.items() if (g, p, l) == (b["game"], b["pid"], b["line"]) and (o if b["side"] == "over" else u) == b["price"]]
    if not at or b["game"] not in start:
        no_start += 1
        continue
    h = (start[b["game"]] - min(at)).total_seconds() / 3600
    b["band"] = BANDS[0 if h < 5 else 1 if h <= 6.5 else 2]
bets = [b for b in bets if "band" in b]


def line(tag, bs):
    g = [b["pl"] for b in bs if b["pl"] is not None]
    if not g:
        return "%-24s n 0" % tag
    c = [b["clv"] for b in bs if b["clv"] is not None]
    lo, hi = boot(lambda s: statistics.mean(b["pl"] for b in s) if s else None, bs)
    return "%-24s n %4d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f,%+.1f] CLV %s" % (tag, len(g), sum(x > 0 for x in g), sum(x < 0 for x in g), sum(g),
        100 * statistics.mean(g), 100 * lo, 100 * hi, "%+.1f%% (n %d)" % (100 * statistics.mean(c), len(c)) if c else "-")


def boot(stat, bs, reps=3000):
    games = collections.defaultdict(list)
    for b in bs:
        if b["pl"] is not None:
            games[(b["date"], b["game"])].append(b)
    keys, rng, out = list(games), random.Random(7), []
    for _ in range(reps):
        v = stat([b for k in rng.choices(keys, k=len(keys)) for b in games[k]])
        if v is not None:
            out.append(v)
    out.sort()
    return out[int(.05 * len(out))], out[int(.95 * len(out)) - 1]


def diff(s):
    a = [b["pl"] for b in s if b["band"] == BANDS[2]]
    r = [b["pl"] for b in s if b["band"] != BANDS[2]]
    return statistics.mean(a) - statistics.mean(r) if a and r else None


out = ["Q1b bets at read A, %s to %s; %d dropped (no start time or read)" % (min(b["date"] for b in bets), max(b["date"] for b in bets), no_start)]
out += [line(band, [b for b in bets if b["band"] == band]) for band in BANDS]
out += [line("rest (SHORT + MID)", [b for b in bets if b["band"] != BANDS[2]])]
lo, hi = boot(diff, bets)
out += ["LONG minus rest: %+.1f pts CI90 [%+.1f,%+.1f]" % (100 * diff([b for b in bets if b["pl"] is not None]), 100 * lo, 100 * hi)]
out += [line("  unders only, " + band + " (context)", [b for b in bets if b["band"] == band and b["side"] == "under"]) for band in BANDS]
txt = "\n".join(out)
print(txt)
open(os.path.join(HERE, "runway_results.txt"), "w").write(txt + "\n")
