"""Y41a/b/c NHL: book coverage drop / thin coverage. Registered in HYPOTHESES.md Run 41 before any run.
Usage (from sports/nhl): python -I research/code/run41/y41.py ."""
import os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "y41_results.txt")
DISC_END, FWD = "2026-11-30", "2026-12-02"

def listed(f, m):
    """book -> set of pids that book lists in market m (others only)."""
    out = {}
    for b, v in (f.get("others") or {}).items():
        outs = ((v or {}).get(m) or {}).get("outcomes") or []
        out[b] = {str(o["pid"]) for o in outs if o.get("pid") is not None}
    return out

def mainline(hc, pid):
    best = None
    for (p, line), q in hc.items():
        if p != pid: continue
        fo = t.fair(q)
        if fo is None: continue
        if best is None or abs(fo - 0.5) < best[0]: best = (abs(fo - 0.5), line)
    return None if best is None else best[1]

def main():
    days = t.load_days(); A_, B_, C_, BASE = [], [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C")}
            if "C" not in P: continue
            C = P["C"]
            for m, r0 in (("shots", "A"), ("points", "B")):
                if m not in (C.get("markets") or {}): continue
                hc = t.pairs(C["markets"][m]); pids = sorted({k[0] for k in hc})
                lc = listed(C, m); le = listed(P[r0], m) if r0 in P else None
                counts = [sum(1 for b in lc if p in lc[b]) for p in pids]
                med = statistics.median(counts) if counts else 0
                for pid in pids:
                    line = mainline(hc, pid)
                    if line is None: continue
                    q = hc[(pid, line)]
                    def add(lst, side):
                        p = q.get(side)
                        if p is None or not (t.PRICE_MIN <= p <= t.PRICE_MAX): return
                        lst.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=side, price=p,
                                        res=t.grade(gid, pid, m, line, side), close_pin=None))
                    add(BASE, "under")
                    if le is not None:
                        drops = sum(1 for b in le if pid in le[b] and b in lc and pid not in lc[b] and len(lc[b]) > 0)
                        if drops >= 2: add(A_, "under"); add(B_, "over")
                    n = sum(1 for b in lc if pid in lc[b])
                    if n <= 1 and med >= 3: add(C_, "under")
    out = ["NHL Y41 book coverage. Nights %d (%s..%s). Discovery <= %s; forward from %s." % (len(days), min(days), max(days), DISC_END, FWD)]
    for tag, es in (("BASE all unders", BASE), ("Y41a DROP-UNDER", A_), ("Y41b DROP-OVER", B_), ("Y41c THIN-UNDER", C_)):
        d = [e for e in es if e["day"] <= DISC_END]
        out.append(""); out.append(t.line(tag + " disc", d))
        for m in ("shots", "points"): out.append(t.line(tag + " " + m, [e for e in d if e["m"] == m]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
