"""X36a/X36b/X36c: exchange consensus as the fair value vs Hard Rock (NBA port of NHL LL5).
Registered in sports/nba/research/HYPOTHESES.md (Run 39; code folder run36) before any run.
Usage (from sports/nba): python -I research/code/run36/nba_x36.py"""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
from odds import decimal as dec  # noqa
OUT = os.path.join(HERE, "nba_x36_results.txt")
EXCH = ("novig", "prophetx")
FWD = "2026-11-30"

def exch_fair(f, m, k):
    qs = [ah._fo(ah._bk(f, b, m).get(k)) for b in EXCH]
    qs = [q for q in qs if q is not None]
    return statistics.mean(qs) if qs else None

def close_pin(fs, C, m, k, s):
    later = [x for x in fs if x["at"] > C["at"]]
    if not later: return None
    return ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get(k)), s)

def build(days, box):
    X = {"B": [], "C": [], "C_pinfilter": [], "B_pinfilter": []}
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {}
            for f in fs:
                if f["read"] in ("B", "C"): R[f["read"]] = f
            seen = set()
            for rd in ("B", "C"):
                if rd not in R: continue
                F = R[rd]
                for m in F["markets"]:
                    hr = ah._hr(F, m)
                    for k in sorted(hr):
                        pid, line = k
                        if (pid, m) in seen: continue
                        ref = exch_fair(F, m, k)
                        if ref is None: continue
                        best = None
                        for s in ("over", "under"):
                            p = hr[k].get(s)
                            if p is None or not (-200 <= p <= 200): continue
                            ev = ah._side_p(ref, s) * dec(p) - 1
                            if ev >= 0.02 and (best is None or ev > best[0]): best = (ev, s)
                        if not best: continue
                        ev, s = best; seen.add((pid, m))
                        price = hr[k][s]
                        row = dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=price,
                                   res=ah._grade(box, gid, pid, m, line, s), close_pin=close_pin(fs, F, m, k, s))
                        key = "B" if rd == "B" else "C"
                        X[key].append(row)
                        # Pinnacle filter: Pinnacle no-vig fair on the bet side >= HR implied prob at this price
                        pf = ah._side_p(ah._fo(ah._bk(F, "pinnacle", m).get(k)), s)
                        if pf is not None and pf >= 1 / dec(price):
                            X[key + "_pinfilter"].append(row)
    return X

def main():
    box = ah._load_box(); days = t.load_days(); X = build(days, box)
    out = ["NBA X36 (exchange fair). Nights %d (%s..%s). Forward from %s." % (len(days), min(days), max(days), FWD)]
    labels = (("X36a read B", X["B"]), ("X36b read C", X["C"]),
              ("X36c read B + Pinnacle filter", X["B_pinfilter"]), ("X36c read C + Pinnacle filter", X["C_pinfilter"]))
    for tag, es in labels:
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")

main()
