"""teammate_spillover_follow / _fade. Registered in HYPOTHESES.md Run 59 before any run.
Usage, from sports/<sport>: python -I research/code/run59/spill.py <nhl|nba>
Same file in both sports. Stored odds only; grading loaders are run31's, stats are run56's."""
import collections, os, statistics, sys

SPORT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
for d in ("run31", "run56", "."):
    sys.path.insert(0, os.path.join(CODE, d))
sys.argv = [sys.argv[0], "."]
from stats56 import dec, report

FWD, MOVE, MIN_BOOKS, MIN_MATES = "2026-12-24", .01, 3, 3
OPP = {"over": "under", "under": "over"}
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY, MARKETS, fair, grade = "pull", ("shots",), t.fair, t.grade
    def hard_rock(f, m): return t.pairs((f.get("markets") or {}).get(m))
    def others(f, m): return {b: t.pairs(v.get(m)) for b, v in (f.get("others") or {}).items()}
else:
    import auto_hypothesis as ah, trend_n31 as t
    KEY, MARKETS, fair, box = "read", ("points", "rebounds", "assists", "threes"), ah._fo, ah._load_box()
    def hard_rock(f, m): return ah._hr(f, m)
    def others(f, m): return {b: ah._bk(f, b, m) for b in (f.get("others") or {})}
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)


def fairs(books, key):
    return {b: p for b, q in books.items() if (p := fair(q.get(key))) is not None}


def move(b0, b1, key):
    """Change in median fair over, using only books quoting this line at both reads."""
    f0, f1 = fairs(b0, key), fairs(b1, key)
    both = f0.keys() & f1.keys()
    if len(both) < MIN_BOOKS:
        return None
    return statistics.median(f1[b] for b in both) - statistics.median(f0[b] for b in both)


def teams(f, m):
    return {str(o["pid"]): o.get("team") for o in ((f.get("markets") or {}).get(m) or {}).get("outcomes") or []}


def build(days):
    rows, funnel = [], collections.Counter()
    for day, games in sorted(days.items()):
        for gid, fs in games.items():
            reads, seen = {f.get(KEY): f for f in fs}, set()
            for x, y in (("A", "B"), ("B", "C")):
                if x not in reads or y not in reads:
                    continue
                X, Y = reads[x], reads[y]
                later = [f for f in fs if f["at"] > Y["at"]]
                for m in MARKETS:
                    h0, h1, b0, b1, team = hard_rock(X, m), hard_rock(Y, m), others(X, m), others(Y, m), teams(Y, m)
                    moves = {}  # pid -> (key, own move); one line per player, the one nearest a coin flip
                    for k in sorted(h1, key=lambda k: abs((fair(h1[k]) or 9) - .5)):
                        if str(k[0]) not in moves and (d := move(b0, b1, k)) is not None:
                            moves[str(k[0])] = (k, d)
                    for pid, (k, own) in moves.items():
                        mates = [d for p, (_, d) in moves.items() if p != pid and team.get(p) and team.get(p) == team.get(pid)]
                        if len(mates) < MIN_MATES:
                            continue
                        funnel["measured"] += 1
                        mean = statistics.mean(mates)
                        if abs(mean) < MOVE:
                            continue
                        funnel["teammates moved"] += 1
                        if abs(own) >= MOVE:
                            continue
                        funnel["own market still"] += 1
                        if h0.get(k) != h1[k] or (pid, m) in seen:
                            continue
                        funnel["Hard Rock still"] += 1
                        seen.add((pid, m))
                        side = "over" if mean > 0 else "under"
                        last = fairs(others(later[-1], m), k) if later else {}
                        for tag, s in (("follow", side), ("fade", OPP[side])):
                            price = h1[k].get(s)
                            if price is None or not -200 <= price <= 200:
                                continue
                            c = statistics.median(last.values()) if last else None
                            rows.append(dict(tag=tag, day=day, gid=gid, m=m, price=price, res=grade(gid, k[0], m, k[1], s),
                                             close=None if c is None else (c if s == "over" else 1 - c)))
    return rows, funnel


days = t.load_days()
rows, funnel = build(days)
out = ["%s nights %d, forward from %s, funnel %s" % (SPORT, len(days), FWD, dict(funnel))]
for tag in ("follow", "fade"):
    es = [e for e in rows if e["tag"] == tag]
    out += [report(tag + " discovery", [e for e in es if e["day"] < FWD]), report(tag + " forward", [e for e in es if e["day"] >= FWD])]
    if len(MARKETS) > 1:
        out += [report("  %s %s (context)" % (tag, m), [e for e in es if e["m"] == m]) for m in MARKETS]
txt = "\n".join(out)
print(txt)
open(os.path.join(HERE, "spill_results_%s.txt" % SPORT), "w").write(txt + "\n")
