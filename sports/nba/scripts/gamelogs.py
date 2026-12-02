"""gamelogs.py: build data/gamelogs.json for the UI player research feature.

Publishes last 10 non-DNP game logs per player on today's game rosters (pts, reb, ast,
fg3m, min, opp, date), plus full-season stat arrays for hit-rate math in the frontend,
plus today's prop lines per player extracted from the odds file.
"""
import common
import stats as stats_mod


_MARKET_STAT = {
    "rebounds": "reb",
    "points": "pts",
    "assists": "ast",
    "threes": "fg3m",
}


def _load_lines(slate_date):
    """Return {pid: {stat: line}} from today's odds file (most recent fetch per game)."""
    if not slate_date:
        return {}
    path = common.dpath(f"odds/{slate_date}.json")
    try:
        data = common.read_json(path)
    except Exception:
        return {}
    if not data:
        return {}
    fetches = data.get("fetches") or []
    # Keep only the latest fetch per game_id (highest 'read' timestamp)
    latest = {}
    for fetch in fetches:
        gid = fetch.get("game_id")
        if not gid:
            continue
        if gid not in latest or (fetch.get("read") or "") > (latest[gid].get("read") or ""):
            latest[gid] = fetch
    lines = {}
    for fetch in latest.values():
        for mkt_name, stat_key in _MARKET_STAT.items():
            outcomes = (fetch.get("markets") or {}).get(mkt_name, {}).get("outcomes") or []
            for outcome in outcomes:
                if outcome.get("side") != "over":
                    continue
                pid = str(outcome.get("pid") or "")
                line = outcome.get("line")
                if pid and line is not None:
                    if pid not in lines:
                        lines[pid] = {}
                    lines[pid][stat_key] = line
    return lines


def build(slate, store, roster_data):
    """slate: slate.json dict, store: stats.Store, roster_data: rosters.json dict."""
    if not slate or not store:
        return
    games = slate.get("games") or []
    if not games:
        return

    teams_today = set()
    for g in games:
        if g.get("away"):
            teams_today.add(g["away"])
        if g.get("home"):
            teams_today.add(g["home"])

    rosters = (roster_data or {}).get("teams") or {}
    players_meta = {}
    for team in teams_today:
        for p in (rosters.get(team) or []):
            pid = p.get("pid")
            if pid:
                players_meta[pid] = {
                    "name": p.get("name"),
                    "team": p.get("team"),
                    "pos": p.get("pos"),
                    "headshot": p.get("headshot"),
                }

    today_lines = _load_lines(slate.get("slate"))

    out = {}
    for pid, meta in players_meta.items():
        rows = store.player_rows(pid)
        active = [r for r in rows if not r.get("dnp")]
        if not active:
            continue

        last10 = active[-10:]

        def vals(key, src=active):
            return [r[key] for r in src if r.get(key) is not None]

        out[pid] = {
            "name": meta["name"],
            "team": meta["team"],
            "pos": meta["pos"],
            "headshot": meta["headshot"],
            "lines": today_lines.get(str(pid)) or {},
            "logs": [
                {
                    "date": r["date"],
                    "opp": r.get("opp"),
                    "home": r.get("home"),
                    "pts": r.get("pts"),
                    "reb": r.get("reb"),
                    "ast": r.get("ast"),
                    "fg3m": r.get("fg3m"),
                    "min": r.get("min"),
                }
                for r in last10
            ],
            "season": {
                "pts": vals("pts"),
                "reb": vals("reb"),
                "ast": vals("ast"),
                "fg3m": vals("fg3m"),
            },
        }

    common.write_json(
        common.dpath("gamelogs.json"),
        {"date": slate.get("slate"), "players": out},
        pretty=False,
    )
