"""Run 67: predicted_close_gap / predicted_only_gap / median_only_gap. Registered in HYPOTHESES.md (Run 67) before any run.
Usage, from sports/<sport>: python -I research/code/run67/pc.py <nhl|nba>. Stored data only; loaders from run31. Needs numpy."""
import collections, datetime, math, os, random, statistics as S, sys
import numpy as np
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
FWD = "2026-12-29"; LAM = 25.0; MIN_TRAIN = 500; EDGE = .02
BOOKS = ("draftkings", "fanduel", "betmgm", "espnbet", "betonlineag", "betrivers", "pinnacle", "novig", "prophetx")
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY, MARKETS, READS, MINB = "pull", ("shots",), ("A", "B"), 3
    pairs, fo, grade, dec = t.pairs, t.fair, t.grade, t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah, odds
    KEY, MARKETS, READS, MINB = "read", ("points", "rebounds", "assists", "threes"), ("A", "B", "C"), 2
    box = ah._load_box(); fo = ah._fo
    def pairs(m): return odds.pairs((m or {}).get("outcomes"))
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)


def iso(x): return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
def logit(p): return math.log(p / (1 - p))
def expit(x): return 1 / (1 + math.exp(-x))
def books(f, m):
    """book -> {(pid, line): no-vig over}, quotes under 60 min old"""
    out = {}
    for b, v in (f.get("others") or {}).items():
        u = (v.get(m) or {}).get("last_update")
        if u and (iso(f["at"]) - iso(u)).total_seconds() < 3600:
            out[b] = {k: p for k, q in pairs(v[m]).items() for p in [fo(q)] if p is not None and 0 < p < 1}
    return out


def rows_of(day, byg):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}
        fs = [f for f in fs if f.get(KEY) in ("A", "B", "C", "D") and rd[f[KEY]] is f]  # sorted by time
        for f in fs:
            if f[KEY] not in READS: continue
            for m in MARKETS:
                H = pairs((f.get("markets") or {}).get(m)); best = {}
                for k, q in H.items():
                    p = fo(q)
                    if p is not None and (k[0] not in best or abs(p - .5) < best[k[0]][0]): best[k[0]] = (abs(p - .5), k)
                bk = books(f, m); lb = books(fs[-1], m) if fs[-1]["at"] > f["at"] else {}
                for _, k in best.values():
                    now = {b: q[k] for b, q in bk.items() if k in q}
                    if len(now) < MINB: continue
                    late = [q[k] for q in lb.values() if k in q]; m0 = logit(S.median(now.values()))
                    yield dict(day=day, gid=gid, pid=k[0], line=k[1], m=m, read=f[KEY], h=H[k], m0=m0,
                               x=[1.0, m0] + [logit(now[b]) - m0 if b in now else 0.0 for b in BOOKS],
                               m1=logit(S.median(late)) if len(late) >= MINB else None)


def un(e, side=None):
    r = e["both"][side or e["side"]][1]; p = e["both"][side or e["side"]][0]
    return dec(p) - 1 if r == "W" else -1.0 if r == "L" else 0.0
def ci(g):
    by = collections.defaultdict(list)
    for e in g: by[e["day"], e["gid"]].append(un(e))
    v = [(sum(x), len(x)) for x in by.values()]; r = random.Random(7); o = []
    for _ in range(3000):
        s = r.choices(v, k=len(v)); o.append(100 * sum(a for a, _ in s) / sum(n for _, n in s))
    o.sort(); return o[150], o[2849]
def rep(tag, es):
    g = [e for e in es if e["both"][e["side"]][1] in "WL"]
    if not g: return "%-28s bets %d graded 0" % (tag, len(es))
    w = sum(un(e) > 0 for e in g); u = sum(map(un, g)); r = random.Random(11)
    c = [e["clv"] for e in es if e["clv"] is not None]
    two = [e for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))]
    base = sum(map(un, two)); sh = [sum(un(e, r.choice(("over", "under"))) for e in two) for _ in range(1000)]
    return "%-28s n %d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f, %+.1f] CLV %s | overs %d | placebo >= real %.1f%%" % (
        (tag, len(g), w, len(g) - w, u, 100 * u / len(g)) + ci(g) +
        ("%+.1f%% (n %d)" % (100 * S.mean(c), len(c)) if c else "n/a", sum(e["side"] == "over" for e in g), sum(x >= base for x in sh) / 10))


# running normal equations per read, so each night's fit sees strictly earlier nights only
P = len(BOOKS) + 2; XX = {r: np.zeros((P, P)) for r in READS}; XY = {r: np.zeros(P) for r in READS}; N = collections.Counter()
PEN = np.diag([0.0] + [LAM] * (P - 1)); R = collections.defaultdict(list); skill = collections.defaultdict(list); W = {}
days = t.load_days()
for day, byg in sorted(days.items()):
    rows = list(rows_of(day, byg)); seen = set()
    W = {r: np.linalg.solve(XX[r] + PEN, XY[r]) for r in READS if N[r] >= MIN_TRAIN}
    for e in rows:
        if e["read"] not in W: continue
        d = float(np.dot(W[e["read"]], e["x"])); f1, f0 = expit(e["m0"] + d), expit(e["m0"])
        if e["m1"] is not None: skill[e["read"]].append((e["m1"] - e["m0"], d))
        both = None
        def ev(fp, s): return (fp if s == "over" else 1 - fp) * dec(e["h"][s]) - 1
        ok = [s for s in ("over", "under") if -200 <= e["h"][s] <= 200]
        if not ok: continue
        sp, sm = max(ok, key=lambda s: ev(f1, s)), max(ok, key=lambda s: ev(f0, s)); tags = []
        if ev(f1, sp) >= EDGE:
            tags.append(("predicted_close_gap", sp))
            if ev(f0, sp) < EDGE: tags.append(("predicted_only_gap", sp))
        if ev(f0, sm) >= EDGE and ev(f1, sm) < EDGE: tags.append(("median_only_gap", sm))
        for tag, s in tags:
            if (tag, e["gid"], e["pid"], e["m"]) in seen: continue
            seen.add((tag, e["gid"], e["pid"], e["m"]))
            both = both or {z: (e["h"][z], grade(e["gid"], e["pid"], e["m"], e["line"], z)) for z in ("over", "under")}
            R[tag].append(dict(day=day, gid=e["gid"], m=e["m"], read=e["read"], side=s, both=both, clv=None if e["m1"] is None else ev(expit(e["m1"]), s)))
    for e in rows:
        if e["m1"] is None: continue
        x = np.array(e["x"]); XX[e["read"]] += np.outer(x, x); XY[e["read"]] += x * (e["m1"] - e["m0"]); N[e["read"]] += 1
out = ["%s odds nights %d, last %s, forward from %s, training rows %s" % (SPORT, len(days), max(days), FWD, dict(N))]
for r in READS:
    if skill[r]:
        a = np.array(skill[r]); out.append("skill read %s: rows %d, variance of the later move explained out of sample %+.1f%%, corr %+.2f" % (
            r, len(a), 100 * (1 - ((a[:, 0] - a[:, 1]) ** 2).sum() / (a[:, 0] ** 2).sum()), np.corrcoef(a.T)[0, 1]))
        out.append("   last weights: " + ", ".join("%s %+.2f" % z for z in zip(("const", "m0") + BOOKS, W[r])))
for tag in ("predicted_close_gap", "predicted_only_gap", "median_only_gap"):
    disc = [e for e in R[tag] if e["day"] < FWD]
    out += [rep(tag + " disc", disc), rep(tag + " fwd", [e for e in R[tag] if e["day"] >= FWD])]
    out += ["   " + rep("read " + r, [e for e in disc if e["read"] == r]) for r in READS]
    out += ["   " + rep(s, [e for e in disc if e["side"] == s]) for s in ("over", "under")]
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in disc if e["m"] == m]) for m in MARKETS]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "pc_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
