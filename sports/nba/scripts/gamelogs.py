"""gamelogs.py: build data/gamelogs.json for the UI player research feature.

Publishes last 10 non-DNP game logs per player on today's game rosters (pts, reb, ast,
fg3m, min, opp, date), plus full-season stat arrays for hit-rate math in the frontend,
plus today's prop lines and bet links (HR + DK, over + under) per player.
"""
import re

import common
import stats as stats_mod


_MARKET_STAT = {
    "rebounds": "reb",
    "points": "pts",
    "assists": "ast",
    "threes": "fg3m",
    "points_rebounds": "pr",
    "points_assists": "pa",
    "rebounds_assists": "ra",
    "pra": "pra",
}

_HR_SHARE = "https://share.hardrock.bet/Pt0T/bet?deep_link_value=hardrock://betslip/"
_HR_ID = re.compile(r"betslip/(\d{6,24})(?!\d)")
_DK_PREFIX = "https://sportsbook.draftkings.com/"
_SAFE_LINK = re.compile(r'^https://[^\s<>"\'\\]{1,500}$')


def _hr_slip(raw_link):
    """Extract slip URL from a raw HR feed link, or None."""
    m = _HR_ID.search(raw_link) if isinstance(raw_link, str) else None
    if not m:
        return None
    url = _HR_SHARE + m.group(1)
    return url if _SAFE_LINK.match(url) else None


def _dk_link(raw_link):
    """Validate and return a DK link, or None."""
    if not isinstance(raw_link, str):
        return None
    return raw_link if (_SAFE_LINK.match(raw_link) and raw_link.startswith(_DK_PREFIX)) else None


def _load_lines_and_links(slate_date):
    """Return ({pid: {stat: line}}, {pid: {stat: {side: {hr|dk: url}}}}).

    Uses the latest fetch per game for lines; uses the latest fetch that has
    links (non-A reads) for the bet links — same fetch when available.
    """
    if not slate_date:
        return {}, {}
    path = common.dpath(f"odds/{slate_date}.json")
    try:
        data = common.read_json(path)
    except Exception:
        return {}, {}
    if not data:
        return {}, {}
    fetches = data.get("fetches") or []
    # Latest fetch per game_id for lines; latest fetch with links for bet links
    latest_line = {}
    latest_link = {}
    for fetch in fetches:
        gid = fetch.get("game_id")
        if not gid:
            continue
        read = fetch.get("read") or ""
        if gid not in latest_line or read > (latest_line[gid].get("read") or ""):
            latest_line[gid] = fetch
        # Only non-A reads carry link fields
        if read != "A":
            if gid not in latest_link or read > (latest_link[gid].get("read") or ""):
                latest_link[gid] = fetch

    lines = {}
    for fetch in latest_line.values():
        for mkt_name, stat_key in _MARKET_STAT.items():
            # Hard Rock (main book)
            outcomes = (fetch.get("markets") or {}).get(mkt_name, {}).get("outcomes") or []
            for outcome in outcomes:
                if outcome.get("side") != "over":
                    continue
                pid = str(outcome.get("pid") or "")
                line = outcome.get("line")
                if pid and line is not None:
                    lines.setdefault(pid, {}).setdefault("hardrock", {})[stat_key] = line
            # DraftKings
            dk_outcomes = (((fetch.get("others") or {}).get("draftkings") or {})
                           .get(mkt_name, {}).get("outcomes") or [])
            for outcome in dk_outcomes:
                if outcome.get("side") != "over":
                    continue
                pid = str(outcome.get("pid") or "")
                line = outcome.get("line")
                if pid and line is not None:
                    lines.setdefault(pid, {}).setdefault("draftkings", {})[stat_key] = line
            # Pinnacle
            pin_outcomes = (((fetch.get("others") or {}).get("pinnacle") or {})
                            .get(mkt_name, {}).get("outcomes") or [])
            for outcome in pin_outcomes:
                if outcome.get("side") != "over":
                    continue
                pid = str(outcome.get("pid") or "")
                line = outcome.get("line")
                if pid and line is not None:
                    lines.setdefault(pid, {}).setdefault("pinnacle", {})[stat_key] = line

    bet_links = {}
    for fetch in latest_link.values():
        for mkt_name, stat_key in _MARKET_STAT.items():
            hr_outcomes = (fetch.get("markets") or {}).get(mkt_name, {}).get("outcomes") or []
            dk_outcomes = (((fetch.get("others") or {}).get("draftkings") or {})
                           .get(mkt_name, {}).get("outcomes") or [])
            for outcome in hr_outcomes:
                pid = str(outcome.get("pid") or "")
                side = outcome.get("side")
                if not pid or side not in ("over", "under"):
                    continue
                url = _hr_slip(outcome.get("link"))
                if url:
                    bet_links.setdefault(pid, {}).setdefault(stat_key, {}).setdefault(side, {})["hr"] = url
            for outcome in dk_outcomes:
                pid = str(outcome.get("pid") or "")
                side = outcome.get("side")
                if not pid or side not in ("over", "under"):
                    continue
                url = _dk_link(outcome.get("link"))
                if url:
                    bet_links.setdefault(pid, {}).setdefault(stat_key, {}).setdefault(side, {})["dk"] = url

    return lines, bet_links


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

    today_lines, today_bet_links = _load_lines_and_links(slate.get("slate"))

    out = {}
    for pid, meta in players_meta.items():
        rows = store.player_rows(pid)
        active = [r for r in rows if not r.get("dnp")]
        if not active:
            continue

        last10 = active[-10:]

        def vals(key, src=active):
            return [r[key] for r in src if r.get(key) is not None]

        pid_str = str(pid)
        out[pid] = {
            "name": meta["name"],
            "team": meta["team"],
            "pos": meta["pos"],
            "headshot": meta["headshot"],
            # TODO: wire in lineup data once confirmed available; starter will be true/false
            "starter": None,
            "lines": today_lines.get(pid_str) or {},
            "bet_links": today_bet_links.get(pid_str) or {},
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
