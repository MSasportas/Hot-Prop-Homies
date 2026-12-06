"""Z43na/Z43nb NBA. Registered in HYPOTHESES.md Run 43 before any run.
Usage (from sports/nba): python -I research/code/run43/nba_z43.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z43_results.txt")
DISC_END, FWD = "2026-12-05", "2026-12-06"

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
                    for s in ("over", "under"):
                        pr = q.get(s)
                        if pr is None or not (-200 <= pr <= 200): continue
                        pP = fp if s == "over" else 1 - fp
                        cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, line))), s) if later else None
                        e = dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=pr,
                                 res=ah._grade(box, gid, pid, m, line, s), close_pin=cl)
                        BA.append(e)
                        if pP >= 0.58: CH.append(e)
                        elif pP <= 0.42: DG.append(e)
    out = ["NBA Z43n. Nights %d (%s..%s). Discovery <= %s; forward from %s." % (len(days), min(days), max(days), DISC_END, FWD)]
    for tag, es in (("BASE both sides", BA), ("Z43na CHALK", CH), ("Z43nb DOG", DG)):
        for sub, f in (("all", lambda e: True), ("over", lambda e: e["side"] == "over"), ("under", lambda e: e["side"] == "under")):
            out.append(t.line("%s disc %s" % (tag, sub), [e for e in es if e["day"] <= DISC_END and f(e)]))
        out.append(t.line(tag + " fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
