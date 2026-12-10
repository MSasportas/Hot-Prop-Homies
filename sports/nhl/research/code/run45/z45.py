"""Z45a/b/c NHL. Registered in HYPOTHESES.md Run 45. Usage (from sports/nhl): python -I research/code/run45/z45.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z45_results.txt")
FWD = "2026-12-10"; M = "shots"
def main():
    days = t.load_days(); A_, B_, Cc = [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            C = {f["pull"]: f for f in fs if f.get("pull") in ("A","B","C")}.get("C")
            if not C or M not in (C.get("markets") or {}): continue
            hr = int(C["at"][11:13])
            hc = t.pairs(C["markets"][M]); pin = t.pairs((((C.get("others") or {}).get("pinnacle")) or {}).get(M)); best = {}
            for (pid, line), q in hc.items():
                fo = t.fair(q)
                if fo is None: continue
                if pid not in best or abs(fo-.5) < best[pid][0]: best[pid] = (abs(fo-.5), line)
            for pid, (_, line) in best.items():
                q = hc[(pid, line)]; pq = pin.get((pid, line)); fp = t.fair(pq)
                if fp is None: continue
                mk = lambda s, pr: dict(day=day,gid=gid,pid=pid,m=M,line=line,side=s,price=pr,res=t.grade(gid,pid,M,line,s),close_pin=None)
                c = []; g = []
                for s in ("over","under"):
                    pr = q.get(s); pp = pq.get(s)
                    if pr is None or not (-200 <= pr <= 200): continue
                    ev = t.side_p(fp, s)*t.dec(pr) - 1
                    if ev >= .02: c.append((ev, s, pr))
                    if pp is not None and t.dec(pr) - t.dec(pp) >= .15: g.append((t.dec(pr)-t.dec(pp), s, pr))
                if c:
                    ev, s, pr = max(c); (A_ if hr < 18 else B_).append(mk(s, pr))
                if g:
                    d, s, pr = max(g); Cc.append(mk(s, pr))
    out = ["NHL Z45. Nights %d. Fwd from %s." % (len(days), FWD)]
    for tag, es in (("Z45a early", A_), ("Z45b late", B_), ("Z45c raw payout", Cc)):
        out.append(t.line(tag+" disc", [e for e in es if e["day"] < FWD]))
        out.append(t.line(tag+" fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
main()
