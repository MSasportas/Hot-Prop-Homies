"""Z42a/Z42b NHL. Registered in HYPOTHESES.md Run 42 before any run.
Usage (from sports/nhl): python -I research/code/run42/z42.py ."""
import os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z42_results.txt")
DISC_END, FWD = "2026-12-01", "2026-12-02"
M = "shots"

def hold(q):
    if not q or q.get("over") is None or q.get("under") is None: return None
    return t.be(q["over"]) + t.be(q["under"]) - 1

def mainline(hc, pid):
    best = None
    for (p, line), q in hc.items():
        if p != pid: continue
        fo = t.fair(q)
        if fo is None: continue
        if best is None or abs(fo - 0.5) < best[0]: best = (abs(fo - 0.5), line)
    return None if best is None else best[1]

def ent(day, gid, pid, line, side, price):
    if price is None or not (t.PRICE_MIN <= price <= t.PRICE_MAX): return None
    return dict(day=day, gid=gid, pid=pid, m=M, line=line, side=side, price=price,
                res=t.grade(gid, pid, M, line, side), close_pin=None)

def main():
    days = t.load_days(); A1, A2, B1, B2, BU = [], [], [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C")}
            if "C" not in P or M not in (P["C"].get("markets") or {}): continue
            C = P["C"]; hc = t.pairs(C["markets"][M]); pids = sorted({k[0] for k in hc})
            oth = {b: t.pairs(((v or {}).get(M))) for b, v in (C.get("others") or {}).items()}
            rows = []
            for pid in pids:
                line = mainline(hc, pid)
                if line is None: continue
                q = hc[(pid, line)]; fo = t.fair(q)
                gaps = [t.fair(pp.get((pid, line))) for pp in oth.values()]
                gaps = [g for g in gaps if g is not None]
                if len(gaps) >= 3: rows.append((pid, line, q, fo - statistics.median(gaps)))
            if len(rows) >= 5:
                sh = statistics.mean(r[3] for r in rows)
                if abs(sh) >= 0.02:
                    for pid, line, q, g in rows:
                        s = "under" if sh > 0 else "over"; s2 = "over" if sh > 0 else "under"
                        e = ent(day, gid, pid, line, s, q.get(s))
                        if e: A1.append(e)
                        e = ent(day, gid, pid, line, s2, q.get(s2))
                        if e: A2.append(e)
            if "A" in P and M in (P["A"].get("markets") or {}):
                pa = t.pairs(((P["A"].get("others") or {}).get("pinnacle") or {}).get(M))
                pc = oth.get("pinnacle") or {}
                for pid, line, q, g in rows:
                    ha, hcx = hold(pa.get((pid, line))), hold(pc.get((pid, line)))
                    if ha is None or hcx is None: continue
                    if hcx - ha >= 0.03:
                        e = ent(day, gid, pid, line, "under", q.get("under"))
                        if e: B1.append(e)
                        e = ent(day, gid, pid, line, "over", q.get("over"))
                        if e: B2.append(e)
            for pid, line, q, g in rows:
                e = ent(day, gid, pid, line, "under", q.get("under"))
                if e: BU.append(e)
    out = ["NHL Z42. Nights %d (%s..%s). Discovery <= %s; forward from %s." % (len(days), min(days), max(days), DISC_END, FWD)]
    for tag, es in (("BASE under (>=3 others)", BU), ("Z42a SHADE-FOLLOW", A1), ("Z42a mirror", A2),
                    ("Z42b HOLD-WIDEN UNDER", B1), ("Z42b mirror OVER", B2)):
        d = [e for e in es if e["day"] <= DISC_END]
        out.append(""); out.append(t.line(tag + " disc", d))
        out.append(t.line(tag + " fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
