"""Run 69: exchange_first_* and gap_opened_by_*. Registered in HYPOTHESES.md (Run 69) before any run.
Usage, from sports/<sport>: python -I research/code/run69/xo.py <nhl|nba>. Stored data only; loaders from run31."""
import bisect, collections, datetime, math, os, random, statistics as S, sys
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
FWD = "2026-12-30"; DRIFT = .12; STILL = .04; EDGE = .02
EXCH = ("novig", "prophetx"); SOFT = ("draftkings", "fanduel", "betmgm", "espnbet", "betrivers", "betonlineag")
if SPORT == "nhl":
    import trend_n31_nhl as t
    MARKETS, MINB, GAP = ("shots",), 3, (0, 24 * 60)
    pairs, fo, grade, dec = t.pairs, t.fair, t.grade, t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah, odds
    MARKETS, MINB, GAP = ("points", "rebounds", "assists", "threes"), 2, (10, 8 * 60)
    box = ah._load_box(); fo = ah._fo
    def pairs(m): return odds.pairs((m or {}).get("outcomes"))
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)


def iso(x): return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
def logit(p): return math.log(p / (1 - p))
def expit(x): return 1 / (1 + math.exp(-x))
def sgn(x): return 1 if x > 0 else -1


def view(f, m):
    """(Hard Rock pairs, book -> pid -> {line: logit no-vig over}), other books' quotes under 60 min old"""
    out = {}
    for b, v in (f.get("others") or {}).items():
        u = (v.get(m) or {}).get("last_update")
        if u and (iso(f["at"]) - iso(u)).total_seconds() < 3600:
            d = out[b] = collections.defaultdict(dict)
            for (pid, line), q in pairs(v[m]).items():
                p = fo(q)
                if p is not None and 0 < p < 1: d[pid][line] = logit(p)
    return pairs((f.get("markets") or {}).get(m)), out


def move(x, y, b, pid, ladder=False):
    """median logit change over the lines one book has at both reads"""
    a, c = x.get(b, {}).get(pid, {}), y.get(b, {}).get(pid, {}); lim = logit(.85)
    d = [c[l] - a[l] for l in a if l in c and (not ladder or (abs(a[l]) <= lim and abs(c[l]) <= lim))]
    return S.median(d) if d else None


def at_line(lad, line):
    if line in lad: return lad[line]
    ls = sorted(lad); i = bisect.bisect(ls, line)
    if i in (0, len(ls)) or line - ls[i - 1] > 1 or ls[i] - line > 1: return None
    w = (line - ls[i - 1]) / (ls[i] - ls[i - 1]); return lad[ls[i - 1]] * (1 - w) + lad[ls[i]] * w


def on_line(bk, pid, line): return {b: q[pid][line] for b, q in bk.items() if line in q.get(pid, {})}


def un(e, side=None):
    p, r = e["both"][side or e["side"]]; return dec(p) - 1 if r == "W" else -1.0 if r == "L" else 0.0
def ci(g):
    by = collections.defaultdict(list)
    for e in g: by[e["day"], e["gid"]].append(un(e))
    v = [(sum(x), len(x)) for x in by.values()]; r = random.Random(7); o = []
    for _ in range(3000):
        s = r.choices(v, k=len(v)); o.append(100 * sum(a for a, _ in s) / sum(n for _, n in s))
    o.sort(); return o[150], o[2849]
def rep(tag, es):
    g = [e for e in es if e["both"][e["side"]][1] in ("W", "L")]
    if not g: return "%-30s bets %d graded 0" % (tag, len(es))
    w = sum(un(e) > 0 for e in g); u = sum(map(un, g)); r = random.Random(11); c = [e["clv"] for e in es if e["clv"] is not None]
    two = [e for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))]; base = sum(map(un, two))
    sh = [sum(un(e, r.choice(("over", "under"))) for e in two) for _ in range(1000)]
    return "%-30s n %d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f, %+.1f] CLV %s | nights %d overs %d | placebo >= real %.1f%%" % (
        (tag, len(g), w, len(g) - w, u, 100 * u / len(g)) + ci(g) + ("%+.1f%% (n %d)" % (100 * S.mean(c), len(c)) if c else "n/a",
         len({e["day"] for e in g}), sum(e["side"] == "over" for e in g), sum(x >= base for x in sh) / 10))


R = collections.defaultdict(list); lead = []; cnt = collections.Counter(); days = t.load_days()
for day, byg in sorted(days.items()):
    seen = set()
    for gid, fs in byg.items():
        for m in MARKETS:
            V = [view(f, m) for f in fs]
            for i in range(1, len(fs)):
                mins = (iso(fs[i]["at"]) - iso(fs[i - 1]["at"])).total_seconds() / 60
                if not GAP[0] <= mins <= GAP[1]: continue
                (hx, bx), (hy, by), last = V[i - 1], V[i], V[-1][1] if i < len(fs) - 1 else {}
                best = {}
                for k, q in hy.items():
                    p = fo(q)
                    if p is not None and (k[0] not in best or abs(p - .5) < best[k[0]][0]): best[k[0]] = (abs(p - .5), k)
                for _, (pid, line) in best.values():
                    h, h0 = hy[pid, line], hx.get((pid, line)); cnt["hr rows"] += 1
                    ex = [d for d in (move(bx, by, b, pid, True) for b in EXCH) if d is not None]
                    so = [d for d in (move(bx, by, b, pid) for b in SOFT) if d is not None]
                    dr = S.mean(ex) if ex and len({d > 0 for d in ex}) == 1 else 0.0
                    trig = abs(dr) >= DRIFT and len(so) >= 2 and S.median(so) * sgn(dr) < STILL
                    cnt["exchange drift"] += abs(dr) >= DRIFT; cnt["and books still"] += trig
                    if trig and last:
                        ls = [d for d in (move(by, last, b, pid) for b in SOFT) if d is not None]
                        if len(ls) >= 2: lead.append((S.median(ls) * sgn(dr), abs(dr)))
                    if fo(h0) is None: continue
                    same = h0["over"] == h["over"] and h0["under"] == h["under"]; tags = []; both = clvs = None
                    def ev(l, s): return expit(l if s == "over" else -l) * dec(h[s]) - 1
                    if trig and same:
                        s = "over" if dr > 0 else "under"; o = "under" if dr > 0 else "over"
                        tags += [("exchange_first_follow", s), ("exchange_first_fade", o)]
                        xf = [z for z in (at_line(by[b][pid], line) for b in EXCH if pid in by.get(b, {})) if z is not None]
                        if xf and ev(S.mean(xf), s) >= 0: tags.append(("exchange_first_value", s))
                    n0, n1 = on_line(bx, pid, line), on_line(by, pid, line)
                    if len(n0) >= MINB and len(n1) >= MINB:
                        m0, m1 = S.median(n0.values()), S.median(n1.values())
                        ok = [s for s in ("over", "under") if -200 <= h[s] <= 200]
                        s = max(ok, key=lambda z: ev(m1, z)) if ok else None
                        if s and ev(m1, s) >= EDGE and expit(m0 if s == "over" else -m0) * dec(h0[s]) - 1 < EDGE:
                            tags.append(("gap_opened_by_market" if same else "gap_opened_by_hard_rock" if abs(m1 - m0) < STILL
                                         else "gap_opened_by_both", s))
                    nl = on_line(last, pid, line); lm = S.median(nl.values()) if len(nl) >= 2 else None
                    for tag, s in tags:
                        if (tag, gid, pid, m) in seen or not -200 <= h[s] <= 200: continue
                        seen.add((tag, gid, pid, m))
                        both = both or {z: (h[z], grade(gid, pid, m, line, z)) for z in ("over", "under")}
                        R[tag].append(dict(day=day, gid=gid, m=m, side=s, both=both, clv=None if lm is None else ev(lm, s)))
out = ["%s odds nights %d, last %s, forward from %s, %s" % (SPORT, len(days), max(days), FWD, dict(cnt))]
if lead: out.append("exchange_lead_check: rows %d, mean drift %.3f, sportsbooks then move %+.3f toward it (%.0f%% of the drift), toward in %.0f%%, against in %.0f%%" % (
    len(lead), S.mean(b for _, b in lead), S.mean(a for a, _ in lead), 100 * sum(a for a, _ in lead) / sum(b for _, b in lead),
    100 * S.mean(a > .005 for a, _ in lead), 100 * S.mean(a < -.005 for a, _ in lead)))
for tag in ("exchange_first_follow", "exchange_first_value", "exchange_first_fade", "gap_opened_by_market", "gap_opened_by_hard_rock", "gap_opened_by_both"):
    disc = [e for e in R[tag] if e["day"] < FWD]
    out += [rep(tag + " disc", disc), rep(tag + " fwd", [e for e in R[tag] if e["day"] >= FWD])]
    out += ["   " + rep(s, [e for e in disc if e["side"] == s]) for s in ("over", "under")]
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in disc if e["m"] == m]) for m in MARKETS]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "xo_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
