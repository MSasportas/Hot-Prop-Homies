"""Y41n-a/b/c NBA: book coverage drop / thin coverage. Registered in HYPOTHESES.md Run 41 before any run.
Usage (from sports/nba): python -I research/code/run41/nba_y41.py"""
import os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_y41_results.txt")
DISC_END, FWD = "2026-11-30", "2026-12-02"

def listed(f, m):
    out = {}
    for b, v in (f.get("others") or {}).items():
        outs = ((v or {}).get(m) or {}).get("outcomes") or []
        out[b] = {o["pid"] for o in outs if o.get("pid") is not None}
    return out

def mainline(hc, pid):
    best = None
    for (p, line), q in hc.items():
        if p != pid: continue
        fo = ah._fo(q)
        if fo is None: continue
        if best is None or abs(fo - 0.5) < best[0]: best = (abs(fo - 0.5), line)
    return None if best is None else best[1]

def main():
    box = ah._load_box(); days = t.load_days(); A_, B_, C_, BASE = [], [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs if f.get("read") in ("A", "C")}
            if "C" not in R: continue
            C = R["C"]; later = [x for x in fs if x["at"] > C["at"]]
            for m in C.get("markets") or {}:
                hc = ah._hr(C, m); pids = sorted({k[0] for k in hc})
                lc = listed(C, m); le = listed(R["A"], m) if "A" in R else None
                counts = [sum(1 for b in lc if p in lc[b]) for p in pids]
                med = statistics.median(counts) if counts else 0
                for pid in pids:
                    line = mainline(hc, pid)
                    if line is None: continue
                    q = hc[(pid, line)]; k = (pid, line)
                    def add(lst, side):
                        p = q.get(side)
                        if p is None or not (-200 <= p <= 200): return
                        cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get(k)), side) if later else None
                        lst.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=side, price=p,
                                        res=ah._grade(box, gid, pid, m, line, side), close_pin=cl))
                    add(BASE, "under")
                    if le is not None:
                        drops = sum(1 for b in le if pid in le[b] and b in lc and pid not in lc[b] and len(lc[b]) > 0)
                        if drops >= 2: add(A_, "under"); add(B_, "over")
                    n = sum(1 for b in lc if pid in lc[b])
                    if n <= 1 and med >= 3: add(C_, "under")
    out = ["NBA Y41n book coverage. Nights %d (%s..%s). Discovery <= %s; forward from %s." % (len(days), min(days), max(days), DISC_END, FWD)]
    for tag, es in (("BASE all unders", BASE), ("Y41n-a DROP-UNDER", A_), ("Y41n-b DROP-OVER", B_), ("Y41n-c THIN-UNDER", C_)):
        d = [e for e in es if e["day"] <= DISC_END]
        out.append(""); out.append(t.line(tag + " disc", d))
        for m in sorted({e["m"] for e in d}): out.append(t.line(tag + " " + m, [e for e in d if e["m"] == m]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
