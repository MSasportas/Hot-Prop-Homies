"""H38 NHL shots: B-read Pinnacle gap, persist vs flip at C. Registered in HYPOTHESES.md Run 38 before any run.
Usage (from sports/nhl): python -I research/code/run38/h38.py ."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "h38_results.txt")
MKT = "shots"

def pin(f, k):
    v = (f.get("others") or {}).get("pinnacle")
    return t.fair(t.pairs((v or {}).get(MKT)).get(k)) if v else None

def main():
    days = t.load_days(); PERS, FLIP = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C", "D")}
            if "B" not in P or "C" not in P: continue
            B, C = P["B"], P["C"]
            if MKT not in (B.get("markets") or {}) or MKT not in (C.get("markets") or {}): continue
            hb, hc = t.pairs(B["markets"][MKT]), t.pairs(C["markets"][MKT]); seen = set()
            for k in sorted(hb):
                pid, line = k
                if pid in seen: continue
                pb = pin(B, k)
                if pb is None: continue
                best = None
                for s in ("over", "under"):
                    p = hb[k].get(s)
                    if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): continue
                    ev = t.side_p(pb, s) * t.dec(p) - 1
                    if ev >= 0.03 and (best is None or ev > best[0]): best = (ev, s)
                if not best: continue
                s = best[1]; seen.add(pid)
                pc = pin(C, k)
                if pc is None: continue
                ev_c = t.side_p(pc, s) - 0  # C-read Pinnacle fair of the side (proxy close)
                res = t.grade(gid, pid, MKT, line, s)
                rec = dict(day=day, gid=gid, pid=pid, m=MKT, line=line, side=s, price=hb[k][s], res=res, close_pin=ev_c)
                evc_vs_price = t.side_p(pc, s) * t.dec(hb[k][s]) - 1
                (PERS if evc_vs_price >= 0 else FLIP).append(rec)
    out = ["NHL H38 shots, B-read Pinnacle gap, persist vs flip at C. Nights %d (%s..%s). Forward from 2026-11-30." % (len(days), min(days), max(days))]
    for tag, es in (("H38a PERSIST (EV at C >= 0) at B price", PERS), ("H38b FLIP (EV at C < 0) at B price", FLIP)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-30"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
