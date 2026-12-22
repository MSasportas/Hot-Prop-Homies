"""leader_book_chosen_blind (both sports). Registered in HYPOTHESES.md Run 56 before any run.

Usage, from sports/<sport>: python -I research/code/run56/leader.py <nhl|nba>
Stage 1 ranks books on the first half of nights by how far Hard Rock moves toward them (prices only).
Stage 2 bets the top book's gap on the second half. The same file lives under each sport's run56 dir.
"""
import collections, os, statistics, sys

SPORT = sys.argv[1]
sys.argv = [sys.argv[0], "."]          # the shared loaders read the sport folder from argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
from stats56 import dec, report
FWD = "2026-12-22"
GAP, MIN_ROWS = 0.02, 100
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY, READS, MARKETS = "pull", "ABC", ("shots",)
    fair, pairs, grade = t.fair, t.pairs, t.grade
else:
    import auto_hypothesis as ah
    import trend_n31 as t
    KEY, READS, MARKETS = "read", "ABCD", ("points", "rebounds", "assists", "threes")
    BOX = ah._load_box()
    fair = ah._fo

    def pairs(m):
        return ah.odds.pairs((m or {}).get("outcomes"))

    def grade(gid, pid, m, line, side):
        return ah._grade(BOX, gid, pid, m, line, side)


def load():
    """rows[day] = [(gid, market, {read: {book: {(pid, line): fair over}}}, {read: hr quotes})]"""
    rows = collections.defaultdict(list)
    for day, byg in t.load_days().items():
        for gid, fs in byg.items():
            by_read = {f.get(KEY): f for f in fs if f.get(KEY) in tuple(READS)}
            for m in MARKETS:
                fairs, quotes = {}, {}
                for r, f in by_read.items():
                    if m not in (f.get("markets") or {}):
                        continue
                    quotes[r] = pairs(f["markets"][m])
                    fairs[r] = {b: {k: fair(q) for k, q in pairs(v.get(m)).items()} for b, v in (f.get("others") or {}).items()}
                    fairs[r]["HR"] = {k: fair(q) for k, q in quotes[r].items()}
                if quotes:
                    rows[day].append((gid, m, fairs, quotes))
    return rows


def rank(rows, days):
    move = collections.defaultdict(list)
    for d in days:
        for _, _, fairs, _ in rows[d]:
            for r, nxt in zip(READS, READS[1:]):
                if r not in fairs or nxt not in fairs:
                    continue
                for k, h in fairs[r]["HR"].items():
                    h2 = fairs[nxt]["HR"].get(k)
                    if h is None or h2 is None:
                        continue
                    for b, book in fairs[r].items():
                        f = book.get(k)
                        if b != "HR" and f is not None and abs(f - h) >= GAP:
                            move[b].append((h2 - h) * (1 if f > h else -1))
    return sorted(((statistics.mean(v), len(v), b) for b, v in move.items()), reverse=True)


def bets(rows, days, leader, use_ev):
    out = []
    for d in days:
        for gid, m, fairs, quotes in rows[d]:
            seen = set()
            for i, r in enumerate(READS[:3]):
                if r not in fairs:
                    continue
                later = [x for x in READS[i + 1:] if x in fairs]
                cands = []
                for k, h in fairs[r]["HR"].items():
                    f = fairs[r].get(leader, {}).get(k)
                    if h is None or f is None or k[0] in seen:
                        continue
                    for side, pf, ph in (("over", f, h), ("under", 1 - f, 1 - h)):
                        price = quotes[r][k][side]
                        if -200 <= price <= 200 and (pf * dec(price) >= 1 if use_ev else pf - ph >= GAP):
                            cands.append((pf * dec(price), k, side, price))
                for ev, k, side, price in sorted(cands, key=lambda c: (-c[0], c[1], c[2])):
                    if k[0] in seen:
                        continue
                    seen.add(k[0])
                    close = None
                    if later:
                        fs = [v[k] for b, v in fairs[later[-1]].items() if b not in ("HR", leader) and v.get(k) is not None]
                        if len(fs) >= 3:
                            p = statistics.median(fs)
                            close = p if side == "over" else 1 - p
                    out.append(dict(day=d, gid=gid, m=m, read=r, side=side, price=price, close=close,
                                    res=grade(gid, k[0], m, k[1], side)))
    return out


def main():
    rows = load()
    disc = sorted(d for d in rows if d < FWD)
    train, test = disc[:len(disc) // 2], disc[len(disc) // 2:]
    fwd = sorted(d for d in rows if d >= FWD)
    ranks = rank(rows, train)
    leader = next(b for _, n, b in ranks if n >= MIN_ROWS)
    out = ["%s leader_book_chosen_blind: train %s..%s (%d nights), test %s..%s (%d nights)" % (
        SPORT, train[0], train[-1], len(train), test[0], test[-1], len(test)),
        "Mean Hard Rock move toward the book by the next read (probability points), train nights:"]
    out += ["  %-12s %+.2f (n %d)" % (b, mv * 100, n) for mv, n, b in ranks]
    out.append("Same ranking on the test nights (stability check):")
    out += ["  %-12s %+.2f (n %d)" % (b, mv * 100, n) for mv, n, b in rank(rows, test)]
    out.append("LEADER: " + leader)
    ev, gap = bets(rows, test, leader, True), bets(rows, test, leader, False)
    out += [report("REGISTERED EV>=0 vs leader", ev), report("companion gap>=2pt, no EV floor", gap)]
    out += [report("  post hoc %s=%s" % (f, v), [e for e in ev if e[f] == v])
            for f in ("side", "read", "m") for v in sorted({e[f] for e in ev})]
    out.append("Context, EV>=0 vs each other book on the same nights:")
    out += [report("  " + b, bets(rows, test, b, True)) for _, _, b in ranks if b != leader]
    out.append(report("FORWARD", bets(rows, fwd, leader, True)))
    txt = "\n".join(out)
    print(txt)
    with open(os.path.join(HERE, "leader_results.txt"), "w") as fh:
        fh.write(txt + "\n")


main()
