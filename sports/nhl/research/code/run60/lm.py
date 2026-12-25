"""line_mismatch_follow/fade. Registered in HYPOTHESES.md Run 60 before any run.
Usage, from sports/<sport>: python -I research/code/run60/lm.py <nhl|nba>. Reuses run58 loaders (same file layout; run31 on path)."""
import os, sys, random, collections, statistics
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-25"; MOVE = .02; MINB = 3
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY = "pull"; MARKETS = ("shots",); READS = "ABC"
    def books(f, m): return {b: t.pairs(v.get(m)) for b, v in (f.get("others") or {}).items() if v.get(m)}
    def hr(f, m): return t.pairs((f.get("markets") or {}).get(m)) if m in (f.get("markets") or {}) else {}
    def fo(q): return t.fair(q)
    def grade(gid, pid, m, line, side): return t.grade(gid, pid, m, line, side)
    dec = t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah
    KEY = "read"; MARKETS = ("points", "rebounds", "assists", "threes"); READS = "ABCD"; box = ah._load_box()
    def books(f, m): return {b: ah._bk(f, b, m) for b in (f.get("others") or {})}
    def hr(f, m): return ah._hr(f, m)
    def fo(q): return ah._fo(q)
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)
def un(e): return (dec(e["price"]) - 1) if e["res"] == "W" else (-1.0 if e["res"] == "L" else 0.0)
def ci(es, a=.10):
    g = collections.defaultdict(list)
    for e in es:
        if e["res"] in ("W", "L"): g[(e["day"], e["gid"])].append(un(e))
    ks = list(g)
    if not ks: return None
    r = random.Random(7); v = []
    for _ in range(3000):
        s = [r.choice(ks) for _ in ks]; n = sum(len(g[k]) for k in s)
        if n: v.append(sum(sum(g[k]) for k in s) / n * 100)
    v.sort(); return v[int(a / 2 * len(v))], v[int((1 - a / 2) * len(v)) - 1]
def rep(tag, es):
    g = [e for e in es if e["res"] in ("W", "L")]; w = sum(e["res"] == "W" for e in g); u = sum(un(e) for e in g); c = ci(es)
    cl = [e["close"] * dec(e["price"]) - 1 for e in es if e.get("close") is not None]
    return "%-24s n %4d W-L %d-%d %+7.2fu ROI %s CI90 %s CLV %s (n %d)" % (tag, len(g), w, len(g) - w, u,
        ("%+.1f%%" % (u / len(g) * 100)) if g else "-", ("[%+.1f,%+.1f]" % c) if c else "-", ("%+.1f%%" % (sum(cl) / len(cl) * 100)) if cl else "-", len(cl))
import statistics as S
def mains(bk):
    """player -> (line, over price, under price, fair) with fair closest to .5 among two-sided lines."""
    out = {}
    for (pid, line), q in bk.items():
        f = fo(q)
        if f is None: continue
        if pid not in out or abs(f - .5) < abs(out[pid][3] - .5): out[pid] = (line, q["over"], q["under"], f)
    return out
def close(later, m, k, sd, bkn):
    if not later: return None
    b2 = books(later[-1], m); fs = [fo(b2.get(b, {}).get(k)) for b in bkn]; fs = [x for x in fs if x is not None]
    if not fs: return None
    c = S.median(fs); return c if sd == "over" else 1 - c
days = t.load_days(); R = collections.defaultdict(list)
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs if f.get(KEY) in tuple(READS)}
        seen = set()
        for r in READS:
            if r not in rd or (SPORT == "nhl" and r == "A"): continue
            N = rd[r]; later = [x for x in fs if x["at"] > N["at"]]
            for m in MARKETS:
                if m not in (N.get("markets") or {}): continue
                bk = books(N, m); H = mains(hr(N, m))
                om = [mains({k: v for k, v in q.items()}) for q in [bk[b] for b in bk]]
                for pid, (line, po, pu, _) in H.items():
                    if (pid, m) in seen: continue
                    ls = [o[pid][0] for o in om if pid in o]
                    if len(ls) < 3: continue
                    cl = S.median(ls)
                    if abs(line - cl) < .5: continue
                    seen.add((pid, m)); sd = "over" if line < cl else "under"
                    for tag, s in (("follow", sd), ("fade", "under" if sd == "over" else "over")):
                        pr = po if s == "over" else pu
                        if not -200 <= pr <= 200: continue
                        bkn = [b for b in bk if (pid, line) in bk[b]]
                        R["LM " + tag].append(dict(day=day, gid=gid, price=pr, res=grade(gid, pid, m, line, s), close=close(later, m, (pid, line), s, bkn)))
out = ["%s nights %d fwd from %s (HR main line vs median main line of >=3 books, diff>=0.5)" % (SPORT, len(days), FWD)]
for tag in sorted(R):
    es = R[tag]; out += [rep(tag + " disc", [e for e in es if e["day"] < FWD]), rep(tag + " fwd", [e for e in es if e["day"] >= FWD])]
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "lm_results_%s.txt" % SPORT), "w").write(txt + "\n")
