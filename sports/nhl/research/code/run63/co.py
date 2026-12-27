"""Run 63: prior_game_carryover_* and (NBA) dense_read_pinnacle_lag. Registered in HYPOTHESES.md (Run 63) before any run.
Usage, from sports/<sport>: python -I research/code/run63/co.py <nhl|nba>. Stored data only; loaders from run31, reporting from run62."""
import collections, datetime, os, random, statistics as S, sys
SPORT = sys.argv[1]; sys.argv = [sys.argv[0], "."]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "run31")); sys.path.insert(0, os.path.join(HERE, ".."))
FWD = "2026-12-27"; MOVE = .02; MAX_DAYS = 14; MAX_GAP_MIN = 130; EPS = 1e-9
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


def snap(f, m):
    """Hard Rock main lines at a read: (pid, line) -> (price pair, median no-vig over of >= 3 fresh other books, or None)"""
    H = pairs((f.get("markets") or {}).get(m)); bk = {b: q for b, q in books(f, m).items() if fresh(f, b, m)}; out = {}
    for k in mains(H).items():
        ps = [p for q in bk.values() for p in [fo(q.get(k))] if p is not None]
        out[k] = (H[k], S.median(ps) if len(ps) >= 3 else None)
    return out
def row(day, gid, k, m, side, h, last, only=None):
    both = {x: (h[x], grade(gid, k[0], m, k[1], x)) for x in ("over", "under")}
    c = close(last, k, m, side) if only is None else close({m: {b: q for b, q in last.get(m, {}).items() if b == only}}, k, m, side)
    return dict(day=day, gid=gid, m=m, side=side, price=h[side], res=both[side][1], both=both, close=c,
                close_x=close(last, k, m, side, ("novig", "prophetx") if only is None else (only,)))
def px2(h): return h["over"], h["under"]  # NBA quotes also carry per-game deep links, so never compare whole dicts
def ev(p, side, h): return (p if side == "over" else 1 - p) * dec(h[side]) - 1


R = collections.defaultdict(list); days = t.load_days(); prev = {}; funnel = collections.Counter(); curve = collections.Counter()
then, now_ = collections.defaultdict(list), collections.defaultdict(list)
for day, byg in sorted(days.items()):
    D = datetime.date.fromisoformat(day); today = {}
    for gid, fs in byg.items():
        rd = {f.get(KEY): f for f in fs}; seen = set()
        for f in fs:
            for m in MARKETS:
                H = pairs((f.get("markets") or {}).get(m))
                if not H: continue
                use = rd.get(f.get(KEY)) is f and f.get(KEY) in ("A", "B", "C"); sn = snap(f, m); late = [x for x in fs if x["at"] > f["at"]]
                last = {m: books(late[-1], m)} if late else {}
                for k, (h, p) in sn.items():
                    today[k[0], m] = (D, k, h, p)
                    q = prev.get((k[0], m))
                    if not use or q is None or p is None or not 1 <= (D - q[0]).days <= MAX_DAYS: continue
                    funnel["prop-reads with a previous game"] += 1
                    if q[1] != k or q[3] is None: continue
                    funnel["same line, market priced both times"] += 1
                    same = px2(q[2]) == px2(h); then[k[1], m].append(px2(q[2])); now_[k[1], m].append(px2(h)); funnel["Hard Rock prices identical"] += same; d = p - q[3]
                    if abs(d) < MOVE - EPS: continue
                    funnel["market moved 2+ pts, HR " + ("identical" if same else "repriced")] += 1
                    s = "over" if d > 0 else "under"
                    if not -200 <= h[s] <= 200: continue
                    tags = (["prior_game_carryover_blind"] if same else []) + (
                        ["prior_game_carryover_value" if same else "prior_game_repriced_value"] if ev(p, s, h) >= 0 else [])
                    for tag in tags:
                        if (tag, k[0], m) in seen: continue
                        seen.add((tag, k[0], m)); R[tag].append(row(day, gid, k, m, s, h, last))
        if SPORT == "nba":
            grid = sorted(rd.values(), key=lambda f: f["at"]); got = set()
            for i in range(len(grid) - 1):
                X, Y = grid[i], grid[i + 1]
                if not (X[KEY].startswith("X") or Y[KEY].startswith("X")) or (iso(Y["at"]) - iso(X["at"])).total_seconds() > MAX_GAP_MIN * 60: continue
                for m in MARKETS:
                    hx, hy = (pairs((f.get("markets") or {}).get(m)) for f in (X, Y))
                    if not hy or not hx: continue
                    px, py = books(X, m).get("pinnacle", {}), books(Y, m).get("pinnacle", {}); mx, my = mains(hx), mains(hy)
                    last = {m: books(grid[-1], m)} if i + 2 < len(grid) else {}
                    for k in my.items():
                        a, b = fo(px.get(k)), fo(py.get(k))
                        if mx.get(k[0]) != k[1] or a is None or b is None or abs(b - a) < MOVE - EPS or not (fresh(X, "pinnacle", m) and fresh(Y, "pinnacle", m)): continue
                        curve["all Pinnacle moves"] += 1; h = hy[k]
                        if px2(hx[k]) != px2(h): curve["HR price already changed in the same interval"] += 1; continue
                        curve["HR still"] += 1; s = "over" if b > a else "under"; now = fo(h)
                        for tag, f in (("next", grid[i + 2] if i + 2 < len(grid) else None), ("last", grid[-1] if i + 2 < len(grid) else None)):
                            z = fo(pairs((f.get("markets") or {}).get(m)).get(k)) if f else None
                            if z is None or now is None: continue
                            curve[tag + " read, same line"] += 1; g = (z - now) * (1 if s == "over" else -1)
                            curve[tag + " read, HR followed"] += g > EPS; curve[tag + " read, HR went the other way"] += g < -EPS
                        if not -200 <= h[s] <= 200: continue
                        for tag in ["dense_read_pinnacle_lag_blind"] + (["dense_read_pinnacle_lag"] if ev(b, s, h) >= 0 else []):
                            if (tag, k[0], m) in got: continue
                            got.add((tag, k[0], m)); R[tag].append(row(day, gid, k, m, s, h, last, "pinnacle"))
    prev.update(today)
out = ["%s odds nights %d, last %s, forward from %s" % (SPORT, len(days), max(days), FWD), "carryover funnel: %s" % dict(funnel)]
hit = 0.0
for g in then:  # chance that two unrelated quotes on the same market and line carry the same price pair
    a, b = collections.Counter(then[g]), collections.Counter(now_[g]); hit += sum(a[x] * b[x] for x in a) / len(then[g])
out.append("identical prices expected by coincidence alone: %.0f, seen %d" % (hit, funnel["Hard Rock prices identical"]))
if curve: out.append("dense_lag_curve: %s" % dict(curve))
out.append("(dense rules: CLV = Pinnacle at the last later read; 'ex-exch' column = median of the other books without Pinnacle)")
for tag in sorted(R):
    for name, es in (("disc", [e for e in R[tag] if e["day"] < FWD]), ("fwd", [e for e in R[tag] if e["day"] >= FWD])):
        out.append(rep(tag + " " + name, es))
    if len(MARKETS) > 1: out += ["   " + rep(m, [e for e in R[tag] if e["m"] == m and e["day"] < FWD]) for m in MARKETS]
txt = "\n".join(out); print(txt)
open(os.path.join(HERE, "co_results_%s.txt" % SPORT), "w", newline="\n").write(txt + "\n")
