"""X40a/b NHL: exchange-led move, HR stays. Registered in HYPOTHESES.md Run 40 before any run.
Usage (from sports/nhl): python -I research/code/run40/x40.py ."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "x40_results.txt")
EX = ("novig", "prophetx")

def exfair(f, m, k):
    qs = []
    for b in EX:
        v = (f.get("others") or {}).get(b)
        x = t.fair(t.pairs((v or {}).get(m))).get(k) if False else t.fair(t.pairs((v or {}).get(m)).get(k)) if v else None
        if x is not None: qs.append(x)
    return sum(qs) / len(qs) if qs else None

def main():
    days = t.load_days(); F, D = [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C")}
            for m, r0 in (("shots", "A"), ("points", "B")):
                if r0 not in P or "C" not in P: continue
                X, C = P[r0], P["C"]
                if m not in (X.get("markets") or {}) or m not in (C.get("markets") or {}): continue
                hx, hc = t.pairs(X["markets"][m]), t.pairs(C["markets"][m]); seen = set()
                for k in sorted(hc):
                    pid, line = k
                    if pid in seen or k not in hx: continue
                    fx, fc = t.fair(hx[k]), t.fair(hc[k])
                    ex, ec = exfair(X, m, k), exfair(C, m, k)
                    if None in (fx, fc, ex, ec): continue
                    de, dh = ec - ex, fc - fx
                    if de >= 0.02 and dh < 0.005: s = "over"
                    elif de <= -0.02 and dh > -0.005: s = "under"
                    else: continue
                    seen.add(pid)
                    for lst, side in ((F, s), (D, t.OPP[s])):
                        p = hc[k][side]
                        if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): continue
                        lst.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=side, price=p,
                                        res=t.grade(gid, pid, m, line, side), close_pin=None))
    out = ["NHL X40 exchange-led move. Nights %d (%s..%s). Forward from 2026-12-01." % (len(days), min(days), max(days))]
    for tag, es in (("X40a FOLLOW", F), ("X40b FADE", D)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        for m in ("shots", "points"): out.append(t.line(tag + " " + m, [e for e in es if e["m"] == m]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-12-01"]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
