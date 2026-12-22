"""combo_consensus_gap and combo_vs_singles. Registered in HYPOTHESES.md Run 56 before any run.

Usage, from sports/nba: python -I research/code/run56/combo.py
"""
import collections, math, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
sys.argv = [sys.argv[0], "."]
import auto_hypothesis as ah
import trend_n31 as t
from stats56 import dec, report

FWD = "2026-12-22"
PARTS = {"pra": ("points", "rebounds", "assists"), "points_rebounds": ("points", "rebounds"),
         "points_assists": ("points", "assists"), "rebounds_assists": ("rebounds", "assists")}
STAT = {"points": "pts", "rebounds": "reb", "assists": "ast"}
z = statistics.NormalDist().inv_cdf
BOX = ah._load_box()


def pairs(m):
    return ah.odds.pairs((m or {}).get("outcomes"))


def grade(gid, pid, m, line, side):
    b = BOX.get((gid, pid))
    if not b:
        return "?"
    if b.get("dnp") or not b.get("min"):
        return "V"
    x = sum(b[STAT[p]] for p in PARTS[m])
    return "P" if x == line else ("W" if (x > line) == (side == "over") else "L")


def fairs(f, m):
    """{(pid, line): [no-vig over of each other book]}"""
    out = collections.defaultdict(list)
    for v in (f.get("others") or {}).values():
        for k, q in pairs(v.get(m)).items():
            p = ah._fo(q)
            if p is not None:
                out[k].append(p)
    return out


def single_mean(fs, pid):
    """(mean, sd) implied by the most-quoted line of one single market, or None."""
    lines = [(len(v), -k[1], v) for k, v in fs.items() if k[0] == pid and len(v) >= 3]
    if not lines:
        return None
    _, neg, ps = max(lines, key=lambda x: x[:2])
    sd = 1.25 * math.sqrt(-neg)
    return -neg + sd * z(statistics.median(ps)), sd


def main():
    base, gap, parts, cover = [], [], [], collections.Counter()
    for day, byg in sorted(t.load_days().items()):
        night = collections.defaultdict(list)
        best = {}
        for gid, fs in byg.items():
            f = next((x for x in fs if x.get("read") == "C" and "pra" in (x.get("markets") or {})), None)
            if f is None:
                continue
            cover[day] += 1
            singles = {m: fairs(f, m) for m in STAT}
            for m in PARTS:
                others, main_line = fairs(f, m), {}
                hr = pairs(f["markets"].get(m))
                for k, q in hr.items():
                    p = ah._fo(q)
                    if p is not None and (k[0] not in main_line or abs(p - .5) < abs(main_line[k[0]][1] - .5)):
                        main_line[k[0]] = (k[1], p)
                for pid, (line, ph) in main_line.items():
                    q = hr[(pid, line)]
                    cons = others.get((pid, line), [])
                    for side in ("over", "under"):
                        if not -200 <= q[side] <= 200:
                            continue
                        e = dict(day=day, gid=gid, pid=pid, m=m, side=side, price=q[side], res=grade(gid, pid, m, line, side))
                        base.append(e)
                        if len(cons) >= 3:
                            p = statistics.median(cons)
                            ev = (p if side == "over" else 1 - p) * dec(q[side]) - 1
                            if ev >= .02 and ev > best.get(pid, (0,))[0]:
                                best[pid] = (ev, e)
                    ms = [single_mean(singles[s], pid) for s in PARTS[m]]
                    if None not in ms:
                        sd = 1.1 * math.sqrt(sum(s * s for _, s in ms))
                        hr_mean = line + sd * z(ph)
                        night[m].append((sum(x for x, _ in ms) / hr_mean - 1, gid, pid, line, q))
        gap += [e for _, e in best.values()]
        pick = {}
        for m, rows in night.items():
            med = statistics.median(r[0] for r in rows)
            for rel, gid, pid, line, q in rows:
                rel -= med
                side = "over" if rel > 0 else "under"
                if abs(rel) >= .03 and -200 <= q[side] <= 200 and abs(rel) > pick.get(pid, (0,))[0]:
                    pick[pid] = (abs(rel), dict(day=day, gid=gid, pid=pid, m=m, side=side, price=q[side], res=grade(gid, pid, m, line, side)))
        parts += [e for _, e in pick.values()]
    out = ["NBA combos: %d nights, %d games at read C" % (len(cover), sum(cover.values()))]
    for tag, es in (("BASELINE all main-line sides", base), ("REGISTERED combo_consensus_gap", gap), ("REGISTERED combo_vs_singles", parts)):
        es, fwd = [e for e in es if e["day"] < FWD], [e for e in es if e["day"] >= FWD]
        out.append(report(tag, es))
        out += [report("  post hoc %s=%s" % (f, v), [e for e in es if e[f] == v]) for f in ("side", "m") for v in sorted({e[f] for e in es})]
        out.append(report("  FORWARD", fwd))
    txt = "\n".join(out)
    print(txt)
    with open(os.path.join(HERE, "combo_results.txt"), "w") as fh:
        fh.write(txt + "\n")


main()
