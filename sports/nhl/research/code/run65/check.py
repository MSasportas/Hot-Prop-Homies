"""Run 65 challenge of translated_gap (NHL), POST HOC and descriptive: by read, by hours to puck, overlap with the Q1b bets, by month, without the best nights.
Usage, from sports/nhl: python -I research/code/run65/check.py"""
import collections, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.getcwd()
sys.path[:0] = [HERE, os.path.join(HERE, "..", "fwd")]
sys.argv = ["score_fwd.py", ROOT]
import score_fwd as f
sys.argv = ["tl.py", "nhl"]
import tl
q1b, start = {}, {}
for d in f.dates():
    res, st = f.shadow(d); start.update(st)
    for r in f.reads_for(d):
        if r["game"] in st and r["at"] >= st[r["game"]]: continue
        for s in ("over", "under"):
            if f.qualifies(f.Q1["Q1b"], r, s, r[s]) is not None: q1b.setdefault((str(r["game"]), str(r["pid"]), s), r["pull"])
start = {str(k): v for k, v in start.items()}
es = [e for e in tl.R["translated_gap"] if e["day"] < tl.FWD]; out = []
def show(n, x): out.append(tl.rep(n, x) if x else n + " none")
hrs = lambda e: (start[e["gid"]] - tl.iso(e["at"])).total_seconds() / 3600 if e["gid"] in start else None
for r in "ABC": show("read " + r, [e for e in es if e["read"] == r])
show("puck >= 6.5 h", [e for e in es if (hrs(e) or 0) >= 6.5]); show("puck < 6.5 h", [e for e in es if hrs(e) is not None and hrs(e) < 6.5])
show("also a Q1b bet", [e for e in es if (e["gid"], e["pid"], e["side"]) in q1b]); new = [e for e in es if (e["gid"], e["pid"], e["side"]) not in q1b]
show("NOT a Q1b bet", new); show("NOT Q1b, reads B/C", [e for e in new if e["read"] != "A"])
for n in (0, 1, 2): show("%d books on the exact line" % n, [e for e in es if e["exact"] == n])
for m in sorted({e["day"][:7] for e in es}): show(m, [e for e in es if e["day"][:7] == m])
for l in sorted({e["line"] for e in es}): show("line %.1f" % l, [e for e in es if e["line"] == l])
by = collections.Counter()
for e in es: by[e["day"]] += tl.un(e)
best = {d for d, _ in by.most_common(3)}; show("without best 3 nights", [e for e in es if e["day"] not in best])
cx = [e["close_exact"] * tl.dec(e["both"][e["side"]][0]) - 1 for e in es if e["close_exact"] is not None]
out.append("CLV with exact-line books only (>= 1): %+.1f%% (n %d)" % (100 * sum(cx) / len(cx), len(cx)))
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "check_results.txt"), "w", newline="\n").write(txt + "\n")
