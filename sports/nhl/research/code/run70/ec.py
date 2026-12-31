"""Run 70: gap bets split by whether the exchanges confirm the gap. Registered in HYPOTHESES.md (Run 70) before any run.
Usage, from sports/nhl: python -I research/code/run70/ec.py. Stored data only; reuses run69/xo.py helpers via copy of its loaders."""
import collections, os, random, statistics as S, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], "."]
sys.path[:0] = [os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
import trend_n31_nhl as t
import importlib.util
FWD = "2026-12-30"; EDGE = .02; EXCH = ("novig", "prophetx")
src = open(os.path.join(HERE, "..", "run69", "xo.py")).read()
# reuse helper functions (view, at_line, on_line, un, ci, rep, iso, logit, expit) without running its main loop
head = src.split("R = collections.defaultdict(list); lead")[0]
head = head.replace("SPORT = sys.argv[1]; sys.argv = [sys.argv[0], \".\"]; HERE = os.path.dirname(os.path.abspath(__file__))", "SPORT = 'nhl'; HERE = os.path.join(%r, '..', 'run69')" % HERE)
exec(compile(head, "xo_head", "exec"))
FWD = "2026-12-30"
R = collections.defaultdict(list); days = t.load_days(); m = "shots"
for day, byg in sorted(days.items()):
    seen = set()
    for gid, fs in byg.items():
        V = [view(f, m) for f in fs]
        for i in range(len(fs)):
            hy, by = V[i]; last = V[-1][1] if i < len(fs) - 1 else {}
            best = {}
            for k, q in hy.items():
                p = fo(q)
                if p is not None and (k[0] not in best or abs(p - .5) < best[k[0]][0]): best[k[0]] = (abs(p - .5), k)
            for _, (pid, line) in best.values():
                h = hy[pid, line]; n1 = {b: q[pid][line] for b, q in by.items() if line in q.get(pid, {})}
                if len(n1) < 3 or (gid, pid) in seen: continue
                m1 = S.median(n1.values())
                def ev(l, s): return expit(l if s == "over" else -l) * dec(h[s]) - 1
                ok = [s for s in ("over", "under") if -200 <= h[s] <= 200]
                s = max(ok, key=lambda z: ev(m1, z)) if ok else None
                if not s or ev(m1, s) < EDGE: continue
                seen.add((gid, pid))
                xf = [z for z in (at_line(by[b][pid], line) for b in EXCH if pid in by.get(b, {})) if z is not None]
                if not xf: cell = "exch_none"
                else:
                    e = ev(S.mean(xf), s); cell = "exch_agree" if e >= .02 else "exch_disagree" if e < -.02 else "exch_neutral"
                nl = {b: q[pid][line] for b, q in last.items() if line in q.get(pid, {})}; lm = S.median(nl.values()) if len(nl) >= 2 else None
                both = {z: (h[z], grade(gid, pid, m, line, z)) for z in ("over", "under")}
                R[cell].append(dict(day=day, gid=gid, m=m, side=s, both=both, clv=None if lm is None else ev(lm, s)))
out = ["nhl odds nights %d, last %s, forward from %s" % (len(days), max(days), FWD)]
for cell in ("exch_agree", "exch_neutral", "exch_disagree", "exch_none"):
    out += [rep(cell + " disc", [e for e in R[cell] if e["day"] < FWD]), rep(cell + " fwd", [e for e in R[cell] if e["day"] >= FWD])]
    out += ["   " + rep(s, [e for e in R[cell] if e["day"] < FWD and e["side"] == s]) for s in ("over", "under")]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "ec_results_nhl.txt"), "w", newline="\n").write(txt + "\n")
