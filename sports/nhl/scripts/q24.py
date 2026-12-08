"""q24.py: the q24 pick rule, "1 PM price" (Lab track q24, live on the probation leash since 2026-12-08).

The rule is the Lab's tested one (research/code/fwd/score_fwd.py Q1b at the A read, scored by research/code/r24/score_q24.py), one read at
a time: on the A read (the first price read of the day), for every Hard Rock shots line and side whose price is no worse than price_gate,
the other books' consensus fair chance for that side is the median of their proportionally de-vigged fair chances (each book fresh,
two-sided, hold 0 to 15%: shadow.other_lines). When Hard Rock's price has EV against that consensus >= min_ev and at least books_min other
books quote the line, it is a pick, graded at the A price. No model, no lineup rule, no cap on plus money.
Every number is config (rules.json ops.q24).
"""
import odds
import paper
import shadow

RULE = "q24"
MARKET = paper.MARKET
SIDES = ("over", "under")
EPS = 1e-12                                   # the Lab's inclusive comparison tolerance


def on(cfg, slate):
    """True when the rule may make new picks: switched on, not suspended by the leash, and the slate is on or after live_from."""
    c = (cfg.get("ops") or {}).get(RULE) or {}
    return bool(c.get("active")) and not c.get("suspended") and slate >= c.get("live_from", "9999")


def signals(fetch, cfg):
    """Every Hard Rock shots side of one A read that passes the rule. -> [{"pid", "line", "side", "price", "name", "team", "fair",
    "ev", "n_books", "link"}], in the order Hard Rock lists its lines. [] for any other read, or one that did not ask the other books."""
    c = cfg["ops"][RULE]
    if fetch.get("pull") not in c["reads"] or "others" not in fetch or not fetch.get("book"):
        return []
    hr = (fetch.get("markets") or {}).get(MARKET)
    if not hr:
        return []
    others = shadow.other_lines(fetch, MARKET, cfg["values"]) or {}
    out = []
    for key, p in shadow.pairs_of(hr).items():
        if p["over"] is None or p["under"] is None:
            continue
        fairs = [odds.fair_two_sided(o, u) for o, u in ((others.get(key) or {}).get("pairs") or {}).values()]
        if len(fairs) < c["books_min"]:
            continue
        consensus = shadow._median(fairs)
        for side in SIDES:
            price = p[side]
            if odds.decimal(price) < odds.decimal(c["price_gate"]) - EPS:
                continue
            fair = paper.side_fair(consensus, side)
            ev = paper.ev(fair, price)
            if ev >= c["min_ev"] - EPS:
                out.append({"pid": key[0], "line": key[1], "side": side, "price": price, "name": p["name"], "team": p["team"],
                            "fair": fair, "ev": ev, "n_books": len(fairs), "link": odds.safe_link(p["links"].get(side))})
    return out
