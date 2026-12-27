"""Run 62: slate_*_gap and newly/old_listed_gap. Registered in HYPOTHESES.md (Run 62) before any run.
Usage, from sports/<sport>: python -I research/code/run62/sl.py <nhl|nba>. Stored data only; reuses the run31 loaders."""
import collections, datetime, os, random, statistics as S, sys
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-27"; EV = .02; EXCH = ("novig", "prophetx")
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY, MARKETS, ODD_READS = "pull", ("shots",), "BC"
    pairs, fo, grade, dec = (lambda m: t.pairs(m)), t.fair, t.grade, t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah, odds
    KEY, MARKETS, ODD_READS = "read", ("points", "rebounds", "assists", "threes"), "ABCD"
    box = ah._load_box(); fo = ah._fo
    def pairs(m): return odds.pairs((m or {}).get("outcomes"))
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)


def iso(x): return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
def fresh(f, b, m):
    u = f["others"][b][m].get("last_update")
    return bool(u) and (iso(f["at"]) - iso(u)).total_seconds() < 3600
def books(f, m): return {b: pairs(v[m]) for b, v in (f.get("others") or {}).items() if v.get(m)}
def mains(q):
    """player -> two-sided line whose no-vig over is closest to .5"""
    best = {}
    for (pid, line), x in q.items():
        p = fo(x)
        if p is not None and (pid not in best or abs(p - .5) < best[pid][0]): best[pid] = (abs(p - .5), line)
    return {k: v[1] for k, v in best.items()}
def close(last, k, m, side, skip=()):
    ps = [p for b, q in last.get(m, {}).items() if b not in skip for p in [fo(q.get(k))] if p is not None]
    if not ps: return None
    p = S.median(ps); return p if side == "over" else 1 - p


def un(e, side=None):
    r = e["res"] if side is None else e["both"][side][1]; p = e["price"] if side is None else e["both"][side][0]
    return dec(p) - 1 if r == "W" else -1.0 if r == "L" else 0.0
def ci(g):
    by = collections.defaultdict(list)
    for e in g: by[e["day"], e["gid"]].append(un(e))
    v = [(sum(x), len(x)) for x in by.values()]; r = random.Random(7); o = []
    for _ in range(3000):
        s = r.choices(v, k=len(v)); o.append(100 * sum(a for a, _ in s) / sum(n for _, n in s))
    o.sort(); return o[150], o[2849]
def rep(tag, es):
    g = [e for e in es if e["res"] in "WL"]
    if not g: return "%-34s bets %d graded 0" % (tag, len(es))
    w = sum(e["res"] == "W" for e in g); u = sum(map(un, g)); roi = 100 * u / len(g); r = random.Random(11)
    def clv(k):
        c = [e[k] * dec(e["price"]) - 1 for e in es if e[k] is not None]
        return "%+.1f%% (n %d)" % (100 * sum(c) / len(c), len(c)) if c else "n/a"
    # placebo: random side, both sides must be inside the price band
    two = [(un(e, "over"), un(e, "under")) for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))]
    base = 100 * sum(un(e) for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))) / max(1, len(two))
    sh = [100 * sum(r.choice(x) for x in two) / len(two) for _ in range(1000)] if two else []
    pl = "%+.1f%%, >= real %.1f%%" % (sum(sh) / 1000, sum(x >= base for x in sh) / 10) if sh else "n/a"
    ov = sum(e["side"] == "over" for e in g)
    return "%-34s n %d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f, %+.1f] CLV %s ex-exch %s | overs %d | placebo %s" % (
        (tag, len(g), w, len(g) - w, u, roi) + ci(g) + (clv("close"), clv("close_x"), ov, pl))



R = collections.defaultdict(list); days = t.load_days()
size = {d: len(g) for d, g in days.items()}; MED = S.median(size.values())
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}; seen = set(); listed = set()
        for r in "ABCD":
            if r not in rd: continue
            N = rd[r]; late = [x for x in fs if x["at"] > N["at"]]
            last = {m: books(late[-1], m) for m in MARKETS} if late else {}
            for m in MARKETS:
                H = pairs((N.get("markets") or {}).get(m)); bk = books(N, m); hm = mains(H)
                earlier = {pid for (g, mm, pid) in listed if mm == m and g == gid}; had_market = bool(earlier)
                for pid, line in hm.items():
                    k = (pid, line); h = H[k]
                    if r in "BC" and (pid, m) not in seen:
                        ps = [p for b, q in bk.items() if fresh(N, b, m) for p in [fo(q.get(k))] if p is not None]
                        if len(ps) >= 3:
                            p = S.median(ps); e = {"over": p * dec(h["over"]) - 1, "under": (1 - p) * dec(h["under"]) - 1}
                            ok = [s for s in e if -200 <= h[s] <= 200]
                            if ok:
                                s = max(ok, key=e.get)
                                if e[s] >= EV:
                                    seen.add((pid, m)); both = {x: (h[x], grade(gid, pid, m, line, x)) for x in ("over", "under")}
                                    row = dict(day=day, gid=gid, m=m, side=s, price=h[s], res=both[s][1], both=both,
                                               close=close(last, k, m, s), close_x=None)
                                    R["slate_big_gap" if size[day] > MED else "slate_small_gap"].append(row)
                                    if pid in earlier: R["old_listed_gap"].append(row)
                                    elif had_market: R["newly_listed_gap"].append(row)
                for pid in hm: listed.add((gid, m, pid))
out = ["%s odds nights %d, last %s, forward from %s, median slate %.1f games" % (SPORT, len(days), max(days), FWD, MED)]
for tag in sorted(R):
    for name, es in (("disc", [e for e in R[tag] if e["day"] < FWD]), ("fwd", [e for e in R[tag] if e["day"] >= FWD])):
        out.append(rep(tag + " " + name, es))
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in R[tag] if e["m"] == m]) for m in MARKETS]
def diff(a, b):
    by = lambda es: collections.defaultdict(list)
    ga = [e for e in R[a] if e["res"] in "WL"]; gb = [e for e in R[b] if e["res"] in "WL"]
    keys = sorted({(e["day"], e["gid"]) for e in ga + gb}); A = collections.defaultdict(list); B = collections.defaultdict(list)
    for e in ga: A[e["day"], e["gid"]].append(un(e))
    for e in gb: B[e["day"], e["gid"]].append(un(e))
    r = random.Random(5); o = []
    for _ in range(3000):
        s = r.choices(keys, k=len(keys)); na = sum(len(A[x]) for x in s); nb = sum(len(B[x]) for x in s)
        if na and nb: o.append(100 * (sum(sum(A[x]) for x in s) / na - sum(sum(B[x]) for x in s) / nb))
    o.sort(); return "%s minus %s ROI diff CI90 [%+.1f, %+.1f] (n %d vs %d)" % (a, b, o[len(o) // 20], o[-len(o) // 20 - 1], len(ga), len(gb))
out.append(diff("slate_big_gap", "slate_small_gap")); out.append(diff("newly_listed_gap", "old_listed_gap"))
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "sl_results_%s.txt" % SPORT, ), "w", newline="\n").write(txt + "\n")
