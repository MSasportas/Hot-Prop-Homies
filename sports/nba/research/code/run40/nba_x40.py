"""X40n-a/b NBA: exchange-led move, HR stays. Registered in HYPOTHESES.md Run 40 before any run.
Usage (from sports/nba): python -I research/code/run40/nba_x40.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
from odds import decimal as dec  # noqa
OUT = os.path.join(HERE, "nba_x40_results.txt")
OPP = {"over": "under", "under": "over"}
EX = ("novig", "prophetx")

def exfair(f, m, k):
    qs = [x for x in (ah._fo(ah._bk(f, b, m).get(k)) for b in EX) if x is not None]
    return sum(qs) / len(qs) if qs else None

def pin(f, m, k): return ah._fo(ah._bk(f, "pinnacle", m).get(k))

def main():
    box = ah._load_box(); days = t.load_days(); F, D = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs if f["read"] in ("A", "B", "C", "D")}
            if "A" not in R or "C" not in R: continue
            A, C = R["A"], R["C"]; later = [x for x in fs if x["at"] > C["at"]]; seen = set()
            for m in C["markets"]:
                if m not in A["markets"]: continue
                ha, hc = ah._hr(A, m), ah._hr(C, m)
                for k in sorted(hc):
                    pid, line = k
                    if (pid, m) in seen or k not in ha: continue
                    fa, fc, ea, ec = ah._fo(ha[k]), ah._fo(hc[k]), exfair(A, m, k), exfair(C, m, k)
                    if None in (fa, fc, ea, ec): continue
                    de, dh = ec - ea, fc - fa
                    if de >= 0.02 and dh < 0.005: s = "over"
                    elif de <= -0.02 and dh > -0.005: s = "under"
                    else: continue
                    seen.add((pid, m))
                    for lst, side in ((F, s), (D, OPP[s])):
                        p = hc[k].get(side)
                        if p is None or not (-200 <= p <= 200): continue
                        cl = ah._side_p(pin(later[-1], m, k), side) if later else None
                        lst.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=side, price=p,
                                        res=ah._grade(box, gid, pid, m, line, side), close_pin=cl))
    out = ["NBA X40n exchange-led move. Nights %d (%s..%s). Forward from 2026-12-01." % (len(days), min(days), max(days))]
    for tag, es in (("X40n-a FOLLOW", F), ("X40n-b FADE", D)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        for m in sorted({e["m"] for e in es}): out.append(t.line(tag + " " + m, [e for e in es if e["m"] == m]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-12-01"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
