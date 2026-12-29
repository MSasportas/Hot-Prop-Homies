"""Run 66 (NBA): early_gap_nba. Registered in HYPOTHESES.md (Run 66) before any run.
Usage, from sports/nba: python -I research/code/run66/eg.py. Stored data only; loaders from run31 and auto_hypothesis."""
import collections, datetime, os, random, statistics as S, sys
sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
import trend_n31 as t, auto_hypothesis as ah, odds
FWD = "2026-12-28"; MARKETS = ("points", "rebounds", "assists", "threes"); EDGE = .01
box = ah._load_box(); fo = ah._fo
def pairs(m): return odds.pairs((m or {}).get("outcomes"))
def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)
def be(a): return (-a) / (-a + 100.0) if a < 0 else 100.0 / (a + 100.0)
def iso(x): return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
def fresh(f, v, m):
    u = (v.get(m) or {}).get("last_update"); return bool(u) and (iso(f["at"]) - iso(u)).total_seconds() < 3600
rows = []
for day, byg in sorted(t.load_days().items()):
    for gid, fs in byg.items():
        for f in fs:
            rd = f.get("read")
            if rd not in ("A", "C"): continue
            later = [x for x in fs if x["at"] > f["at"]]
            for m in MARKETS:
                H = pairs((f.get("markets") or {}).get(m)); best = {}
                for k, q in H.items():
                    p = fo(q)
                    if p is not None and (k[0] not in best or abs(p - .5) < best[k[0]][0]): best[k[0]] = (abs(p - .5), k)
                oth = [pairs(v[m]) for v in (f.get("others") or {}).values() if v.get(m) and fresh(f, v, m)]
                lo = [pairs(v[m]) for v in (later[-1].get("others") or {}).values() if v.get(m)] if later else []
                for _, k in best.values():
                    ps = [p for q in oth for p in [fo(q.get(k))] if k in q and p is not None]
                    if not ps: continue
                    fp = S.median(ps); h = H[k]
                    ok = [((fp if s == "over" else 1 - fp) * dec(h[s]) - 1, s) for s in ("over", "under") if -200 <= h[s] <= 200]
                    if not ok: continue
                    ev, side = max(ok); pl = ah._grade(box, gid, k[0], m, k[1], side)
                    if pl not in ("W", "L", "P"): continue
                    pr = h[side]; pl = dec(pr) - 1 if pl == "W" else -1.0 if pl == "L" else 0.0
                    cl = [p for q in lo for p in [fo(q.get(k))] if k in q and p is not None]
                    clv = (S.median(cl) if side == "over" else 1 - S.median(cl)) * dec(pr) - 1 if cl else None
                    rows.append(dict(g=(day, gid), day=day, read=rd, m=m, line=k[1], side=side, ev=ev, pl=pl, clv=clv, cell=(m, k[1], int(be(pr) * 20))))
def excess(rs):
    c = collections.defaultdict(lambda: [0.0, 0])
    for r in rs:
        if r["ev"] < EDGE: c[r["cell"]][0] += r["pl"]; c[r["cell"]][1] += 1
    g = [r for r in rs if r["ev"] >= EDGE and c[r["cell"]][1]]
    return (len(g), S.mean(r["pl"] for r in g), S.mean(c[r["cell"]][0] / c[r["cell"]][1] for r in g)) if g else (0, 0.0, 0.0)
def boot(rs):
    by = collections.defaultdict(list)
    for r in rs: by[r["g"]].append(r)
    v = list(by.values()); rng = random.Random(7); o = []
    for _ in range(1000):
        _, a, b = excess([r for x in rng.choices(v, k=len(v)) for r in x]); o.append(100 * (a - b))
    o.sort(); return o[50], o[949]
out = ["NBA odds days %d, rows %d" % (len({r["day"] for r in rows}), len(rows))]
for per, sel in (("disc", lambda r: r["day"] < FWD), ("fwd", lambda r: r["day"] >= FWD)):
    for rd in ("A", "C"):
        for side in ("over", "under", None):
            rs = [r for r in rows if sel(r) and r["read"] == rd and (side is None or r["side"] == side)]
            if not rs: continue
            n, a, b = excess(rs); gp = [r for r in rs if r["ev"] >= EDGE]; c = [r["clv"] for r in gp if r["clv"] is not None]
            lo, hi = boot(rs) if per == "disc" and n else (0, 0)
            out.append("%s read %s %-6s gap n %d ROI %+.1f%% | matched ctrl %+.1f%% | excess %+.1f [%+.1f, %+.1f] | CLV %s" % (
                per, rd, side or "both", n, 100 * a, 100 * b, 100 * (a - b), lo, hi, "%+.1f%% (n %d)" % (100 * S.mean(c), len(c)) if c else "n/a"))
txt = "\n".join(out); print(txt); open(os.path.join(HERE, "eg_results.txt"), "w", newline="\n").write(txt + "\n")
