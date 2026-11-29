"""E35a/E35b NHL shots: P34a rows split by persistence at read C. Registered in HYPOTHESES.md Run 35.
Usage (from sports/nhl): python -I research/code/run35/e35.py ."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run34")); sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
import importlib.util
src = open(os.path.join(HERE, "..", "run34", "h34_p34.py")).read().replace("\nmain()", "\n")
ns = {"__file__": os.path.join(HERE, "..", "run34", "h34_p34.py")}
exec(compile(src, "h34", "exec"), ns)
cons, MKT = ns["cons"], ns["MKT"]
OUT = os.path.join(HERE, "e35_results.txt")
def main():
    days = t.load_days(); EA, EB = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C", "D")}
            if "A" not in P or "C" not in P: continue
            A, C = P["A"], P["C"]
            if MKT not in (A.get("markets") or {}) or MKT not in (C.get("markets") or {}): continue
            ha, hc = t.pairs(A["markets"][MKT]), t.pairs(C["markets"][MKT]); seen = set()
            for k in sorted(ha):
                pid, line = k
                fa, ca = t.fair(ha[k]), cons(A, k)
                if fa is None or ca is None or pid in seen: continue
                best = None
                for s in ("over", "under"):
                    p = ha[k].get(s)
                    if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): continue
                    ev = t.side_p(ca, s) * t.dec(p) - 1
                    if ev >= 0.03 and (best is None or ev > best[0]): best = (ev, s)
                if not best: continue
                seen.add(pid); s = best[1]
                if k not in hc: continue
                cc = cons(C, k); pc = hc[k].get(s)
                if cc is None or pc is None: continue
                evc = t.side_p(cc, s) * t.dec(pc) - 1
                row = dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=s, price=ha[k][s],
                           res=t.grade(gid, pid, MKT, line, s), close_pin=ns["close_of"](fs, C, k, s))
                if evc >= 0.03: EA.append(row)
                elif evc < 0: EB.append(row)
    out = ["NHL E35 shots. Nights %d (%s..%s). Forward from 2026-11-29." % (len(days), min(days), max(days))]
    for tag, es in (("E35a persist (bet at A)", EA), ("E35b corrected (bet at A)", EB)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-29"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
