"""Z44a/b NHL. Registered in HYPOTHESES.md Run 44. Usage (from sports/nhl): python -I research/code/run44/z44.py"""
import os, sys, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z44_results.txt")
DISC_END, FWD = "2026-12-07", "2026-12-08"; M = "shots"
def main():
    days = t.load_days(); R = []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            C = {f["pull"]: f for f in fs if f.get("pull") in ("A","B","C")}.get("C")
            if not C or M not in (C.get("markets") or {}): continue
            hc = t.pairs(C["markets"][M]); pin = t.pairs((((C.get("others") or {}).get("pinnacle")) or {}).get(M)); best = {}
            for (pid, line), q in hc.items():
                fo = t.fair(q)
                if fo is None: continue
                if pid not in best or abs(fo-.5) < best[pid][0]: best[pid] = (abs(fo-.5), line)
            for pid, (_, line) in best.items():
                q = hc[(pid, line)]; pq = pin.get((pid, line)); fp = t.fair(pq)
                if fp is None: continue
                hold = t.be(pq["over"]) + t.be(pq["under"]) - 1
                cands = []
                for s in ("over","under"):
                    pr = q.get(s)
                    if pr is None or not (-200 <= pr <= 200): continue
                    ev = t.side_p(fp, s)*t.dec(pr) - 1
                    if ev >= .02: cands.append((ev, s, pr))
                if cands:
                    ev, s, pr = max(cands)
                    R.append((hold, dict(day=day,gid=gid,pid=pid,m=M,line=line,side=s,price=pr,res=t.grade(gid,pid,M,line,s),close_pin=None)))
    med = statistics.median(h for h,_ in R) if R else 0
    out = ["NHL Z44. Nights %d. EV>=+2%% rows %d, median Pinnacle hold %.4f. Disc <= %s, fwd from %s." % (len(days), len(R), med, DISC_END, FWD)]
    for tag, f in (("BASE", lambda h: True), ("Z44a low hold", lambda h: h <= med), ("Z44b high hold", lambda h: h > med)):
        es = [e for h,e in R if f(h)]
        out.append(t.line(tag+" disc", [e for e in es if e["day"] <= DISC_END]))
        out.append(t.line(tag+" fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
main()
