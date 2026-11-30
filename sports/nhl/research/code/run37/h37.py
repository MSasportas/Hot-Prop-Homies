"""H37a/H37b NHL shots: read A judged on Pinnacle alone. Registered in HYPOTHESES.md Run 37 before any run.
Usage (from sports/nhl): python -I research/code/run37/h37.py ."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "h37_results.txt")
MKT = "shots"

def pin(f, k):
    v = (f.get("others") or {}).get("pinnacle")
    return t.fair(t.pairs((v or {}).get(MKT)).get(k)) if v else None

def main():
    days = t.load_days(); A_, C_ = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C", "D")}
            if "A" not in P or "C" not in P: continue
            A, C = P["A"], P["C"]
            if MKT not in (A.get("markets") or {}) or MKT not in (C.get("markets") or {}): continue
            ha, hc = t.pairs(A["markets"][MKT]), t.pairs(C["markets"][MKT]); seen = set()
            later = [x for x in fs if x["at"] > C["at"]]
            for k in sorted(ha):
                pid, line = k
                if pid in seen: continue
                pa = pin(A, k)
                if pa is None or t.fair(ha[k]) is None: continue
                best = None
                for s in ("over", "under"):
                    p = ha[k].get(s)
                    if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): continue
                    ev = t.side_p(pa, s) * t.dec(p) - 1
                    if ev >= 0.03 and (best is None or ev > best[0]): best = (ev, s)
                if not best: continue
                s = best[1]; seen.add(pid)
                cl = None
                if later:
                    q = pin(later[-1], k); cl = t.side_p(q, s) if q is not None else None
                res = t.grade(gid, pid, MKT, line, s)
                A_.append(dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=s, price=ha[k][s], res=res, close_pin=cl))
                pc = (hc.get(k) or {}).get(s)
                if pc is not None and t.PRICE_MIN <= pc <= t.PRICE_MAX:
                    C_.append(dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=s, price=pc, res=res, close_pin=cl))
    out = ["NHL H37 shots, Pinnacle-judged early read. Nights %d (%s..%s). Forward from 2026-11-30." % (len(days), min(days), max(days))]
    for tag, es in (("H37a bet at A", A_), ("H37b same rows at C", C_)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-30"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
