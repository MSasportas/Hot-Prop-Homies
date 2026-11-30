"""N38 NBA: B-read consensus gap, persist vs flip at C. Registered in HYPOTHESES.md Run 38 before any run.
Usage (from sports/nba): python -I research/code/run38/n38.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
from odds import decimal as dec  # noqa
import statistics
OUT = os.path.join(HERE, "n38_results.txt")

def cons(f, m, k):
    qs = [x for x in (ah._fo(ah._bk(f, b, m).get(k)) for b in (f.get("others") or {})) if x is not None]
    return statistics.median(qs) if len(qs) >= 3 else None

def close_pin(fs, f, m, k, s):
    later = [x for x in fs if x["at"] > f["at"]]
    if not later: return None
    pin = ah._fo(ah._bk(later[-1], "pinnacle", m).get(k))
    return ah._side_p(pin, s)

def main():
    box = ah._load_box(); days = t.load_days(); PERS, FLIP = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs}
            if "B" not in R or "C" not in R: continue
            B, C = R["B"], R["C"]; seen = set()
            for m in B["markets"]:
                hb, hc = ah._hr(B, m), ah._hr(C, m)
                for k, h in sorted(hb.items()):
                    pid, line = k
                    if (pid, m) in seen or not (h.get("over") and h.get("under")): continue
                    c = cons(B, m, k)
                    if c is None: continue
                    best = None
                    for s in ("over", "under"):
                        p = h[s]
                        if not (-200 <= p <= 200): continue
                        ev = ah._side_p(c, s) * dec(p) - 1
                        if ev >= 0.02 and (best is None or ev > best[0]): best = (ev, s)
                    if not best: continue
                    s = best[1]; seen.add((pid, m))
                    res = ah._grade(box, gid, pid, m, line, s)
                    cc = cons(C, m, k)
                    if cc is None: continue
                    rec = dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=h[s], res=res,
                               close_pin=close_pin(fs, B, m, k, s))
                    ev_c = ah._side_p(cc, s) * dec(h[s]) - 1
                    (PERS if ev_c >= 0 else FLIP).append(rec)
    out = ["NBA N38 B-read consensus gap, persist vs flip at C. Nights %d (%s..%s). Forward from 2026-11-30." % (len(days), min(days), max(days))]
    for tag, es in (("N38a PERSIST (EV at C >= 0) at B price", PERS), ("N38b FLIP (EV at C < 0) at B price", FLIP)):
        out.append(""); out.append(t.line(tag + " all", es))
        for mk in ("points", "rebounds", "assists", "threes"):
            out.append(t.line(tag + " " + mk, [e for e in es if e["m"] == mk]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-30"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
