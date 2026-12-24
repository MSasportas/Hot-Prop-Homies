"""RT1 (nba) / ST1a,b (nhl). Registered in HYPOTHESES.md Run 58 before any run.
Usage, from sports/<sport>: python -I research/code/run58/rt_st.py <nhl|nba>
Same file lives under each sport's run57 dir. Reuses run55's grading/CI loaders."""
import os, sys, random, collections, statistics
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-24"; MOVE = .02; MINB = 3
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
EVMIN = .02
def gaps(P, m):
    """{(pid,line): (side, price, ev)} best-side EV of HR vs median fair of >=3 other books at fetch P."""
    out = {}
    bk = books(P, m)
    for k, q in hr(P, m).items():
        if q.get("over") is None or q.get("under") is None: continue
        fs = [fo(bk[b].get(k)) for b in bk]; fs = [x for x in fs if x is not None]
        if len(fs) < 3: continue
        med = S.median(fs)
        for sd in ("over", "under"):
            pr = q[sd]; p = med if sd == "over" else 1 - med
            if -200 <= pr <= 200 and p * dec(pr) - 1 >= EVMIN: out[k] = (sd, pr, p * dec(pr) - 1, bk)
    return out
def close(later, m, k, sd, bk):
    if not later: return None
    b2 = books(later[-1], m); fs = [fo(b2.get(b, {}).get(k)) for b in bk]; fs = [x for x in fs if x is not None]
    if not fs: return None
    c = S.median(fs); return c if sd == "over" else 1 - c
days = t.load_days(); R = collections.defaultdict(list)
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs if f.get(KEY) in tuple(READS)}
        seen = set()
        for i, r in enumerate(READS):
            if r not in rd or (SPORT == "nhl" and r == "A"): continue
            N = rd[r]; later = [x for x in fs if x["at"] > N["at"]]
            for m in MARKETS:
                if m not in (N.get("markets") or {}): continue
                g = gaps(N, m)
                prev = gaps(rd[READS[i - 1]], m) if SPORT == "nhl" and READS[i - 1] in rd and m in (rd[READS[i - 1]].get("markets") or {}) else {}
                for k, (sd, pr, ev, bk) in g.items():
                    if (k[0], m) in seen: continue
                    seen.add((k[0], m))
                    e = dict(day=day, gid=gid, price=pr, res=grade(gid, k[0], m, k[1], sd), close=close(later, m, k, sd, bk))
                    if SPORT == "nba": R["RT1 read " + r].append(e)
                    else:
                        pv = prev.get(k); R["ST1a persistent" if pv and pv[0] == sd and pv[1] == pr else "ST1b fresh"].append(e)
out = ["%s nights %d fwd from %s (gap bets EV>=%.2f vs median of >=3 books)" % (SPORT, len(days), FWD, EVMIN)]
for tag in sorted(R):
    es = R[tag]; out += [rep(tag + " disc", [e for e in es if e["day"] < FWD]), rep(tag + " fwd", [e for e in es if e["day"] >= FWD])]
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "rt_st_results_%s.txt" % SPORT), "w").write(txt + "\n")
