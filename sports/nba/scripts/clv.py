"""clv.py: closing-line value of every graded Record single, from stored reads only (no credits). DS spec P1 section 4.

For each pick, the LAST stored read of its game taken after the pick was first shown is its close: the late close read in
data/odds_close/ (src "E", only games holding a Record pick).
  clv_hr_move  F-CLV-1  Hard Rock's own price shortening after we bet (imp(close) - imp(posted)), same line.
  clv_ev_pin   F-CLV-2  EV per 1u against the de-vigged close: Pinnacle's pair, else the median of >= 3 other books.
Rows go to data/clv/<slate>.jsonl (rebuilt every run, reproducible). A close that moved the line is counted, never priced.
Run by run.py after the reads; also: python3 scripts/clv.py (rebuild now).
"""

import common
import clv_store     # noqa: E402  (shared scripts/ is on sys.path once common is imported)
import pc_stats      # noqa: E402
import record

OK, LINE_MOVED, MISSING = "ok", "no_close_line_moved", "no_close_missing"
CLOSE_SRC = "E"
OTHER_SIDE = {"over": "under", "under": "over"}


def read_fetches(slate):
    """The late close reads of one slate (E: 10 to 2 minutes before tip, only games holding a Record pick). A planned read
    hours before tip is not a close, so a pick with no E read has no CLV (the Lab's D20 reads are not Record picks)."""
    doc = common.read_json(common.dpath("odds_close", "%s.json" % slate)) or {}
    return list(doc.get("fetches") or [])


def price_at(market_block, pid, line, side):
    for o in (market_block or {}).get("outcomes", []):
        if str(o.get("pid")) == pid and o.get("line") == line and o.get("side") == side:
            return o.get("price")
    return None


def lines_for(market_block, pid, side):
    return sorted({o["line"] for o in (market_block or {}).get("outcomes", []) if str(o.get("pid")) == pid and o.get("side") == side})


def pair_at(market_block, pid, line, side):
    """(our side price, other side price) at this exact line, or None."""
    a, b = price_at(market_block, pid, line, side), price_at(market_block, pid, line, OTHER_SIDE[side])
    return (a, b) if a is not None and b is not None else None


def line_move_in_favor(line, close_line, side):
    """Signed in our favor: a lower line helps an over, a higher line helps an under."""
    return round(line - close_line if side == "over" else close_line - line, 2)


def row_for(it, fetches):
    """The clv row of one graded single `it` (a folded Record item), or a missing/line-moved row."""
    sh, g = it["shown"], it["graded"]
    pid, market, side, line = str(sh["pid"]), sh["market"], sh["side"], float(sh["line"])
    posted = g["price"]
    row = {"id": it["id"], "slate": it["slate"], "game_id": sh["game_id"], "market": market, "line": line, "side": side,
           "posted_price": posted, "posted_at": it["prices"][0]["at"], "close_src": None, "close_at": None,
           "hr_close_price": None, "clv_hr_move": None, "pin_pair": None, "f_close_pin": None, "f_close_power": None,
           "clv_ev_pin": None, "fair_src": None, "n_books": 0, "line_move": None, "status": MISSING}
    later = [f for f in fetches if f["game_id"] == sh["game_id"] and f["at"] > row["posted_at"]]
    if not later:
        return row
    f = max(later, key=lambda x: x["at"])
    row.update(close_src=CLOSE_SRC, close_at=f["at"])
    hr = (f.get("markets") or {}).get(market)
    hr_price = price_at(hr, pid, line, side)
    if hr_price is None:
        held = lines_for(hr, pid, side)
        if held:
            row.update(status=LINE_MOVED, line_move=line_move_in_favor(line, min(held, key=lambda x: abs(x - line)), side))
        return row
    row.update(status=OK, hr_close_price=hr_price, clv_hr_move=round(pc_stats.clv_hr_move(posted, hr_price), 6), line_move=0.0)
    others = f.get("others") or {}
    pin = pair_at((others.get("pinnacle") or {}).get(market), pid, line, side)
    rest = [pair_at((blk or {}).get(market), pid, line, side) for book, blk in others.items() if book != "pinnacle"]
    fair, fair_src = pc_stats.fair_close(pin, rest)
    row["n_books"] = len([p for p in rest if p]) + (1 if pin else 0)
    if fair is not None:
        row.update(pin_pair=list(pin) if pin else None, f_close_pin=round(fair, 6), fair_src=fair_src,
                   clv_ev_pin=round(pc_stats.clv_ev_pin(posted, fair), 6))
        if pin:
            row["f_close_power"] = round(pc_stats.devig_power(*pin), 6)
    return row


def build(items):
    """{slate: [row]} for every graded W/L live single."""
    by_slate, cache = {}, {}
    for it in items.values():
        g = it.get("graded")
        if it["kind"] != "single" or g is None or g.get("result") not in ("W", "L") or it["shown"].get("replay"):
            continue
        if it["slate"] not in cache:
            cache[it["slate"]] = read_fetches(it["slate"])
        by_slate.setdefault(it["slate"], []).append(row_for(it, cache[it["slate"]]))
    return by_slate


def write_all(items=None):
    """Rebuild data/clv/. -> the slates whose file changed."""
    items = record.fold(record.read_events()) if items is None else items
    clv_dir = common.dpath("clv")
    return [s for s, rows in sorted(build(items).items()) if clv_store.write_slate(clv_dir, s, rows)]


if __name__ == "__main__":
    print("clv: %d slate file(s) written" % len(write_all()))
