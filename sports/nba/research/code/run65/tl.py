"""Run 65: translated_gap / translated_rest. Registered in HYPOTHESES.md (Run 65) before any run.
Usage, from sports/<sport>: python -I research/code/run65/tl.py <nhl|nba>. Stored data only; loaders from run31, reporting from run64."""
import collections, datetime, math, os, random, statistics as S, sys
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "run31"), os.path.join(HERE, "..")]
FWD = "2026-12-28"; EXCH = ("novig", "prophetx"); MIN_ROWS = 50
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY, MARKETS = "pull", ("shots",)
    pairs, fo, grade, dec = t.pairs, t.fair, t.grade, t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah, odds
    KEY, MARKETS = "read", ("points", "rebounds", "assists", "threes")
    box = ah._load_box(); fo = ah._fo
    def pairs(m): return odds.pairs((m or {}).get("outcomes"))
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)


def iso(x): return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
def logit(p): return math.log(p / (1 - p))
def expit(x): return 1 / (1 + math.exp(-x))
def books(f, m):
    """book -> {(pid, line): no-vig over}, quotes under 60 min old"""
    out = {}
    for b, v in (f.get("others") or {}).items():
        u = (v.get(m) or {}).get("last_update")
        if u and (iso(f["at"]) - iso(u)).total_seconds() < 3600:
            out[b] = {k: p for k, q in pairs(v[m]).items() for p in [fo(q)] if p is not None}
    return out
def shifts(bk):
    """(lower line, logit drop to the next line) from each exchange ladder"""
    for b in EXCH:
        for (pid, line), p in bk.get(b, {}).items():
            q = bk[b].get((pid, line + 1))
            if q is not None and .15 <= p <= .85 and .15 <= q <= .85: yield line, logit(p) - logit(q)
def at_line(bk, k, sh):
    """(no-vig overs at Hard Rock's line, number moved from a line exactly 1.0 away)"""
    (pid, line), ps, moved = k, [], 0
    for q in bk.values():
        if k in q: ps.append(q[k]); continue
        c = [expit(logit(q[pid, l]) + d) for l, d in ((line - 1, -sh.get(line - 1, math.nan)), (line + 1, sh.get(line, math.nan)))
             if (pid, l) in q and 0 < q[pid, l] < 1 and not math.isnan(d)]
        if c: ps.append(S.mean(c)); moved += 1
    return ps, moved


def un(e, side=None):
    r = e["both"][side or e["side"]][1]; p = e["both"][side or e["side"]][0]
    return dec(p) - 1 if r == "W" else -1.0 if r == "L" else 0.0
def ci(g):
    by = collections.defaultdict(list)
    for e in g: by[e["day"], e["gid"]].append(un(e))
    v = [(sum(x), len(x)) for x in by.values()]; r = random.Random(7); o = []
    for _ in range(3000):
        s = r.choices(v, k=len(v)); o.append(100 * sum(a for a, _ in s) / sum(n for _, n in s))
    o.sort(); return o[150], o[2849]
def rep(tag, es):
    g = [e for e in es if e["both"][e["side"]][1] in "WL"]
    if not g: return "%-30s bets %d graded 0" % (tag, len(es))
    w = sum(un(e) > 0 for e in g); u = sum(map(un, g)); r = random.Random(11)
    c = [e["close"] * dec(e["both"][e["side"]][0]) - 1 for e in es if e["close"] is not None]
    two = [e for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))]
    base = sum(map(un, two)); sh = [sum(un(e, r.choice(("over", "under"))) for e in two) for _ in range(1000)]
    return "%-30s n %d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f, %+.1f] CLV %s | mean EV %+.1f%% | overs %d | placebo >= real %.1f%%" % (
        (tag, len(g), w, len(g) - w, u, 100 * u / len(g)) + ci(g) + ("%+.1f%% (n %d)" % (100 * S.mean(c), len(c)) if c else "n/a",
        100 * S.mean(e["ev"] for e in g), sum(e["side"] == "over" for e in g), sum(x >= base for x in sh) / 10))


R = collections.defaultdict(list); hist = collections.defaultdict(list); days = t.load_days(); funnel = collections.Counter()
for day, byg in sorted(days.items()):
    sh = {m: {l: S.median(v) for (mm, l), v in hist.items() if mm == m and len(v) >= MIN_ROWS} for m in MARKETS}; today = []
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}; seen = set()
        for f in fs:
            if f.get(KEY) not in ("A", "B", "C") or rd[f[KEY]] is not f: continue
            late = [x for x in fs if x["at"] > f["at"]]
            for m in MARKETS:
                bk = books(f, m); today += [((m, l), d) for l, d in shifts(bk)]
                H = pairs((f.get("markets") or {}).get(m)); best = {}
                for k, q in H.items():
                    p = fo(q)
                    if p is not None and (k[0] not in best or abs(p - .5) < best[k[0]][0]): best[k[0]] = (abs(p - .5), k)
                lb = books(late[-1], m) if late else {}
                for _, k in best.values():
                    ps, moved = at_line(bk, k, sh[m]); funnel["hr main lines"] += 1
                    if len(ps) < 4 or not moved or len(ps) - moved >= 3: continue
                    funnel["rows"] += 1; h = H[k]; fp = S.median(ps)
                    ok = [(( fp if s == "over" else 1 - fp) * dec(h[s]) - 1, s) for s in ("over", "under") if -200 <= h[s] <= 200]
                    if not ok: continue
                    ev, side = max(ok); tag = "translated_gap" if ev >= .02 else "translated_rest"
                    if (tag, k[0], m) in seen: continue
                    seen.add((tag, k[0], m)); cl, _ = at_line(lb, k, sh[m])
                    c = S.median(cl) if len(cl) >= 3 else None
                    ex = [q[k] for q in lb.values() if k in q]; cx = S.median(ex) if ex else None
                    R[tag].append(dict(day=day, gid=gid, pid=k[0], line=k[1], read=f[KEY], at=f["at"], exact=len(ps) - moved,
                                       close_exact=cx if cx is None or side == "over" else 1 - cx, m=m, side=side, ev=ev, close=c if c is None or side == "over" else 1 - c,
                                       both={s: (h[s], grade(gid, k[0], m, k[1], s)) for s in ("over", "under")}))
    for k, d in today: hist[k].append(d)
out = ["%s odds nights %d, last %s, forward from %s" % (SPORT, len(days), max(days), FWD), "funnel: %s" % dict(funnel),
       "shifts (logit per 1.0): " + ", ".join("%s %.1f %.2f (%d)" % (m, l, S.median(v), len(v)) for (m, l), v in sorted(hist.items()) if len(v) >= MIN_ROWS)]
for tag in ("translated_gap", "translated_rest"):
    disc = [e for e in R[tag] if e["day"] < FWD]
    out += [rep(tag + " disc", disc), rep(tag + " fwd", [e for e in R[tag] if e["day"] >= FWD])]
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in disc if e["m"] == m]) for m in MARKETS]
    out += ["   " + rep(s, [e for e in disc if e["side"] == s]) for s in ("over", "under")]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "tl_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
