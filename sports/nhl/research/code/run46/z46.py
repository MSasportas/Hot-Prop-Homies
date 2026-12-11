"""Z46a/b NHL. Registered in HYPOTHESES.md Run 46. Usage (from sports/nhl): python -I research/code/run46/z46.py"""
import os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z46_results.txt")
FWD = "2026-12-11"; M = "shots"
def main():
    days = t.load_days(); base = []; prev = {}  # pid -> (day, side) last night's qualifier
    for day, byg in sorted(days.items()):
        night = []
        for gid, fs in byg.items():
            C = {f["pull"]: f for f in fs if f.get("pull") in ("A","B","C")}.get("C")
            if not C or M not in (C.get("markets") or {}): continue
            team = {o["pid"]: o.get("team") for o in C["markets"][M].get("outcomes", []) if "pid" in o}
            hc = t.pairs(C["markets"][M]); pin = t.pairs((((C.get("others") or {}).get("pinnacle")) or {}).get(M)); best = {}
            for (pid, line), q in hc.items():
                fo = t.fair(q)
                if fo is None: continue
                if pid not in best or abs(fo-.5) < best[pid][0]: best[pid] = (abs(fo-.5), line)
            for pid, (_, line) in best.items():
                q = hc[(pid, line)]; fp = t.fair(pin.get((pid, line)))
                if fp is None: continue
                c = []
                for s in ("over","under"):
                    pr = q.get(s)
                    if pr is None or not (-200 <= pr <= 200): continue
                    ev = t.side_p(fp, s)*t.dec(pr) - 1
                    if ev >= .02: c.append((ev, s, pr))
                if c:
                    ev, s, pr = max(c)
                    night.append(dict(day=day,gid=gid,pid=pid,m=M,line=line,side=s,price=pr,team=(gid,team.get(pid)),
                                      res=t.grade(gid,pid,M,line,s),close_pin=None))
        cnt = defaultdict(int)
        for e in night: cnt[(e["team"], e["side"])] += 1
        for e in night:
            e["clu"] = cnt[(e["team"], e["side"])] >= 3 and e["team"][1] is not None
            e["per"] = prev.get(e["pid"]) == e["side"]
        base += night
        for e in night: prev[e["pid"]] = e["side"]
    out = ["NHL Z46. Nights %d. Fwd from %s." % (len(days), FWD)]
    for tag, es in (("baseline gap", base), ("Z46a team cluster", [e for e in base if e["clu"]]), ("Z46b persistence", [e for e in base if e["per"]])):
        out.append(t.line(tag+" disc", [e for e in es if e["day"] < FWD]))
        out.append(t.line(tag+" fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT,"w").write(txt+"\n")
main()
