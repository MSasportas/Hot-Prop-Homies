"""Z46na/Z46nb NBA. Registered in HYPOTHESES.md Run 46b. Usage (from sports/nba): python -I research/code/run46/nba_z46.py"""
import os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z46_results.txt")
FWD = "2026-12-11"; MK = ("rebounds", "threes")
def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)
def main():
    box = ah._load_box(); days = t.load_days(); base = []; prev = {}
    for day, byg in sorted(days.items()):
        night = []
        for gid, fs in byg.items():
            C = {f["read"]: f for f in fs if f.get("read") in ("A", "C")}.get("C")
            if not C: continue
            later = [x for x in fs if x["at"] > C["at"]]
            for m in MK:
                if m not in (C.get("markets") or {}): continue
                hc = ah._hr(C, m); pin = ah._bk(C, "pinnacle", m); best = {}
                for (pid, line), q in hc.items():
                    fo = ah._fo(q)
                    if fo is None: continue
                    if pid not in best or abs(fo - .5) < best[pid][0]: best[pid] = (abs(fo - .5), line)
                for pid, (_, line) in best.items():
                    q = hc[(pid, line)]; pq = pin.get((pid, line)); fp = ah._fo(pq)
                    if fp is None or pq.get("over") is None or pq.get("under") is None: continue
                    c = []
                    for s in ("over", "under"):
                        pr = q.get(s)
                        if pr is None or not (-200 <= pr <= 200): continue
                        ev = (fp if s == "over" else 1 - fp) * dec(pr) - 1
                        if ev >= .02: c.append((ev, s, pr))
                    if c:
                        ev, s, pr = max(c)
                        cl = ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, line))), s) if later else None
                        night.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=pr, key=(gid, m, s),
                                          res=ah._grade(box, gid, pid, m, line, s), close_pin=cl))
        cnt = defaultdict(int)
        for e in night: cnt[e["key"]] += 1
        for e in night:
            e["clu"] = cnt[e["key"]] >= 3; e["per"] = prev.get((e["pid"], e["m"])) == e["side"]
        base += night
        for e in night: prev[(e["pid"], e["m"])] = e["side"]
    out = ["NBA Z46n. Nights %d. fwd from %s" % (len(days), FWD)]
    for tag, es in (("baseline gap", base), ("Z46na cluster", [e for e in base if e["clu"]]), ("Z46nb persistence", [e for e in base if e["per"]])):
        out.append(t.line(tag + " disc", [e for e in es if e["day"] < FWD]))
        out.append(t.line(tag + " fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
