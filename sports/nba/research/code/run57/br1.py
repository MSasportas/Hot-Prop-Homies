"""BR1a/b (both sports): BREADTH STEAM. Registered in HYPOTHESES.md Run 57 before any run.
Usage, from sports/<sport>: python -I research/code/run57/br1.py <nhl|nba>
Same file lives under each sport's run57 dir. Reuses run55's grading/CI loaders."""
import os, sys, random, collections, statistics
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-23"; MOVE = .02; MINB = 3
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
days = t.load_days(); F, D = [], []; seen = set(); nights = len(days)
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs if f.get(KEY) in tuple(READS)}
        for r0, r1 in zip(READS, READS[1:]):
            if r0 not in rd or r1 not in rd: continue
            P, N = rd[r0], rd[r1]; later = [x for x in fs if x["at"] > N["at"]]
            for m in MARKETS:
                if m not in (N.get("markets") or {}): continue
                bp, bn = books(P, m), books(N, m); hn, hp = hr(N, m), hr(P, m)
                for k, qN in hn.items():
                    if qN.get("over") is None or qN.get("under") is None: continue
                    mv = []
                    for b in bn:
                        a, c = fo(bp.get(b, {}).get(k)), fo(bn[b].get(k))
                        if a is not None and c is not None: mv.append(c - a)
                    up = sum(x >= MOVE for x in mv); dn = sum(x <= -MOVE for x in mv)
                    if max(up, dn) < MINB or min(up, dn) > 0: continue
                    side = "over" if up > dn else "under"; opp = "under" if side == "over" else "over"
                    qP = hp.get(k)
                    if not qP or qP.get(side) != qN.get(side): continue          # HR stale: same-side price unchanged
                    if (day, gid, k[0], m) in seen: continue
                    def mk(sd):
                        pr = qN.get(sd)
                        if pr is None or not -200 <= pr <= 200: return None
                        cl = None
                        if later:
                            fs_ = [fo(books(later[-1], m).get(b, {}).get(k)) for b in bn]; fs_ = [x for x in fs_ if x is not None]
                            if fs_: cl = statistics.median(fs_); cl = cl if sd == "over" else 1 - cl
                        return dict(day=day, gid=gid, pid=k[0], m=m, price=pr, res=grade(gid, k[0], m, k[1], sd), close=cl)
                    a, b_ = mk(side), mk(opp)
                    if a: seen.add((day, gid, k[0], m)); F.append(a); b_ and D.append(b_)
out = ["%s BR1 nights %d fwd from %s (move>=%.2f, >=%d books same way, none opposite, HR same-side price unchanged)" % (SPORT, nights, FWD, MOVE, MINB)]
for tag, es in (("BR1a follow", F), ("BR1b fade", D)):
    out += [rep(tag + " disc", [e for e in es if e["day"] < FWD]), rep(tag + " fwd", [e for e in es if e["day"] >= FWD])]
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "br1_results_%s.txt" % SPORT), "w").write(txt + "\n")
