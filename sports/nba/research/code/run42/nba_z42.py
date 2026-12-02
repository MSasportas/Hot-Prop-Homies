"""Z42na/Z42nb NBA. Registered in HYPOTHESES.md Run 42 before any run.
Usage (from sports/nba): python -I research/code/run42/nba_z42.py"""
import os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z42_results.txt")
DISC_END, FWD = "2026-12-01", "2026-12-02"

def mainline(hc, pid):
    best = None
    for (p, line), q in hc.items():
        if p != pid: continue
        fo = ah._fo(q)
        if fo is None: continue
        if best is None or abs(fo - 0.5) < best[0]: best = (abs(fo - 0.5), line)
    return None if best is None else best[1]

def main():
    box = ah._load_box(); days = t.load_days()
    A1, A2, B1, B2, BU = [], [], [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs if f.get("read") in ("A", "C")}
            if "C" not in R: continue
            C = R["C"]; later = [x for x in fs if x["at"] > C["at"]]
            for m in C.get("markets") or {}:
                hc = ah._hr(C, m); pids = sorted({k[0] for k in hc})
                oth = {b: ah._bk(C, b, m) for b in (C.get("others") or {})}
                def ent(lst, pid, line, side, price):
                    if price is None or not (-200 <= price <= 200): return
                    cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, line))), side) if later else None
                    lst.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=side, price=price,
                                    res=ah._grade(box, gid, pid, m, line, side), close_pin=cl))
                rows = []
                for pid in pids:
                    line = mainline(hc, pid)
                    if line is None: continue
                    q = hc[(pid, line)]; fo = ah._fo(q)
                    g = [ah._fo(pp.get((pid, line))) for pp in oth.values()]
                    g = [x for x in g if x is not None]
                    if len(g) >= 3: rows.append((pid, line, q, fo - statistics.median(g)))
                for pid, line, q, g in rows: ent(BU, pid, line, "under", q.get("under"))
                if len(rows) >= 5:
                    sh = statistics.mean(r[3] for r in rows)
                    if abs(sh) >= 0.02:
                        s = "under" if sh > 0 else "over"; s2 = "over" if sh > 0 else "under"
                        for pid, line, q, g in rows:
                            ent(A1, pid, line, s, q.get(s)); ent(A2, pid, line, s2, q.get(s2))
                if "A" in R:
                    hA = ah._hr(R["A"], m); pA = ah._bk(R["A"], "pinnacle", m); pC = oth.get("pinnacle") or {}
                    mv = []
                    for pid, line, q, g in rows:
                        k = (pid, line)
                        fa, fc = ah._fo(pA.get(k)), ah._fo(pC.get(k)); ha, hcc = ah._fo(hA.get(k)), ah._fo(q)
                        if None in (fa, fc, ha, hcc): continue
                        mv.append((pid, line, q, fc - fa, hcc - ha))
                    if len(mv) >= 5:
                        D = statistics.mean(x[3] for x in mv)
                        if abs(D) >= 0.015:
                            sgn = 1 if D > 0 else -1; s = "over" if D > 0 else "under"; s2 = "under" if D > 0 else "over"
                            for pid, line, q, pm, hm in mv:
                                if pm * sgn < 0.005 and hm * sgn < 0.005:
                                    ent(B1, pid, line, s, q.get(s)); ent(B2, pid, line, s2, q.get(s2))
    def first(es):
        seen, out = set(), []
        for e in es:
            k = (e["day"], e["pid"], e["m"])
            if k not in seen: seen.add(k); out.append(e)
        return out
    out = ["NBA Z42n. Nights %d (%s..%s). Discovery <= %s; forward from %s." % (len(days), min(days), max(days), DISC_END, FWD)]
    for tag, es in (("BASE under", BU), ("Z42na SHADE-FOLLOW", A1), ("Z42na mirror", A2), ("Z42nb LAGGARD-FOLLOW", B1), ("Z42nb mirror", B2)):
        es = first(es); d = [e for e in es if e["day"] <= DISC_END]
        out.append(""); out.append(t.line(tag + " disc", d))
        for m in sorted({e["m"] for e in d}): out.append(t.line(tag + " " + m, [e for e in d if e["m"] == m]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
