"""Run 61: odd_line_exchange_* and exchange_one_sided_*. Registered in HYPOTHESES.md (Run 61) before any run.
Usage, from sports/<sport>: python -I research/code/run61/ex.py <nhl|nba>. Stored data only; reuses the run31 loaders."""
import collections, datetime, os, random, statistics as S, sys
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-26"; EV = .02; EXCH = ("novig", "prophetx")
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
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}; seen = set()
        for r in "ABCD":
            if r not in rd: continue
            N = rd[r]; late = [x for x in fs if x["at"] > N["at"]]
            last = {m: books(late[-1], m) for m in MARKETS} if late else {}
            for m in MARKETS:
                H = pairs((N.get("markets") or {}).get(m)); bk = books(N, m); hm = mains(H)
                om = [mains(q) for q in bk.values()]; ex = {b: bk[b] for b in EXCH if b in bk and fresh(N, b, m)}
                for pid, line in hm.items():
                    k = (pid, line); h = H[k]
                    def add(tag, fam, side):
                        if (fam, pid, m) in seen or not -200 <= h[side] <= 200: return
                        seen.add((fam, pid, m))
                        both = {s: (h[s], grade(gid, pid, m, line, s)) for s in ("over", "under")}
                        R[tag].append(dict(day=day, gid=gid, m=m, side=side, price=h[side], res=both[side][1], both=both,
                                           close=close(last, k, m, side), close_x=close(last, k, m, side, EXCH)))
                    ls = [o[pid] for o in om if pid in o]
                    if r in ODD_READS and len(ls) >= 3 and abs(line - S.median(ls)) >= .5:
                        ps = [p for q in ex.values() for p in [fo(q.get(k))] if p is not None]
                        if ps:
                            p = sum(ps) / len(ps); e = {"over": p * dec(h["over"]) - 1, "under": (1 - p) * dec(h["under"]) - 1}
                            ok = [s for s in e if -200 <= h[s] <= 200]
                            if ok:
                                s = max(ok, key=e.get); hit = e[s] >= EV
                                add("odd_line_exchange_" + ("value" if hit else "rest"), "v" if hit else "r", s)
                    if r != "D":
                        off = {s for q in ex.values() for s in ("over", "under") if (q.get(k) or {}).get(s) is not None}
                        if len(off) == 1:
                            s = off.pop()
                            add("exchange_one_sided_listed", "l", s)
                            add("exchange_one_sided_missing", "m", "under" if s == "over" else "over")
out = ["%s odds nights %d, last %s, forward from %s" % (SPORT, len(days), max(days), FWD)]
for tag in sorted(R):
    for name, es in (("disc", [e for e in R[tag] if e["day"] < FWD]), ("fwd", [e for e in R[tag] if e["day"] >= FWD])):
        out.append(rep(tag + " " + name, es))
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in R[tag] if e["m"] == m]) for m in MARKETS]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "ex_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
