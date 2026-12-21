"""XM2na/nb NBA. Registered in HYPOTHESES.md Run 54. Usage (from sports/nba): python -I research/code/run54/nba_xm2.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_xm2_results.txt"); FWD = "2026-12-21"; SRC = "points"; TGT = "rebounds"
DELTA = float(os.environ.get("XM2_DELTA", "0.04"))  # registered 0.04; other values are labelled sensitivity only


def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)
def un(e): return (dec(e["price"]) - 1) if e["res"] == "W" else (-1.0 if e["res"] == "L" else 0.0)


def ci(es, a):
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


def rep(tag, es, a):
    g = [e for e in es if e["res"] in ("W", "L")]; w = sum(e["res"] == "W" for e in g); u = sum(un(e) for e in g)
    c = ci(es, .10); cc = ci(es, a)
    cl = [e["close_pin"] * dec(e["price"]) - 1 for e in es if e.get("close_pin") is not None]
    return "%-28s n %4d W-L %d-%d %+7.2fu ROI %s CI90 %s CIctrl %s CLV_pin %s" % (tag, len(g), w, len(g) - w, u,
        ("%+.1f%%" % (u / len(g) * 100)) if g else "-", ("[%+.1f,%+.1f]" % c) if c else "-",
        ("[%+.1f,%+.1f]" % cc) if cc else "-", ("%+.1f%%" % (sum(cl) / len(cl) * 100)) if cl else "-")


def main_line(d):
    b = {}
    for (pid, line), q in d.items():
        fo = ah._fo(q)
        if fo is not None and (pid not in b or abs(fo - .5) < abs(b[pid][1] - .5)): b[pid] = (line, fo)
    return b


box = ah._load_box(); days = t.load_days()
FOLLOW, FADE = [], []
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        reads = {f["read"]: f for f in fs if f.get("read") in ("B", "C")}
        if "B" not in reads or "C" not in reads: continue
        B, C = reads["B"], reads["C"]
        if SRC not in (B.get("markets") or {}) or TGT not in (C.get("markets") or {}) or TGT not in (B.get("markets") or {}): continue
        later = [x for x in fs if x["at"] > C["at"]]
        mB = main_line(ah._bk(B, "pinnacle", SRC)); mC = main_line(ah._bk(C, "pinnacle", SRC))
        hB = ah._hr(B, TGT); hC = ah._hr(C, TGT); tC = main_line(hC)
        for pid, (lineC, foC) in mC.items():
            if pid not in mB or mB[pid][0] != lineC: continue
            delta = foC - mB[pid][1]
            if abs(delta) < DELTA or pid not in tC: continue
            side = "over" if delta > 0 else "under"
            tl = tC[pid][0]
            qB, qC = hB.get((pid, tl)), hC.get((pid, tl))
            if not qB or not qC or qB.get("over") is None or qB.get("under") is None: continue
            if qB.get(side) != qC.get(side): continue  # Hard Rock already moved this side
            pr = qC.get(side)
            if pr is None or not (-200 <= pr <= 200): continue
            cl = None
            if later:
                cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", TGT).get((pid, tl))), side)
            res = ah._grade(box, gid, pid, TGT, tl, side)
            base = dict(day=day, gid=gid, pid=pid, m=TGT, line=tl, price=pr, res=res, delta=delta, close_pin=cl)
            FOLLOW.append(dict(base, side=side))
            opp = "under" if side == "over" else "over"
            opp_pr = qC.get(opp)
            if opp_pr is not None and -200 <= opp_pr <= 200:
                FADE.append(dict(base, side=opp, price=opp_pr, close_pin=(ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", TGT).get((pid, tl))), opp) if later else None)))


def one(es):
    seen = set(); r = []
    for e in es:
        k = (e["day"], e["pid"])
        if k not in seen: seen.add(k); r.append(e)
    return r


out = ["NBA XM2 (points move, rebounds stale). delta %.2f. nights %d, fwd from %s" % (DELTA, len(days), FWD)]
for tag, es in (("XM2na follow", FOLLOW), ("XM2nb fade", FADE)):
    es = one(es)
    out.append(rep(tag + " disc", [e for e in es if e["day"] < FWD], .10))
    out.append(rep(tag + " fwd", [e for e in es if e["day"] >= FWD], .10))
    out.append(rep(tag + " all", es, .10))
txt = "\n".join(out); print(txt)
open(OUT if "XM2_DELTA" not in os.environ else OUT.replace("_results", "_sens_" + os.environ["XM2_DELTA"]), "w").write(txt + "\n")
