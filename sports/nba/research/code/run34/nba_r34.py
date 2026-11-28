"""H34n-a/b (HR moves alone) and P34n-a/b (early-read timing), NBA. Registered in HYPOTHESES.md Run 34 before any run.
Usage (from sports/nba): python -I research/code/run34/nba_r34.py"""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
from odds import decimal as dec  # noqa
OUT = os.path.join(HERE, "nba_r34_results.txt")
OPP = {"over": "under", "under": "over"}

def cons(f, m, k):
    qs = [x for x in (ah._fo(ah._bk(f, b, m).get(k)) for b in (f.get("others") or {})) if x is not None]
    return statistics.median(qs) if len(qs) >= 3 else None

def close_of(fs, C, m, k, s):
    later = [x for x in fs if x["at"] > C["at"]]
    if not later: return None
    return ah._side_p(cons(later[-1], m, k), s)

def build(days, box):
    HA, HB, PA, PB = [], [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs if f["read"] in ("A", "B", "C", "D")}
            if "A" not in R or "C" not in R: continue
            A, C = R["A"], R["C"]
            seenH, seenP = set(), set()
            for m in C["markets"]:
                if m not in A["markets"]: continue
                ha, hc = ah._hr(A, m), ah._hr(C, m)
                for k, h in sorted(ha.items()):
                    pid, line = k
                    fa, ca = ah._fo(h), cons(A, m, k)
                    if fa is not None and ca is not None and (pid, m) not in seenP:
                        best = None
                        for s in ("over", "under"):
                            p = h.get(s)
                            if p is None or not (-200 <= p <= 200): continue
                            ev = ah._side_p(ca, s) * dec(p) - 1
                            if ev >= 0.03 and (best is None or ev > best[0]): best = (ev, s)
                        if best:
                            s = best[1]; seenP.add((pid, m))
                            PA.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=h[s],
                                           res=ah._grade(box, gid, pid, m, line, s), close_pin=close_of(fs, C, m, k, s)))
                            pc = hc.get(k)
                            if pc and pc.get(s) is not None and -200 <= pc[s] <= 200:
                                PB.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=pc[s],
                                               res=ah._grade(box, gid, pid, m, line, s), close_pin=close_of(fs, C, m, k, s)))
                    if k not in hc or (pid, m) in seenH: continue
                    fc, cc = ah._fo(hc[k]), cons(C, m, k)
                    if None in (fa, fc, ca, cc): continue
                    dh, dc = fc - fa, cc - ca
                    if dh >= 0.02 and dc < 0.005: s = "over"
                    elif dh <= -0.02 and dc > -0.005: s = "under"
                    else: continue
                    seenH.add((pid, m))
                    for lst, side in ((HA, s), (HB, OPP[s])):
                        p = hc[k].get(side)
                        if p is None or not (-200 <= p <= 200): continue
                        lst.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=side, price=p,
                                        res=ah._grade(box, gid, pid, m, line, side), close_pin=close_of(fs, C, m, k, side)))
    return HA, HB, PA, PB

def main():
    box = ah._load_box(); days = t.load_days(); HA, HB, PA, PB = build(days, box)
    out = ["NBA R34. Nights %d (%s..%s). Forward from 2026-11-28." % (len(days), min(days), max(days))]
    for tag, es in (("H34n-a follow", HA), ("H34n-b fade", HB), ("P34n-a bet at A", PA), ("P34n-b same rows at C", PB)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        for m in sorted({e["m"] for e in es}): out.append(t.line(tag + " " + m, [e for e in es if e["m"] == m]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-28"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
