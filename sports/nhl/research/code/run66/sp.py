"""Run 66: early_gap_bookcount / early_gap_pinnacle / early_gap_band. Registered in HYPOTHESES.md (Run 66) before any run.
Usage, from sports/nhl: python -I research/code/run66/sp.py. Stored data only; reads, grading and EV come from fwd/score_fwd.py."""
import collections, os, random, statistics as S, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "fwd"))
sys.argv = [sys.argv[0], os.getcwd()]
import score_fwd as f
FWD = "2026-12-28"; START = "2026-11-04"
rows = []
for d in f.dates():
    if d < START: continue
    res, start = f.shadow(d); seen = set(); rs = f.reads_for(d); last = {}
    for r in rs: last[(r["game"], r["pid"], r["line"])] = r
    for r in rs:
        k = (r["game"], r["pid"], r["line"]); st = start.get(r["game"])
        if r["pull"] != "A" or r["cons"] is None or r["under"] < -200 or k in seen or st is None or r["at"] >= st: continue
        seen.add(k); h = (st - r["at"]).total_seconds() / 3600; ev = f.ev(1 - r["cons"], r["under"])
        pl = f.grade(res.get(k), "under", r["line"], r["under"])
        if pl is None or h < 6.5 or ev < .01 - 1e-12: continue
        l = last[k]; cl = (1 - l["cons"]) * f.dec(r["under"]) - 1 if l is not r and l["cons"] is not None else None
        rows.append(dict(g=(d, r["game"]), day=d, pl=pl, clv=cl, n=r["books"], pin=r["pin"] is not None, p=r["under"]))
def boot(rs):
    by = collections.defaultdict(list)
    for r in rs: by[r["g"]].append(r["pl"])
    v = list(by.values()); rng = random.Random(7); o = []
    for _ in range(2000):
        s = rng.choices(v, k=len(v)); o.append(100 * sum(map(sum, s)) / sum(map(len, s)))
    o.sort(); return o[100], o[1899]
def show(tag, rs):
    if not rs: return "%-34s none" % tag
    c = [r["clv"] for r in rs if r["clv"] is not None]
    return "%-34s n %d W %d ROI %+.1f%% CI90 [%+.1f, %+.1f] CLV %s" % ((tag, len(rs), sum(r["pl"] > 0 for r in rs), 100 * S.mean(r["pl"] for r in rs)) + boot(rs) +
        ("%+.1f%% (n %d)" % (100 * S.mean(c), len(c)) if c else "n/a",))
out = ["early gap unders, 6.5+ h, nights %s to %s, graded %d" % (START, max(r["day"] for r in rows), len(rows))]
for per, sel in (("disc", lambda r: r["day"] < FWD), ("fwd", lambda r: r["day"] >= FWD)):
    b = [r for r in rows if sel(r)]; out.append("-- " + per); out.append(show("all", b))
    for tag, fn in (("books 1-2", lambda r: r["n"] <= 2), ("books 3+", lambda r: r["n"] >= 3), ("with Pinnacle", lambda r: r["pin"]), ("no Pinnacle", lambda r: not r["pin"]),
                    ("HR under -200..-141", lambda r: r["p"] <= -141), ("HR under -140..-101", lambda r: -140 <= r["p"] <= -101), ("HR under +100 up", lambda r: r["p"] >= 100)):
        out.append(show(tag, [r for r in b if fn(r)]))
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "sp_results.txt"), "w", newline="\n").write(txt + "\n")
