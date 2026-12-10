"""gamelogs.py: build data/gamelogs.json for the page's Games tab (player stats). Display only: nothing here
touches a pick, a rule or the Record.

For every skater on a team playing today: the last 10 games (shots on goal, goals, assists, points, opponent,
date), this season's full game-by-game arrays for the hit-rate math, and today's Hard Rock line and bet-slip link
for each market Hard Rock prices (shots, points, goals). Same shape as the NBA file, keyed by NHL player id.
"""
import common
import odds

# the odds file's market name -> the stat key in the logs and on the page
MARKET_STAT = {"shots": "sog", "points": "pts", "goals": "g"}
BOOK = "hardrock"
SIDES = ("over", "under")
LAST_GAMES = 10


def _latest_first(fetches):
    """One game's fetches, newest read first."""
    return sorted(fetches, key=lambda f: f.get("at") or "", reverse=True)


def _outcomes(fetch, market):
    return ((fetch.get("markets") or {}).get(market) or {}).get("outcomes") or []


def lines_and_links(odds_doc):
    """({pid: {BOOK: {stat: line}}}, {pid: {stat: {side: {"hr": url}}}}) from today's Hard Rock reads.

    A game's line for a market is the newest read that has the market. A bet link is kept only when it belongs to
    that same line: a link from an older read at a line Hard Rock has since moved would bet the wrong number.
    """
    by_game = {}
    for f in (odds_doc or {}).get("fetches") or []:
        if f.get("game_id") is not None:
            by_game.setdefault(f["game_id"], []).append(f)
    lines, links = {}, {}
    for fetches in by_game.values():
        for market, stat in MARKET_STAT.items():
            reads = [f for f in _latest_first(fetches) if _outcomes(f, market)]
            if not reads:
                continue
            today = {}                                       # pid -> the line of the newest read
            for o in _outcomes(reads[0], market):
                if o.get("side") == "over" and o.get("pid") is not None and o.get("line") is not None:
                    today[str(o["pid"])] = o["line"]
                    lines.setdefault(str(o["pid"]), {}).setdefault(BOOK, {})[stat] = o["line"]
            for f in reads:
                for o in _outcomes(f, market):
                    pid, side = str(o.get("pid")), o.get("side")
                    if side not in SIDES or today.get(pid) != o.get("line"):
                        continue
                    url = odds.hardrock_slip([odds.hardrock_id(o.get("link"))])
                    if url:
                        links.setdefault(pid, {}).setdefault(stat, {}).setdefault(side, {}).setdefault("hr", url)
    return lines, links


def _log(row):
    return {"date": row["date"], "opp": row["opp"], "home": 1 if row["home"] else 0,
            "sog": row["shots"], "g": row["goals"], "a": row["assists"], "pts": row["points"]}


def build(slate, games, season, store, people_for, odds_doc):
    """The whole file as a dict, or None when there is nothing to publish (no games or no stats).

    slate: the slate date. games: today's games ({"away", "home"}). season: this season's id (e.g. 20262027).
    store: stats.Store. people_for(team): that team's roster ({"id", "first", "last", "team", "pos", "headshot"}).
    """
    if not store or not games:
        return None
    lines, links = lines_and_links(odds_doc)
    players = {}
    for team in sorted({t for g in games for t in (g.get("away"), g.get("home")) if t}):
        for p in people_for(team) or []:
            rows = store.skaters.get(p["id"])
            if not rows:
                continue
            pid = str(p["id"])
            this_season = [r for r in rows if r["season"] == season]
            players[pid] = {
                "name": ("%s %s" % (p.get("first", ""), p.get("last", ""))).strip() or (store.players.get(p["id"]) or {}).get("name", ""),
                "team": team,
                "pos": p.get("pos"),
                "headshot": p.get("headshot"),
                "lines": lines.get(pid) or {},
                "bet_links": links.get(pid) or {},
                "logs": [_log(r) for r in rows[-LAST_GAMES:]],
                "season": {stat: [r[col] for r in this_season]
                           for stat, col in (("sog", "shots"), ("g", "goals"), ("a", "assists"), ("pts", "points"))},
            }
    return {"date": slate, "players": players} if players else None


def publish(doc):
    common.write_json(common.dpath("gamelogs.json"), doc, pretty=False)
