"""Run 64: gap_prop / gap_power / gap_prop_only. Registered in HYPOTHESES.md (Run 64) before any run.
Usage, from sports/<sport>: python -I research/code/run64/co.py <nhl|nba>. Stored data only; loaders from run31, reporting from run62."""
import collections, datetime, os, random, statistics as S, sys
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-28"; MOVE = .02; MAX_DAYS = 14; MAX_GAP_MIN = 130; EPS = 1e-9
if SPORT == "nhl":
    import trend_n31_nhl as t
    KEY, MARKETS = "pull", ("shots",)
    pairs, fo, grade, dec = (lambda m: t.pairs(m)), t.fair, t.grade, t.dec
else:
    import trend_n31 as t, auto_hypothesis as ah, odds
    KEY, MARKETS = "read", ("points", "rebounds", "assists", "threes")
    box = ah._load_box(); fo = ah._fo
    def pairs(m): return odds.pairs((m or {}).get("outcomes"))
    def grade(gid, pid, m, line, side): return ah._grade(box, gid, pid, m, line, side)
    def dec(a): return 1.0 + (100.0 / -a if a < 0 else a / 100.0)


def iso(x): return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
def fresh(f, b, m):
    u = f["others"][b][m].get("last_update")
    return bool(u) and (iso(f["at"]) - iso(u)).total_seconds() < 3600
def books(f, m): return {b: pairs(v[m]) for b, v in (f.get("others") or {}).items() if v.get(m)}
def mains(q):
    """player -> two-sided line whose no-vig over is closest to .5"""
    best = {}
    for (pid, line), x in q.items():
        p = fo(x)
        if p is not None and (pid not in best or abs(p - .5) < best[pid][0]): best[pid] = (abs(p - .5), line)
    return {k: v[1] for k, v in best.items()}
def close(last, k, m, side, skip=()):
    ps = [p for b, q in last.get(m, {}).items() if b not in skip for p in [fo(q.get(k))] if p is not None]
    if not ps: return None
    p = S.median(ps); return p if side == "over" else 1 - p


def un(e, side=None):
    r = e["res"] if side is None else e["both"][side][1]; p = e["price"] if side is None else e["both"][side][0]
    return dec(p) - 1 if r == "W" else -1.0 if r == "L" else 0.0
def ci(g):
    by = collections.defaultdict(list)
    for e in g: by[e["day"], e["gid"]].append(un(e))
    v = [(sum(x), len(x)) for x in by.values()]; r = random.Random(7); o = []
    for _ in range(3000):
        s = r.choices(v, k=len(v)); o.append(100 * sum(a for a, _ in s) / sum(n for _, n in s))
    o.sort(); return o[150], o[2849]
def rep(tag, es):
    g = [e for e in es if e["res"] in "WL"]
    if not g: return "%-34s bets %d graded 0" % (tag, len(es))
    w = sum(e["res"] == "W" for e in g); u = sum(map(un, g)); roi = 100 * u / len(g); r = random.Random(11)
    def clv(k):
        c = [e[k] * dec(e["price"]) - 1 for e in es if e[k] is not None]
        return "%+.1f%% (n %d)" % (100 * sum(c) / len(c), len(c)) if c else "n/a"
    # placebo: random side, both sides must be inside the price band
    two = [(un(e, "over"), un(e, "under")) for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))]
    base = 100 * sum(un(e) for e in g if all(-200 <= e["both"][s][0] <= 200 for s in ("over", "under"))) / max(1, len(two))
    sh = [100 * sum(r.choice(x) for x in two) / len(two) for _ in range(1000)] if two else []
    pl = "%+.1f%%, >= real %.1f%%" % (sum(sh) / 1000, sum(x >= base for x in sh) / 10) if sh else "n/a"
    ov = sum(e["side"] == "over" for e in g)
    return "%-34s n %d %d-%d %+.2fu ROI %+.1f%% CI90 [%+.1f, %+.1f] CLV %s ex-exch %s | overs %d | placebo %s" % (
        (tag, len(g), w, len(g) - w, u, roi) + ci(g) + (clv("close"), clv("close_x"), ov, pl))



def row(day, gid, k, m, side, h, last, only=None):
    both = {x: (h[x], grade(gid, k[0], m, k[1], x)) for x in ("over", "under")}
    c = close(last, k, m, side) if only is None else close({m: {b: q for b, q in last.get(m, {}).items() if b == only}}, k, m, side)
    return dict(day=day, gid=gid, m=m, side=side, price=h[side], res=both[side][1], both=both, close=c,
                close_x=close(last, k, m, side, ("novig", "prophetx") if only is None else (only,)))
def be(a): return (-a) / (-a + 100.0) if a < 0 else 100.0 / (a + 100.0)
def power_fair(q):
    """no-vig over chance by the power method: q_o^k + q_u^k = 1, solved by bisection; None unless the hold is 0-15%"""
    if not q or q.get("over") is None or q.get("under") is None: return None
    o, u = be(q["over"]), be(q["under"])
    if not 0 <= o + u - 1 <= .15: return None
    lo, hi = 1.0, 20.0
    for _ in range(60):
        k = (lo + hi) / 2
        if o ** k + u ** k > 1: lo = k
        else: hi = k
    return o ** lo
def ev(p, side, h): return (p if side == "over" else 1 - p) * dec(h[side]) - 1

R = collections.defaultdict(list); days = t.load_days(); funnel = collections.Counter()
for day, byg in sorted(days.items()):
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}; seen = set()
        for f in fs:
            if rd.get(f.get(KEY)) is not f or f.get(KEY) not in ("B", "C"): continue
            late = [x for x in fs if x["at"] > f["at"]]
            for m in MARKETS:
                H = pairs((f.get("markets") or {}).get(m))
                if not H: continue
                bk = {b: q for b, q in books(f, m).items() if fresh(f, b, m)}; last = {m: books(late[-1], m)} if late else {}
                for k in mains(H).items():
                    qs = [q[k] for q in bk.values() if q.get(k)]
                    pp = [p for q in qs for p in [fo(q)] if p is not None]; pw = [p for q in qs for p in [power_fair(q)] if p is not None]
                    if len(pp) < 3 or len(pw) < 3: continue
                    h = H[k]; fp, fw = S.median(pp), S.median(pw); funnel["base rows"] += 1; got = {}
                    for s in ("over", "under"):
                        if not -200 <= h[s] <= 200: continue
                        a, b = ev(fp, s, h), ev(fw, s, h)
                        if a >= .02: got.setdefault("gap_prop", s)
                        if b >= .02: got.setdefault("gap_power", s)
                        if a >= .02 and b < .02: got.setdefault("gap_prop_only", s)
                    for tag, s in got.items():
                        if (tag, k[0], m) in seen: continue
                        seen.add((tag, k[0], m)); R[tag].append(row(day, gid, k, m, s, h, last))
out = ["%s odds nights %d, last %s, forward from %s" % (SPORT, len(days), max(days), FWD), "funnel: %s" % dict(funnel)]
for tag in ("gap_prop", "gap_power", "gap_prop_only"):
    for name, es in (("disc", [e for e in R[tag] if e["day"] < FWD]), ("fwd", [e for e in R[tag] if e["day"] >= FWD])):
        out.append(rep(tag + " " + name, es))
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in R[tag] if e["m"] == m and e["day"] < FWD]) for m in MARKETS]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "dv_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
