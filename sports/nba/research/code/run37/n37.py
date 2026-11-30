"""N37a/b/d NBA early X reads. Registered in HYPOTHESES.md Run 37 before any run.
Usage (from sports/nba): python -I research/code/run37/n37.py"""
import os, sys, statistics, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
import trend_n31 as t, auto_hypothesis as ah  # noqa
from odds import decimal as dec  # noqa
OUT = os.path.join(HERE, "n37_results.txt")

def cons(f, m, k):
    qs = [x for x in (ah._fo(ah._bk(f, b, m).get(k)) for b in (f.get("others") or {})) if x is not None]
    return statistics.median(qs) if len(qs) >= 3 else None

def close_of(fs, f, m, k, s):
    later = [x for x in fs if x["at"] > f["at"] and x["read"] in ("A","B","C","D")] or [x for x in fs if x["at"] > f["at"]]
    if not later: return None
    pin = ah._fo(ah._bk(later[-1], "pinnacle", m).get(k))
    return ah._side_p(pin, s)

def main():
    box = ah._load_box(); days = t.load_days(); NA, NB = [], []; desc = collections.defaultdict(list)
    for day, byg in sorted(days.items()):
        for gid, fs in byg.items():
            R = {f["read"]: f for f in fs}
            for rd, f in R.items():
                for m in f["markets"]:
                    hq = ah._hr(f, m)
                    for k, h in hq.items():
                        fh, c = ah._fo(h), cons(f, m, k)
                        if fh is not None and c is not None: desc[rd].append(fh - c)
            early = next((R[r] for r in ("X360", "X240", "X180") if r in R), None)
            if not early or "C" not in R: continue
            C = R["C"]; seen = set()
            for m in early["markets"]:
                hq, hc = ah._hr(early, m), ah._hr(C, m)
                for k, h in sorted(hq.items()):
                    pid, line = k
                    if (pid, m) in seen or not (h.get("over") and h.get("under")): continue
                    c = cons(early, m, k)
                    if c is None: continue
                    best = None
                    for s in ("over", "under"):
                        p = h[s]
                        if not (-200 <= p <= 200): continue
                        ev = ah._side_p(c, s) * dec(p) - 1
                        if ev >= 0.02 and (best is None or ev > best[0]): best = (ev, s)
                    if not best: continue
                    s = best[1]; seen.add((pid, m)); res = ah._grade(box, gid, pid, m, line, s)
                    cl = close_of(fs, early, m, k, s)
                    NA.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=h[s], res=res, close_pin=cl))
                    pc = (hc.get(k) or {}).get(s)
                    if pc is not None and -200 <= pc <= 200:
                        NB.append(dict(day=day, gid=gid, pid=pid, m=m, line=line, side=s, price=pc, res=res, close_pin=cl))
    out = ["NBA N37 early X reads. Nights %d (%s..%s). Forward from 2026-11-30." % (len(days), min(days), max(days))]
    for tag, es in (("N37a bet at early X price", NA), ("N37b same rows at C price", NB)):
        out.append(""); out.append(t.line(tag + " all", es))
        for s in ("over", "under"): out.append(t.line(tag + " " + s, [e for e in es if e["side"] == s]))
        out.append(t.line(tag + " forward", [e for e in es if e["day"] >= "2026-11-30"]))
    out.append(""); out.append("N37d DESCRIPTIVE mean (HR no-vig over - others' median) by read; two-sided HR lines with >=3 others. Not a test.")
    for rd, v in sorted(desc.items()): out.append("  %-5s n=%7d mean_gap=%+.4f" % (rd, len(v), sum(v)/len(v)))
    txt = "\n".join(out); print(txt); open(OUT, "w").write(txt + "\n")
main()
