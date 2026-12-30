"""Run 68b: gap bets split by same-game breadth (Run 68 ha.py was not testable). Registered in HYPOTHESES.md (Run 68) before any run.
Usage, from sports/<sport>: python -I research/code/run68/ha.py <nhl|nba>. Stored data only. Reuses the Run 67 row loader."""
import collections, os, statistics as S, sys
SPORT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], SPORT]
sys.path[:0] = [os.path.join(HERE, "..", "run67")]
import runpy, types
src = open(os.path.join(HERE, "..", "run67", "pc.py")).read().split("# running normal equations")[0]
g = {"__file__": os.path.join(HERE, "..", "run67", "pc.py"), "__name__": "pc_lib"}
sys.argv = [sys.argv[0], SPORT]
exec(compile(src, "pc_head", "exec"), g)
iso, books, pairs, fo, dec, grade, t = (g[k] for k in ("iso", "books", "pairs", "fo", "dec", "grade", "t"))
KEY, MARKETS, READS, MINB, logit, expit, rep = (g[k] for k in ("KEY", "MARKETS", "READS", "MINB", "logit", "expit", "rep"))
FWD = "2026-12-30"; EDGE = .02
def fresh_ages(f, m):
    return {b: (iso(f["at"]) - iso(v[m]["last_update"])).total_seconds() / 60 for b, v in (f.get("others") or {}).items()
            if (v.get(m) or {}).get("last_update") and (iso(f["at"]) - iso(v[m]["last_update"])).total_seconds() < 3600}
R = collections.defaultdict(list); ages = []
for day, byg in sorted(t.load_days().items()):
    seen = set()
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}
        fs = [f for f in fs if f.get(KEY) in ("A", "B", "C", "D") and rd[f[KEY]] is f]
        for f in fs:
            if f[KEY] not in READS: continue
            for m in MARKETS:
                hm = (f.get("markets") or {}).get(m)
                if not hm or not hm.get("last_update"): continue
                age = (iso(f["at"]) - iso(hm["last_update"])).total_seconds() / 60
                H = pairs(hm); best = {}
                for k, q in H.items():
                    p = fo(q)
                    if p is not None and (k[0] not in best or abs(p - .5) < best[k[0]][0]): best[k[0]] = (abs(p - .5), k)
                bk = books(f, m); ag = fresh_ages(f, m); lb = books(fs[-1], m) if fs[-1]["at"] > f["at"] else {}
                for _, k in best.values():
                    now = {b: q[k] for b, q in bk.items() if k in q}
                    if len(now) < MINB or (gid, k[0], m) in seen: continue
                    fair = S.median(now.values()); h = H[k]
                    ev = {s: (fair if s == "over" else 1 - fair) * dec(h[s]) - 1 for s in ("over", "under") if -200 <= h[s] <= 200}
                    if not ev: continue
                    s = max(ev, key=ev.get)
                    if ev[s] < EDGE: continue
                    seen.add((gid, k[0], m))
                    late = [q[k] for q in lb.values() if k in q]
                    clv = None
                    if len(late) >= MINB:
                        f1 = S.median(late); clv = (f1 if s == "over" else 1 - f1) * dec(h[s]) - 1
                    behind = age - S.median([ag[b] for b in now if b in ag]) if any(b in ag for b in now) else None
                    both = {z: (h[z], grade(gid, k[0], m, k[1], z)) for z in ("over", "under")}
                    e = dict(day=day, gid=gid, m=m, read=f[KEY], side=s, both=both, clv=clv, age=age, behind=behind)
                    ages.append(age); R["all"].append(e)
bc = collections.Counter((e["day"], e["gid"], e["side"], e["read"]) for e in R["all"])
for e in R["all"]: e["n"] = bc[e["day"], e["gid"], e["side"], e["read"]]
disc = [e for e in R["all"] if e["day"] < FWD]; fwd = [e for e in R["all"] if e["day"] >= FWD]
out = ["%s breadth counts (disc): %s" % (SPORT, sorted(collections.Counter(e["n"] for e in disc).items()))]
cells = {"all gap bets": lambda e: True, "breadth 1": lambda e: e["n"] == 1, "breadth 2-3": lambda e: 2 <= e["n"] <= 3, "breadth 4+": lambda e: e["n"] >= 4,
         "UNDERS ONLY breadth 1-3 (post hoc control)": lambda e: e["side"] == "under" and e["n"] <= 3,
         "UNDERS ONLY breadth 4+ (post hoc control)": lambda e: e["side"] == "under" and e["n"] >= 4,
         "UNDERS ONLY breadth 4-5": lambda e: e["side"] == "under" and 4 <= e["n"] <= 5,
         "UNDERS ONLY breadth 6+": lambda e: e["side"] == "under" and e["n"] >= 6}
for name, fn in cells.items():
    out.append(rep(name + " disc", [e for e in disc if fn(e)]))
    out.append("   " + rep(name + " fwd", [e for e in fwd if fn(e)]))
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "gbr_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
