"""RV1a/b + PH1a/b (both sports). Registered in HYPOTHESES.md Run 55. Usage (from sports/<sport>): python -I research/code/run55/rv_ph.py <nhl|nba>
Copy of the same file lives under each sport's run55 dir."""
import os, sys, random, collections
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-22"
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY = "pull"; MARKETS = ("shots",)
    def pin(f, m): return t.pairs(((f.get("others") or {}).get("pinnacle") or {}).get(m))
    def hr(f, m): return t.pairs((f.get("markets") or {}).get(m)) if m in (f.get("markets") or {}) else {}
    def fo(q): return t.fair(q)
    def grade(gid, pid, m, line, side): return t.grade(gid, pid, m, line, side)
    dec = t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah
    KEY = "read"; MARKETS = ("points", "rebounds", "assists", "threes"); box = ah._load_box()
    def pin(f, m): return ah._bk(f, "pinnacle", m)
    def hr(f, m): return ah._hr(f, m)
    def fo(q): return ah._fo(q)
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)
def un(e): return (dec(e["price"]) - 1) if e["res"] == "W" else (-1.0 if e["res"] == "L" else 0.0)
def be(a): return (-a) / (-a + 100.0) if a < 0 else 100.0 / (a + 100.0)
def hold(q): return be(q["over"]) + be(q["under"]) - 1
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
    return "%-26s n %4d W-L %d-%d %+7.2fu ROI %s CI90 %s CLV %s" % (tag, len(g), w, len(g) - w, u,
        ("%+.1f%%" % (u / len(g) * 100)) if g else "-", ("[%+.1f,%+.1f]" % c) if c else "-", ("%+.1f%%" % (sum(cl) / len(cl) * 100)) if cl else "-")
def one(es):
    s = set(); r = []
    for e in es:
        k = (e["day"], e["pid"], e["m"])
        if k not in s: s.add(k); r.append(e)
    return r
days = t.load_days(); RVF, RVD, PH = [], [], []
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs if f.get(KEY) in ("A", "B", "C")}
        if not all(k in rd for k in "ABC"): continue
        A, B, C = rd["A"], rd["B"], rd["C"]
        later = [x for x in fs if x["at"] > C["at"]]
        for m in MARKETS:
            if m not in (C.get("markets") or {}): continue
            hB, hC = hr(B, m), hr(C, m); pa, pb, pc = pin(A, m), pin(B, m), pin(C, m)
            for k, qC in hC.items():
                if qC.get("over") is None or qC.get("under") is None: continue
                def close(side):
                    if not later: return None
                    f = fo(pin(later[-1], m).get(k))
                    return None if f is None else (f if side == "over" else 1 - f)
                def mk(side, pr, **x):
                    return dict(day=day, gid=gid, pid=k[0], m=m, line=k[1], side=side, price=pr, res=grade(gid, k[0], m, k[1], side), close=close(side), **x)
                fA, fB, fC = fo(pa.get(k)), fo(pb.get(k)), fo(pc.get(k))
                if fA is None or fB is None or fC is None: continue
                d1, d2 = fB - fA, fC - fB
                qB = hB.get(k)
                # RV1: A->B move >= .03 then B->C reversal >= .02; bet the B->C direction while HR's same-side price is unchanged
                if abs(d1) >= .03 and abs(d2) >= .02 and d1 * d2 < 0 and qB and qB.get("over") is not None:
                    side = "over" if d2 > 0 else "under"; opp = "under" if side == "over" else "over"
                    if qB.get(side) == qC.get(side) and qC.get(side) is not None and -200 <= qC[side] <= 200:
                        RVF.append(mk(side, qC[side]))
                        if qC.get(opp) is not None and -200 <= qC[opp] <= 200: RVD.append(mk(opp, qC[opp]))
                # PH1: gap bets EV >= +2% vs Pinnacle fair at C (same line), split by Pinnacle hold
                pq = pc.get(k); ph = hold(pq) if pq and pq.get("over") is not None and pq.get("under") is not None else None
                if ph is not None:
                    for side in ("over", "under"):
                        pr = qC.get(side); pf = fC if side == "over" else 1 - fC
                        if pr is not None and -200 <= pr <= 200 and pf * dec(pr) - 1 >= .02: PH.append(mk(side, pr, ph=ph))
out = ["%s RV1/PH1 nights %d fwd from %s" % (SPORT, len(days), FWD)]
for tag, es in (("RV1a follow", RVF), ("RV1b fade", RVD)):
    es = one(es); out += [rep(tag + " disc", [e for e in es if e["day"] < FWD]), rep(tag + " fwd", [e for e in es if e["day"] >= FWD])]
ph = one(PH); hs = sorted(e["ph"] for e in ph); med = hs[len(hs) // 2] if hs else 0
out.append("PH1 median Pinnacle hold %.4f; baseline all gap bets" % med); out.append(rep("PH1 base all", ph))
out += [rep("PH1a Pin hold <= med", [e for e in ph if e["ph"] <= med]), rep("PH1b Pin hold > med", [e for e in ph if e["ph"] > med])]
out.append(rep("PH1a fwd", [e for e in ph if e["ph"] <= med and e["day"] >= FWD])); out.append(rep("PH1b fwd", [e for e in ph if e["ph"] > med and e["day"] >= FWD]))
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "rv_ph_results.txt"), "w").write(txt + "\n")
