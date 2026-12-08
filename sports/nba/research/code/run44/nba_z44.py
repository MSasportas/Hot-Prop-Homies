"""Z44na/Z44nb NBA. Registered in HYPOTHESES.md Run 44 before any run.
Usage (from sports/nba): python -I research/code/run44/nba_z44.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import statistics
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z44_results.txt")
DISC_END, FWD = "2026-12-07", "2026-12-08"

def be(a): return (-a) / (-a + 100.0) if a < 0 else 100.0 / (a + 100.0)
def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)

def main():
    box = ah._load_box(); days = t.load_days(); CH, DG, BA = [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs if f.get("read") in ("A", "C")}
            if "C" not in R: continue
            C = R["C"]; later = [x for x in fs if x["at"] > C["at"]]
            for m in C.get("markets") or {}:
                hc = ah._hr(C, m); pin = ah._bk(C, "pinnacle", m); best = {}
                for (pid, line), q in hc.items():
                    fo = ah._fo(q)
                    if fo is None: continue
                    if pid not in best or abs(fo - 0.5) < best[pid][0]: best[pid] = (abs(fo - 0.5), line)
                for pid, (_, line) in best.items():
                    q = hc[(pid, line)]; fp = ah._fo(pin.get((pid, line)))
                    if fp is None: continue
                    pq = pin.get((pid, line))
                    if fp is None or pq is None or pq.get("over") is None or pq.get("under") is None: continue
                    hold = be(pq["over"]) + be(pq["under"]) - 1
                    cands = []
                    for s in ("over", "under"):
                        pr = q.get(s)
                        if pr is None or not (-200 <= pr <= 200): continue
                        ev = (fp if s == "over" else 1 - fp) * dec(pr) - 1
                        if ev >= .02: cands.append((ev, s, pr))
                    if not cands: continue
                    ev, s, pr = max(cands)
                    cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, line))), s) if later else None
                    BA.append((hold, dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=pr,
                             res=ah._grade(box, gid, pid, m, line, s), close_pin=cl)))
    med = statistics.median(h for h, _ in BA) if BA else 0
    out = ["NBA Z44n. Nights %d. rows %d median hold %.4f. Disc <= %s fwd from %s" % (len(days), len(BA), med, DISC_END, FWD)]
    for tag, f in (("BASE", lambda h: True), ("Z44na low hold", lambda h: h <= med), ("Z44nb high hold", lambda h: h > med)):
        es = [e for h, e in BA if f(h)]
        out.append(t.line(tag + " disc", [e for e in es if e["day"] <= DISC_END]))
        out.append(t.line(tag + " fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
