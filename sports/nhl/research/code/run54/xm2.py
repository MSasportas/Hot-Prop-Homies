"""XM2a/b NHL. Registered in HYPOTHESES.md Run 54. Usage (from sports/nhl): python -I research/code/run54/xm2.py"""
import os, sys, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "xm2_results.txt" if "XM2_DELTA" not in os.environ else "xm2_sens_%s.txt" % os.environ["XM2_DELTA"]); FWD = "2026-12-21"; SRC = "points"; TGT = "shots"
DELTA = float(os.environ.get("XM2_DELTA", "0.04"))  # registered 0.04; other values are labelled sensitivity only


def main_line(d):
    """pid -> (line, fair over) for the two-sided line closest to 0.5."""
    b = {}
    for (pid, line), q in d.items():
        fo = t.fair(q)
        if fo is not None and (pid not in b or abs(fo - .5) < abs(b[pid][1] - .5)):
            b[pid] = (line, fo)
    return b


def ci(es, a):
    g = collections.defaultdict(list)
    for e in es:
        if e["res"] in ("W", "L"):
            g[(e["day"], e["gid"])].append(t.units(e))
    ks = list(g)
    if not ks:
        return None
    r = random.Random(7); v = []
    for _ in range(3000):
        s = [r.choice(ks) for _ in ks]; n = sum(len(g[k]) for k in s)
        if n:
            v.append(sum(sum(g[k]) for k in s) / n * 100)
    v.sort(); return v[int(a / 2 * len(v))], v[int((1 - a / 2) * len(v)) - 1]


def rep(tag, es, a):
    g = [e for e in es if e["res"] in ("W", "L")]
    w = sum(e["res"] == "W" for e in g); u = sum(t.units(e) for e in g)
    c = ci(es, .10); cc = ci(es, a)
    return "%-28s n %4d W-L %d-%d %+7.2fu ROI %s CI90 %s CIctrl %s" % (tag, len(g), w, len(g) - w, u,
        ("%+.1f%%" % (u / len(g) * 100)) if g else "-", ("[%+.1f,%+.1f]" % c) if c else "-",
        ("[%+.1f,%+.1f]" % cc) if cc else "-")


days = t.load_days()
FOLLOW, FADE = [], []
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        reads = {f["pull"]: f for f in fs if f.get("pull") in ("B", "C")}
        if "B" not in reads or "C" not in reads:
            continue
        B, C = reads["B"], reads["C"]
        if SRC not in (B.get("markets") or {}) or SRC not in (C.get("markets") or {}):
            continue
        if TGT not in (B.get("markets") or {}) or TGT not in (C.get("markets") or {}):
            continue
        pinB = t.pairs(((B.get("others") or {}).get("pinnacle") or {}).get(SRC))
        pinC = t.pairs(((C.get("others") or {}).get("pinnacle") or {}).get(SRC))
        mB, mC = main_line(pinB), main_line(pinC)
        hrB = t.pairs(B["markets"][TGT]); hrC = t.pairs(C["markets"][TGT])
        for pid, (lineC, foC) in mC.items():
            if pid not in mB or mB[pid][0] != lineC:
                continue
            delta = foC - mB[pid][1]
            if abs(delta) < DELTA:
                continue
            side = "over" if delta > 0 else "under"
            # target: Hard Rock points, main line at C, unchanged vs B on the bet side
            tmC = main_line(hrC)
            if pid not in tmC:
                continue
            tl = tmC[pid][0]
            qB, qC = hrB.get((pid, tl)), hrC.get((pid, tl))
            if not qB or not qC or qB.get("over") is None or qB.get("under") is None:
                continue
            if qB.get(side) != qC.get(side):
                continue  # Hard Rock already moved this side: not stale
            pr = qC.get(side)
            if pr is None or not (-200 <= pr <= 200):
                continue
            base = dict(day=day, gid=gid, pid=pid, line=tl, price=pr, res=t.grade(gid, pid, TGT, tl, side), delta=delta)
            FOLLOW.append(dict(base, side=side))
            FADE.append(dict(base, side="under" if side == "over" else "over",
                             price=(qC.get("under") if side == "over" else qC.get("over"))))
            if FADE[-1]["price"] is None or not (-200 <= FADE[-1]["price"] <= 200):
                FADE.pop()


def one(es):
    seen = set(); r = []
    for e in es:
        k = (e["day"], e["pid"])
        if k not in seen:
            seen.add(k); r.append(e)
    return r


out = ["NHL XM2 (points move, shots stale). delta %.2f. nights %d, fwd from %s" % (DELTA, len(days), FWD)]
for tag, es in (("XM2a follow", FOLLOW), ("XM2b fade", FADE)):
    es = one(es)
    out.append(rep(tag + " disc", [e for e in es if e["day"] < FWD], .10))
    out.append(rep(tag + " fwd", [e for e in es if e["day"] >= FWD], .10))
    out.append(rep(tag + " all", es, .10))
# Sanity: the raw trigger count before the staleness and price filters is not kept here.
txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
