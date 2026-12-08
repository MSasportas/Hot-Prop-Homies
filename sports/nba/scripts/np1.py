"""np1.py: the NP1 pick rule, "pro books vs casual books" (Lab track NP1, live on the probation leash since 2026-12-08).

The rule is the Lab's tested one, line for line (research/code/np1_np2_np3_discovery.py run_np1), applied to one read at a time:
on a B or C read, the sharp group (Pinnacle, Novig, ProphetX: >= 2 fresh two-sided books, hold 0-15%) and the soft group (DraftKings,
FanDuel, BetMGM, ESPN Bet, BetOnline, BetRivers: >= 3 fresh two-sided books) each get a fair chance for the over. sf = the mean of the
sharp fairs, tf = the median of the soft fairs. When |sf - tf| >= min_split the side is the over if sf > tf, else the under, and the bet
is Hard Rock's price on that side if both of Hard Rock's prices are -200..+200 and the price's EV against sf is >= 0.
Every number is config (rules.json "np1"); nothing here decides what qualifies beyond that block.
"""
import statistics

import common
import odds

RULE = "np1"
OVER, UNDER = "over", "under"


def _fair_over(q, hold_max):
    """De-vigged chance of the over from one book's {over, under} prices; None when a side is missing or the hold is out of range."""
    if not q or not q.get(OVER) or not q.get(UNDER):
        return None
    h = odds.hold(q[OVER], q[UNDER])
    return odds.fair_two_sided(q[OVER], q[UNDER]) if 0 <= h <= hold_max else None


def _group_fairs(fetch, books, market, key, at, cfg):
    """Fair over of every fresh book of the group that quotes (pid, line) two-sided on this market."""
    out = []
    for book in sorted(books):
        mk = ((fetch.get("others") or {}).get(book) or {}).get(market) or {}
        if odds.is_stale(mk.get("last_update"), at, cfg["stale_min"]):
            continue
        fair = _fair_over(odds.pairs(mk.get("outcomes")).get(key), cfg["hold_max"])
        if fair is not None:
            out.append(fair)
    return out


def on(cfg, slate):
    """True when the rule may make new picks: switched on, not suspended by the leash, and the slate is on or after live_from."""
    c = cfg.get(RULE) or {}
    return bool(c.get("active")) and not c.get("suspended") and slate >= c.get("live_from", "9999")


def signals(fetch, markets, cfg):
    """Every Hard Rock side of one B or C read that passes the rule, first per (player, market), in the Lab's order.
    -> [{"pid", "market", "line", "side", "price", "name", "team", "sharp_fair", "soft_fair", "split", "ev", "n_sharp", "n_soft"}].
    Empty for a read of another kind."""
    c = cfg[RULE]
    if fetch["read"] not in c["reads"]:
        return []
    at = common.parse_iso(fetch["at"])
    out, seen = [], set()
    for market in markets:
        hr = odds.pairs(((fetch.get("markets") or {}).get(market) or {}).get("outcomes"))
        for (pid, line), q in hr.items():
            if (pid, market) in seen or not (q.get(OVER) and q.get(UNDER)):
                continue
            if not all(c["price_min"] <= q[s] <= c["price_max"] for s in (OVER, UNDER)):
                continue
            sharp = _group_fairs(fetch, c["sharp_books"], market, (pid, line), at, c)
            if len(sharp) < c["sharp_min"]:
                continue
            soft = _group_fairs(fetch, c["soft_books"], market, (pid, line), at, c)
            if len(soft) < c["soft_min"]:
                continue
            sf, tf = statistics.mean(sharp), statistics.median(soft)
            if abs(sf - tf) < c["min_split"]:
                continue
            side = OVER if sf > tf else UNDER
            ev = odds.ev(sf if side == OVER else 1 - sf, q[side])
            if ev < c["min_ev"]:
                continue
            seen.add((pid, market))
            out.append({"pid": pid, "market": market, "line": line, "side": side, "price": q[side], "name": q["name"],
                        "team": q.get("team"), "sharp_fair": sf if side == OVER else 1 - sf,
                        "soft_fair": tf if side == OVER else 1 - tf, "split": abs(sf - tf), "ev": ev,
                        "n_sharp": len(sharp), "n_soft": len(soft), "link": q.get("link_" + side)})
    return out

