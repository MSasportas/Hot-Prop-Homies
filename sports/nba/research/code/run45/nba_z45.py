"""Z45na/Z45nb NBA. Registered in HYPOTHESES.md Run 44 before any run.
Usage (from sports/nba): python -I research/code/run45/nba_z45.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
OUT = os.path.join(HERE, "nba_z45_results.txt")
FWD = "2026-12-10"

def be(a): return (-a) / (-a + 100.0) if a < 0 else 100.0 / (a + 100.0)
def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)

def main():
    box = ah._load_box(); days = t.load_days(); EA, EB, RC = [], [], []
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
                    hr = int(C["at"][11:13]); cl_f = lambda s_: ah._side_p(ah._fo(ah._bk(later[-1], "pinnacle", m).get((pid, line))), s_) if later else None
                    mk = lambda s_, pr: dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s_, price=pr,
                             res=ah._grade(box, gid, pid, m, line, s_), close_pin=cl_f(s_))
                    c = []; g = []
                    for s_ in ("over", "under"):
                        pr = q.get(s_); pp = pq.get(s_)
                        if pr is None or not (-200 <= pr <= 200): continue
                        ev = (fp if s_ == "over" else 1 - fp) * dec(pr) - 1
                        if ev >= .02: c.append((ev, s_, pr))
                        if pp is not None and dec(pr) - dec(pp) >= .15: g.append((dec(pr) - dec(pp), s_, pr))
                    if c:
                        ev, s_, pr = max(c); (EA if hr < 19 else EB).append(mk(s_, pr))
                    if g:
                        d, s_, pr = max(g); RC.append(mk(s_, pr))
    out = ["NBA Z45n. Nights %d. fwd from %s" % (len(days), FWD)]
    for tag, es in (("Z45na early", EA), ("Z45nb late", EB), ("Z45nc raw payout", RC)):
        out.append(t.line(tag + " disc", [e for e in es if e["day"] < FWD]))
        out.append(t.line(tag + " fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
