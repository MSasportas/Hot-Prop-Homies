"""line_intelligence.py: append per-run line data and pre-compute line_trends.json.

Outputs:
  data/line_history/YYYY-MM-DD.jsonl  — full archive, one row per run/player/market/book
  data/line_trends.json               — frontend-ready, last 10 readings per pid/market/book
"""
import json
import os

import common


_MARKET_STAT = {
    "rebounds": "reb",
    "points": "pts",
    "assists": "ast",
    "threes": "fg3m",
}

_BOOKS = ("hardrockbet", "pinnacle", "draftkings")

_BOOK_LABEL = {
    "hardrockbet": "hr",
    "pinnacle": "pin",
    "draftkings": "dk",
}


def _extract_lines(fetch):
    """Return list of {pid, player, team, market, book, line, price} from one fetch."""
    rows = []
    game_id = fetch.get("game_id") or ""
    at = fetch.get("at") or ""
    read = fetch.get("read") or ""

    def _outcomes(source, book):
        for mkt_name, stat_key in _MARKET_STAT.items():
            outcomes = (source or {}).get(mkt_name, {}).get("outcomes") or []
            for o in outcomes:
                if o.get("side") != "over":
                    continue
                pid = str(o.get("pid") or "")
                line = o.get("line")
                if pid and line is not None:
                    rows.append({
                        "ts": at,
                        "read": read,
                        "game_id": game_id,
                        "pid": pid,
                        "player": o.get("name") or "",
                        "team": o.get("team") or "",
                        "market": stat_key,
                        "book": _BOOK_LABEL.get(book, book),
                        "line": line,
                        "price": o.get("price"),
                    })

    _outcomes(fetch.get("markets"), "hardrockbet")
    others = fetch.get("others") or {}
    for book in ("pinnacle", "draftkings"):
        if book in others:
            _outcomes(others[book], book)

    return rows


def _already_logged(path):
    """Return set of (game_id, ts, book) tuples already written to the history file.

    Keyed on the fetch timestamp (`ts` / `at`) so the same fetch is never
    duplicated, but a later fetch of the same read type (e.g. a second X360)
    is treated as a new reading and recorded.
    """
    seen = set()
    if not os.path.exists(path):
        return seen
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except Exception:
                continue
            gid = row.get("game_id") or ""
            ts = row.get("ts") or ""
            book = row.get("book") or ""
            if gid and ts and book:
                seen.add((gid, ts, book))
    return seen


def _append_history(slate_date, rows):
    """Append only new rows to data/line_history/YYYY-MM-DD.jsonl.

    De-dupes on (game_id, ts, book) so re-running the pipeline for the same
    fetch timestamp adds nothing, while a later fetch at a new timestamp is
    always recorded.
    """
    if not rows:
        return
    hist_dir = common.dpath("line_history")
    os.makedirs(hist_dir, exist_ok=True)
    path = os.path.join(hist_dir, f"{slate_date}.jsonl")
    seen = _already_logged(path)
    new_rows = [
        r for r in rows
        if (r.get("game_id") or "", r.get("ts") or "", r.get("book") or "") not in seen
    ]
    if not new_rows:
        return
    with open(path, "a", encoding="utf-8") as fh:
        for row in new_rows:
            fh.write(json.dumps(row, separators=(",", ":")) + "\n")


def _build_trends(slate_date):
    """Read today's line_history JSONL and produce line_trends.json.

    Structure:
      {date, players: {pid: {market: {book: [{ts, read, line, price}, ...]}}}}
    Each book list holds the last 10 readings in chronological order.
    """
    hist_dir = common.dpath("line_history")
    path = os.path.join(hist_dir, f"{slate_date}.jsonl")
    if not os.path.exists(path):
        return

    # pid -> market -> book -> [rows]
    index = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except Exception:
                continue
            pid = row.get("pid") or ""
            market = row.get("market") or ""
            book = row.get("book") or ""
            if not (pid and market and book):
                continue
            index.setdefault(pid, {}).setdefault(market, {}).setdefault(book, []).append({
                "ts": row.get("ts") or "",
                "read": row.get("read") or "",
                "line": row.get("line"),
                "price": row.get("price"),
            })

    # Trim to last 10 per combo
    out = {}
    for pid, markets in index.items():
        out[pid] = {}
        for mkt, books in markets.items():
            out[pid][mkt] = {}
            for book, entries in books.items():
                out[pid][mkt][book] = entries[-10:]

    common.write_json(
        common.dpath("line_trends.json"),
        {"date": slate_date, "players": out},
        pretty=False,
    )


def build(slate_date, odds_data):
    """slate_date: 'YYYY-MM-DD', odds_data: parsed odds JSON dict (may be None)."""
    if not slate_date or not odds_data:
        return
    fetches = odds_data.get("fetches") or []
    if not fetches:
        return

    all_rows = []
    for fetch in fetches:
        all_rows.extend(_extract_lines(fetch))

    _append_history(slate_date, all_rows)
    _build_trends(slate_date)
