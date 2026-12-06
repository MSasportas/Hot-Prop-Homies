"""Z43a/Z43b NHL. Registered in HYPOTHESES.md Run 43 before any run.
Usage (from sports/nhl): python -I research/code/run43/z43.py ."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31"))
import trend_n31_nhl as t  # noqa
OUT = os.path.join(HERE, "z43_results.txt")
DISC_END, FWD = "2026-12-05", "2026-12-06"
M = "shots"

def main():
    days = t.load_days(); CH, DG, BA = [], [], []
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            P = {f["pull"]: f for f in fs if f.get("pull") in ("A", "B", "C")}
            if "C" not in P or M not in (P["C"].get("markets") or {}): continue
            C = P["C"]; hc = t.pairs(C["markets"][M])
            pin = t.pairs((((C.get("others") or {}).get("pinnacle")) or {}).get(M))
            best = {}
            for (pid, line), q in hc.items():
                fo = t.fair(q)
                if fo is None: continue
                if pid not in best or abs(fo - 0.5) < best[pid][0]: best[pid] = (abs(fo - 0.5), line)
            for pid, (_, line) in best.items():
                q = hc[(pid, line)]; fp = t.fair(pin.get((pid, line)))
                if fp is None: continue
                for s in ("over", "under"):
                    pr = q.get(s)
                    if pr is None or not (-200 <= pr <= 200): continue
                    pP = fp if s == "over" else 1 - fp
                    e = dict(day=day, gid=gid, pid=pid, m=M, line=line, side=s, price=pr, res=t.grade(gid, pid, M, line, s), close_pin=None)
                    BA.append(e)
                    if pP >= 0.58: CH.append(e)
                    elif pP <= 0.42: DG.append(e)
    out = ["NHL Z43. Nights %d (%s..%s). Discovery <= %s; forward from %s." % (len(days), min(days), max(days), DISC_END, FWD)]
    for tag, es in (("BASE both sides", BA), ("Z43a CHALK", CH), ("Z43b DOG", DG)):
        for sub, f in (("all", lambda e: True), ("over", lambda e: e["side"] == "over"), ("under", lambda e: e["side"] == "under")):
            d = [e for e in es if e["day"] <= DISC_END and f(e)]
            out.append(t.line("%s disc %s" % (tag, sub), d))
        out.append(t.line(tag + " fwd", [e for e in es if e["day"] >= FWD]))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
