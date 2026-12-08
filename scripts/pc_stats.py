"""pc_stats.py: the statistics both sports share (DS spec P1, docs/data-science/formula-registry.md).

Pure functions, no I/O: the leash CUSUM (F-LEASH-1), the ROI confidence range and plain labels (F-ROI-CI), the closing-line
value definitions (F-CLV-1..3) and the Lab fast-gate threshold (F-GATE-1). The sport scripts and scripts/lab_retire.py import
this one file so the page, the leash and the Lab can never disagree on a number.
"""
import math
import statistics

NORMAL = statistics.NormalDist()

# ---- F-LEASH-1: price-aware Page CUSUM -------------------------------------------------------------------------------
P_CLAMP = 1e-6


def cusum_llr(dec, win, r0, r1):
    """Log-likelihood ratio of one graded single, H1 (ROI r1) against H0 (ROI r0), at decimal price `dec`."""
    w0 = min(max((1 + r0) / dec, P_CLAMP), 1 - P_CLAMP)
    w1 = min(max((1 + r1) / dec, P_CLAMP), 1 - P_CLAMP)
    return math.log(w1 / w0) if win else math.log((1 - w1) / (1 - w0))


def cusum_path(bets, r0, r1):
    """bets: [(decimal, won)] in grade order -> the CUSUM S after each bet (never below 0)."""
    s, out = 0.0, []
    for dec, win in bets:
        s = max(0.0, s + cusum_llr(dec, win, r0, r1))
        out.append(s)
    return out


def clv_warn_path(xs, baseline, sigma, k_c):
    """F-LEASH-2: C_i = max(0, C_{i-1} + (baseline - x_i)/sigma - k_c) over the closing-line values x_i in grade order."""
    c, out = 0.0, []
    for x in xs:
        c = max(0.0, c + (baseline - x) / sigma - k_c)
        out.append(c)
    return out


# ---- F-ROI-CI: confidence range on ROI -------------------------------------------------------------------------------
MIN_N_SHOWN = 30
Z95, Z80 = 1.959964, 1.281552
Z_CRIT_MIN_N = 100          # at or above this many bets the normal quantile is used, below it Student t
MIN_CLUSTERS = 5            # fewer nights than this: the cluster error is not trusted, the iid error is used
WIDE_SE = 0.08              # a half-width above 16 pts is shown as "about"

LABELS = {
    "too_few": "Too early to tell",
    "beating_breakeven": "Beating break-even",
    "losing": "Losing",
    "leaning_up": "Leaning winner, not proven",
    "leaning_down": "Leaning loser, not proven",
    "too_early": "Too early to tell",
}


def t_quantile(p, df):
    """Student t quantile (Cornish-Fisher series in 1/df; error under 1e-3 for df >= 29, which the page's n >= 30 floor guarantees)."""
    z = NORMAL.inv_cdf(p)
    z3, z5, z7 = z ** 3, z ** 5, z ** 7
    return (z + (z3 + z) / (4 * df) + (5 * z5 + 16 * z3 + 3 * z) / (96 * df ** 2)
            + (3 * z7 + 19 * z5 + 17 * z3 - 15 * z) / (384 * df ** 3))


def crit(level, n):
    """Two-sided critical value for the 95% or 80% range on n bets."""
    p = 0.975 if level == 95 else 0.90
    return NORMAL.inv_cdf(p) if n >= Z_CRIT_MIN_N else t_quantile(p, n - 1)


def wilson(wins, n, z=Z95):
    if n <= 0:
        return None, None
    p = wins / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def _round_half_away(x):
    return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)


def pct_text(x):
    v = _round_half_away(100 * x)
    return "%+d%%" % v if v else "0%"


def units_text(x):
    v = _round_half_away(x)
    return "%+du" % v if v else "0u"


def label_for(n, lo95, hi95, lo80, hi80, beating_min_n=MIN_N_SHOWN):
    """Plain-word verdict. A "Beating break-even" claim needs `beating_min_n` bets; n under the page floor is never labelled."""
    if n < MIN_N_SHOWN:
        return "too_few"
    if lo95 > 0 and n >= beating_min_n:
        return "beating_breakeven"
    if hi95 < 0:
        return "losing"
    if lo80 > 0:
        return "leaning_up"
    if hi80 < 0:
        return "leaning_down"
    return "too_early"


def roi_interval(bets, beating_min_n=MIN_N_SHOWN):
    """bets: [(units, slate, won)] of graded W/L singles, stake 1. -> the `ci` block of record.json (DS spec 5.4).
    se = max(iid, night-cluster CR1); a bet order inside a night never matters."""
    n = len(bets)
    out = {"n": n, "min_n": MIN_N_SHOWN, "shown": n >= MIN_N_SHOWN, "roi": None, "roi_text": None, "range_text": None,
           "units_range_text": None, "label_key": "too_few", "label_text": LABELS["too_few"],
           "method": "roi=mean(units); se=max(iid, night-cluster CR1); z for n>=100 else t(n-1)"}
    if n < 2:
        return out
    us = [b[0] for b in bets]
    mean = sum(us) / n
    se_iid = statistics.stdev(us) / math.sqrt(n)
    by_night = {}
    for u, slate, _ in bets:
        by_night[slate] = by_night.get(slate, 0.0) + (u - mean)
    g = len(by_night)
    se_cluster = (math.sqrt(g / (g - 1) * sum(v * v for v in by_night.values())) / n) if g >= MIN_CLUSTERS else se_iid
    se = max(se_iid, se_cluster)
    c95, c80 = crit(95, n), crit(80, n)
    lo95, hi95, lo80, hi80 = mean - c95 * se, mean + c95 * se, mean - c80 * se, mean + c80 * se
    wins = sum(1 for b in bets if b[2])
    wlo, whi = wilson(wins, n)
    key = label_for(n, lo95, hi95, lo80, hi80, beating_min_n)
    out.update({"roi": round(mean, 6), "se": round(se, 6), "se_iid": round(se_iid, 6), "se_cluster": round(se_cluster, 6),
                "clusters": g, "crit": round(c95, 4), "lo95": round(lo95, 6), "hi95": round(hi95, 6),
                "lo80": round(lo80, 6), "hi80": round(hi80, 6),
                "hit_wilson_lo95": round(wlo, 4), "hit_wilson_hi95": round(whi, 4),
                "label_key": key, "label_text": LABELS[key]})
    if out["shown"]:
        about = "about " if se > WIDE_SE else ""
        out.update({"roi_text": pct_text(mean), "range_text": "%s%s to %s" % (about, pct_text(lo95), pct_text(hi95)),
                    "units_range_text": "%s to %s" % (units_text(lo95 * n), units_text(hi95 * n))})
    return out


def ci_bets(entries, night_of):
    """Record entries -> [(units, slate, won)] for the graded W/L ones. night_of: {entry id: slate}."""
    return [(e["units"], night_of[e["id"]], e["result"] == "W") for e in entries
            if e["result"] in ("W", "L") and e["units"] is not None and e["id"] in night_of]


# ---- F-CLV-1..3: closing-line value ----------------------------------------------------------------------------------
CLV_MIN_SHOWN = 30
CLV_MIN_COVER = 0.5
CONSENSUS_MIN_BOOKS = 3


def dec(american):
    return 1 + american / 100.0 if american > 0 else 1 + 100.0 / -american


def imp(american):
    return 1.0 / dec(american)


def devig_proportional(a, b):
    """Fair chance of side a from both American prices (multiplicative de-vig)."""
    ia, ib = imp(a), imp(b)
    return ia / (ia + ib)


def devig_power(a, b):
    """Fair chance of side a, power method: the k that makes imp(a)^k + imp(b)^k = 1."""
    ia, ib = imp(a), imp(b)
    lo, hi = 0.5, 4.0
    for _ in range(60):
        k = (lo + hi) / 2
        if ia ** k + ib ** k > 1:
            lo = k
        else:
            hi = k
    return ia ** ((lo + hi) / 2)


def clv_hr_move(posted, hr_close):
    """F-CLV-1: Hard Rock's own price shortening after we bet is positive (imp(close) - imp(posted))."""
    return None if hr_close is None else imp(hr_close) - imp(posted)


def clv_ev_pin(posted, f_close):
    """F-CLV-2: EV per 1u staked against the de-vigged close: f_close x decimal(posted) - 1."""
    return None if f_close is None else f_close * dec(posted) - 1.0


def fair_close(pin_pair, others_pairs):
    """-> (fair chance of our side, source). pin_pair / each of others_pairs is (our side price, other side price) or None.
    Pinnacle first; else the median over >= 3 other books (consensus); else (None, None): no CLV, never a guess."""
    if pin_pair:
        return devig_proportional(*pin_pair), "pinnacle"
    pairs = [p for p in others_pairs if p]
    if len(pairs) >= CONSENSUS_MIN_BOOKS:
        return statistics.median(devig_proportional(*p) for p in pairs), "consensus"
    return None, None


def clv_summary(rows):
    """rows: clv rows of one set of bets (data/clv). -> the `clv` block of record.json. Shown only with >= 30 closes and >= 50% coverage."""
    total = len(rows)
    ok = [r for r in rows if r.get("status") == "ok"]
    pin = [r["clv_ev_pin"] for r in ok if r.get("clv_ev_pin") is not None]
    hr = [r["clv_hr_move"] for r in ok if r.get("clv_hr_move") is not None]
    cover = len(ok) / total if total else 0.0
    out = {"n": len(ok), "bets": total, "coverage": round(cover, 4), "hr_move_mean": None, "hr_beat_share": None,
           "pin_mean": None, "pin_lo95": None, "pin_hi95": None, "src_mix": {}, "text": None, "shown": False,
           "status_counts": {}}
    for r in rows:
        out["status_counts"][r.get("status")] = out["status_counts"].get(r.get("status"), 0) + 1
    for r in ok:
        out["src_mix"][r.get("close_src")] = out["src_mix"].get(r.get("close_src"), 0) + 1
    if hr:
        out["hr_move_mean"] = round(sum(hr) / len(hr), 4)
        out["hr_beat_share"] = round(sum(1 for x in hr if x > 0) / len(hr), 4)
    if len(pin) >= 2:
        m, se = statistics.mean(pin), statistics.stdev(pin) / math.sqrt(len(pin))
        out.update(pin_mean=round(m, 4), pin_lo95=round(m - 1.96 * se, 4), pin_hi95=round(m + 1.96 * se, 4))
    out["shown"] = len(ok) >= CLV_MIN_SHOWN and cover >= CLV_MIN_COVER and out["hr_beat_share"] is not None
    if out["shown"]:
        out["text"] = "Beat Hard Rock's close on %d%% of %d bets" % (_round_half_away(100 * out["hr_beat_share"]), len(hr))
    return out


def clv_rows_for(entries, clv_rows):
    """The clv row of each graded W/L entry; a pick with none (shown before closes were read) counts as a missing close."""
    return [clv_rows.get(e["id"]) or {"status": "no_close_missing"} for e in entries if e["result"] in ("W", "L")]


# ---- F-GATE-1: Lab promotion gate (joint proposal, Matt 2026-12-07 "approve as proposed") --------------------------------
def last_look(k, gate):
    """The most recent scheduled look at or below k, or None before the first: every `fast_looks.step` bets from `from` to `to`,
    then every `slow_looks.step` from `slow_looks.from`."""
    fast, slow = gate["fast_looks"], gate["slow_looks"]
    if k < fast["from"]:
        return None
    if k >= slow["from"]:
        return slow["from"] + ((k - slow["from"]) // slow["step"]) * slow["step"]
    return fast["from"] + (min(k, fast["to"]) - fast["from"]) // fast["step"] * fast["step"]


def z_units(units, var0):
    """z = units / sqrt(sum of (decimal - 1)): the one-sided test of ROI > 0 for singles priced at break-even (stake 1)."""
    return units / math.sqrt(var0) if var0 > 0 else 0.0


def night_z(night_units):
    """t of the per-night unit totals against zero: the sanity check that one night does not carry a track.
    night_units: units per night. Fewer than 2 nights, or no spread, cannot be judged -> None."""
    n = len(night_units)
    if n < 2:
        return None
    mean = sum(night_units) / n
    sd = statistics.stdev(night_units)
    return mean / (sd / math.sqrt(n)) if sd > 0 else None
