"""Shared scoring helpers for Run 56: units, game-clustered bootstrap CI, one-line report."""
import collections, random, statistics


def dec(a):
    return 1.0 + (100.0 / -a if a < 0 else a / 100.0)


def units(e):
    return dec(e["price"]) - 1 if e["res"] == "W" else (-1.0 if e["res"] == "L" else 0.0)


def ci(es, a=.10, reps=3000):
    games = collections.defaultdict(list)
    for e in es:
        if e["res"] in "WL":
            games[(e["day"], e["gid"])].append(units(e))
    if not games:
        return None
    keys, rng, out = list(games), random.Random(7), []
    for _ in range(reps):
        s = [u for k in rng.choices(keys, k=len(keys)) for u in games[k]]
        out.append(sum(s) / len(s) * 100)
    out.sort()
    return out[int(a / 2 * reps)], out[int((1 - a / 2) * reps) - 1]


def report(tag, es):
    g = [e for e in es if e["res"] in "WL"]
    if not g:
        return "%-34s n 0 graded (%d triggered)" % (tag, len(es))
    w, u = sum(e["res"] == "W" for e in g), sum(map(units, g))
    clv = [e["close"] * dec(e["price"]) - 1 for e in es if e.get("close") is not None]
    return "%-34s n %4d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f,%+.1f] CLV %s" % (
        tag, len(g), w, len(g) - w, u, u / len(g) * 100, *ci(es),
        "%+.1f%% (n %d)" % (statistics.mean(clv) * 100, len(clv)) if clv else "-")
