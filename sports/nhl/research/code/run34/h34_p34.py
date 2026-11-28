"""H34a/H34b (HR moves alone) and P34a/P34b (early-read timing), NHL shots. Registered in HYPOTHESES.md Run 34 before any run.
Usage (from sports/nhl): python -I research/code/run34/h34_p34.py ."""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "h34_p34_results.txt")
MKT = "shots"
OPP = {"over": "under", "under": "over"}

def cons(f, k):
    qs = []
    for b, v in (f.get("others") or {}).items():
        x = t.fair(t.pairs((v or {}).get(MKT)).get(k))
        if x is not None: qs.append(x)
    return statistics.median(qs) if len(qs) >= 3 else None

def close_of(fs, C, k, side):
    later = [x for x in fs if x["at"] > C["at"]]
    if not later: return None
    c = cons(later[-1], k)
    return None if c is None else t.side_p(c, side)

def build(days):
    HA, HB, PA, PB = [], [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C", "D")}
            if "A" not in P or "C" not in P: continue
            A, C = P["A"], P["C"]
            if MKT not in (A.get("markets") or {}) or MKT not in (C.get("markets") or {}): continue
            ha, hc = t.pairs(A["markets"][MKT]), t.pairs(C["markets"][MKT])
            seenH, seenP = set(), set()
            for k in sorted(ha):
                pid, line = k
                fa = t.fair(ha[k]); ca = cons(A, k)
                # P34: early read EV
                if fa is not None and ca is not None and pid not in seenP:
                    h = ha[k]
                    best = None
                    for s in ("over", "under"):
                        p = h.get(s)
                        if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): continue
                        ev = t.side_p(ca, s) * t.dec(p) - 1
                        if ev >= 0.03 and (best is None or ev > best[0]): best = (ev, s)
                    if best:
                        s = best[1]; seenP.add(pid)
                        PA.append(dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=s, price=ha[k][s],
                                       res=t.grade(gid, pid, MKT, line, s), close_pin=close_of(fs, C, k, s)))
                        pc = hc.get(k)
                        if pc and pc.get(s) is not None and t.PRICE_MIN <= pc[s] <= t.PRICE_MAX:
                            PB.append(dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=s, price=pc[s],
                                           res=t.grade(gid, pid, MKT, line, s), close_pin=close_of(fs, C, k, s)))
                # H34: HR solo move
                if k not in hc or pid in seenH: continue
                fc = t.fair(hc[k]); cc = cons(C, k)
                if None in (fa, fc, ca, cc): continue
                dh, dc = fc - fa, cc - ca
                if dh >= 0.02 and dc < 0.005: s = "over"
                elif dh <= -0.02 and dc > -0.005: s = "under"
                else: continue
                seenH.add(pid)
                for lst, side in ((HA, s), (HB, OPP[s])):
                    p = hc[k].get(side)
                    if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): continue
                    lst.append(dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=side, price=p,
                                    res=t.grade(gid, pid, MKT, line, side), close_pin=close_of(fs, C, k, side)))
    return HA, HB, PA, PB

def main():
    days = t.load_days(); HA, HB, PA, PB = build(days)
    out = ["NHL R34 shots. Nights %d (%s..%s). Forward from 2026-11-28." % (len(days), min(days), max(days))]
    for tag, es in (("H34a follow", HA), ("H34b fade", HB), ("P34a bet at A", PA), ("P34b same rows at C", PB)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-28"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
