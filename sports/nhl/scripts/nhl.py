"""nhl.py: the two free NHL sources.

  api-web.nhle.com/v1         schedule, rosters, boxscore, play-by-play
  api.nhle.com/stats/rest/en  one row per player per game (and per team per game)

Every function returns None (never raises) when the source does not answer, and notes the
result in SOURCES so status.json can say which sources were reached.
With PC_NHL_FIXTURE_DIR set, nothing here touches the network: responses are read from files.
"""
import json
import os
import time
import urllib.parse

import common

WEB = "https://api-web.nhle.com/v1"
STATS = "https://api.nhle.com/stats/rest/en"
SOURCES = {}          # name -> {"ok": n, "failed": n}
STATS_LAST_STATUS = [None]  # HTTP status of the request behind STATS_LAST_ERROR
STATS_LAST_ERROR = [None]   # why the latest stats REST pull failed ("HTTP 403", "no rows", ...); None after a good pull
REGULAR = 2           # gameType / gameTypeId of regular-season games
STATS_FORMS = ("dates", "season_and_dates")   # ways to name the games in a stats request, most likely to be accepted first
STATS_FORM_USED = [None]    # the form the latest good pull was accepted in (meta["stats_form"]); None before one
BAD_REQUEST = 400     # HTTP status of a request the stats REST will not take: the next form is tried
STATS_PAGE = 100      # the stats API answers at most 100 rows per request, whatever limit is asked
ERROR_BODY_CHARS = 200   # how much of a refused request's answer is kept for the status line (the URL is never kept)
STATS_SORT = {"skater/summary": ("gameId", "playerId"), "team/summary": ("gameId", "teamId")}   # one row per pair: a fixed order keeps pages from overlapping


def note(source, ok):
    s = SOURCES.setdefault(source, {"ok": 0, "failed": 0})
    s["ok" if ok else "failed"] += 1


def fixture_dir():
    return os.environ.get("PC_NHL_FIXTURE_DIR")


def _record(name, js):
    """PC_NHL_RECORD_DIR: save every good answer under its fixture name (used to build replay fixtures)."""
    d = os.environ.get("PC_NHL_RECORD_DIR")
    if d and js is not None:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            json.dump(js, f)


def _fixture(name):
    path = os.path.join(fixture_dir(), name)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


# ---------------------------------------------------------------- api-web
def web(path, quick=False):
    """GET api-web path such as 'schedule/2026-10-11'. Returns parsed JSON or None.
    quick: one try with a 10 s timeout (team logs that must not hold a cycle up)."""
    if fixture_dir():
        js = _fixture(path.replace("/", "_") + ".json")
    else:
        r = common.http_get("%s/%s" % (WEB, path), **({"timeout": 10, "retries": 0} if quick else {}))
        js = r.json() if r.ok else None
        _record(path.replace("/", "_") + ".json", js)
    note("nhl_web", js is not None)
    return js


def schedule_week(date):
    """The 7 days starting at `date`. Returns dict(games=[...], season_start, season_end) or None.
    Each game: id, date (NHL schedule date), season, type, away, home, start (Eastern ISO),
    state (FUT PRE LIVE CRIT FINAL OFF), sched (OK, PPD, CNCL, ...)."""
    js = web("schedule/%s" % date)
    if not js or "gameWeek" not in js:
        return None
    games = []
    try:
        for day in js["gameWeek"]:
            for g in day.get("games", []):
                games.append({
                    "id": g["id"], "date": day["date"], "season": g.get("season"), "type": g.get("gameType"),
                    "away": g["awayTeam"]["abbrev"], "home": g["homeTeam"]["abbrev"],
                    "start": common.iso(common.parse_iso(g["startTimeUTC"])),
                    "state": g.get("gameState"), "sched": g.get("gameScheduleState", "OK"),
                })
    except (KeyError, TypeError, ValueError):
        note("nhl_web", False)
        return None
    return {"games": games, "season_start": js.get("regularSeasonStartDate"),
            "season_end": js.get("regularSeasonEndDate")}


def roster(team):
    """Current roster: list of dict(id, first, last, team, pos 'F'|'D'|'G') or None."""
    js = web("roster/%s/current" % team)
    if not js:
        return None
    out = []
    try:
        for grp, pos in (("forwards", "F"), ("defensemen", "D"), ("goalies", "G")):
            for x in js.get(grp, []):
                row = {"id": x["id"], "first": x["firstName"]["default"], "last": x["lastName"]["default"],
                       "team": team, "pos": pos}
                if isinstance(x.get("headshot"), str) and x["headshot"].startswith("https://assets.nhle.com/"):
                    row["headshot"] = x["headshot"]   # NHL's own photo link; the page shows it next to the pick
                out.append(row)
    except (KeyError, TypeError):
        return None
    return out or None


# One run's boxscores and play-by-plays, shared by grade.py and shadow.py so a game is read once per run.
# run.py clears it at the start of every run (a test can change a fixture between runs).
CACHE = {}


def clear_cache():
    CACHE.clear()


def cached(kind, game_id):
    return (kind, game_id) in CACHE


def _game_file(kind, game_id, quick):
    k = (kind, game_id)
    if k not in CACHE:
        js = web("gamecenter/%s/%s" % (game_id, kind), quick=quick)
        if js is None:
            return None                                     # a failed read is not kept: the next caller may retry
        CACHE[k] = js
    return CACHE[k]


def boxscore(game_id, quick=False):
    return _game_file("boxscore", game_id, quick)


def play_by_play(game_id, quick=False):
    return _game_file("play-by-play", game_id, quick)


def goalie_shots(pbp, team):
    """Shots on goal (goals included, shootout excluded) taken by `team`'s GOALIES in one game.
    The team's shot total counts them; the skater rows do not. Returns None if the payload is odd."""
    try:
        tid = next(pbp[s]["id"] for s in ("awayTeam", "homeTeam") if pbp[s]["abbrev"] == team)
        goalies = {r["playerId"] for r in pbp.get("rosterSpots", [])
                   if r.get("teamId") == tid and r.get("positionCode") == "G"}
        n = 0
        for p in pbp.get("plays", []):
            if p.get("typeDescKey") not in ("shot-on-goal", "goal"):
                continue
            if (p.get("periodDescriptor") or {}).get("periodType") == "SO":
                continue
            det = p.get("details") or {}
            if det.get("eventOwnerTeamId") != tid:
                continue
            if (det.get("shootingPlayerId") or det.get("scoringPlayerId")) in goalies:
                n += 1
        return n
    except (KeyError, TypeError, StopIteration):
        return None


# ---------------------------------------------------------------- stats REST (per-game rows)
def stats_url(report, season, d0, d1, start=0, form=STATS_FORMS[-1]):
    """The window is named by its dates alone ("dates") or with the season id as well ("season_and_dates").
    2026-12-24: the stats REST began answering the second with HTTP 400 {"message":"Unsupported request (SEASON)"}."""
    season_clause = "seasonId=%s and " % season if form == "season_and_dates" else ""
    exp = '%sgameTypeId=%d and gameDate>="%s" and gameDate<="%s"' % (season_clause, REGULAR, d0, d1)
    sort = json.dumps([{"property": p, "direction": "ASC"} for p in STATS_SORT[report]])
    q = urllib.parse.urlencode({"isAggregate": "false", "isGame": "true", "limit": STATS_PAGE, "start": start,
                                "sort": sort, "cayenneExp": exp})
    return "%s/%s?%s" % (STATS, report, q)


def _stats_pages(report, season, d0, d1, form):
    """Every page of one report window, joined: {"data": [...], "total": n}. None if any page fails (no partial data);
    STATS_LAST_ERROR then says which page failed and how, STATS_LAST_STATUS its HTTP status."""
    rows, total = [], None
    while total is None or len(rows) < total:
        r = common.http_get(stats_url(report, season, d0, d1, len(rows), form), timeout=60)
        time.sleep(0.3)                                    # be polite between page pulls
        js = r.json() if r.ok else None
        if not (isinstance(js, dict) and isinstance(js.get("data"), list) and isinstance(js.get("total"), int)):
            why = r.error or ("HTTP %d, odd body" % r.status)
            if not r.ok and r.body:
                why += " " + " ".join(r.text().split())[:ERROR_BODY_CHARS]
            STATS_LAST_ERROR[0] = "%s %s..%s start %d: %s" % (report, d0, d1, len(rows), why)
            STATS_LAST_STATUS[0] = r.status
            return None
        total = js["total"]
        if not js["data"]:
            break                                          # the source ran dry before its own total: the check below fails it
        rows += js["data"]
    return {"data": rows, "total": total}


def _stats_pages_any_form(report, season, d0, d1):
    """_stats_pages in the form that last worked first, then the others, moving on only when the source calls the
    request itself bad (HTTP 400): a timeout or a 5xx says nothing about the form, so a wrong guess costs one request."""
    used = STATS_FORM_USED[0]
    forms = ([used] if used else []) + [f for f in STATS_FORMS if f != used]
    for form in forms:
        STATS_LAST_STATUS[0] = None
        js = _stats_pages(report, season, d0, d1, form)
        if js is not None:
            STATS_FORM_USED[0] = form
            return js
        if STATS_LAST_STATUS[0] != BAD_REQUEST:
            return None
    return None


def stats_report(report, season, d0, d1):
    """All per-game rows of `report` ('skater/summary', 'team/summary') between two dates (7 days or less).
    Pages through the source 100 rows at a time. Returns a list, or None when the source failed OR returned
    fewer rows than it said it had."""
    if fixture_dir():
        js = _fixture("%s_%s_%s_%s.json" % (report.replace("/", "_"), season, d0, d1))
        if isinstance(js, list):
            js = {"data": js, "total": len(js)}
    else:
        js = _stats_pages_any_form(report, season, d0, d1)
        _record("%s_%s_%s_%s.json" % (report.replace("/", "_"), season, d0, d1), js)
    ok = isinstance(js, dict) and isinstance(js.get("data"), list) and js.get("total", len(js["data"])) == len(js["data"])
    if ok:
        STATS_LAST_ERROR[0] = None
    elif js is not None:
        STATS_LAST_ERROR[0] = "%s %s..%s: source returned %s of %s rows" % (report, d0, d1, len(js.get("data") or []), js.get("total"))
    note("nhl_stats", ok)
    return js["data"] if ok else None


# ---------------------------------------------------------------- the same rows from the boxscore
def _toi_seconds(toi):
    try:
        m, sec = str(toi).split(":")
        return int(m) * 60 + int(sec)
    except ValueError:
        return 0


def boxscore_rows(game_id, game_date):
    """One finished game as the stats REST would give it: (skater rows, team rows), the field names stats.compact reads.
    Built from the api-web boxscore for when the stats REST refuses us. None when the boxscore is missing or not final.
    Names are the boxscore's short form ("A. Ovechkin"); the model keys on player id, so only a display fallback differs."""
    box = boxscore(game_id)
    try:
        if box.get("gameState") not in ("OFF", "FINAL"):
            return None
        sides = {"away": box["awayTeam"], "home": box["homeTeam"]}
        goals = {side: sides[side]["score"] for side in sides}
        if box["gameOutcome"]["lastPeriodType"] == "SO":
            goals[max(goals, key=goals.get)] -= 1           # the shootout winner's one goal is in the score; the stats REST leaves it out
        skaters, teams = [], []
        for side, opp_side in (("away", "home"), ("home", "away")):
            me, opp = sides[side], sides[opp_side]
            teams.append({"gameId": game_id, "gameDate": game_date, "opponentTeamAbbrev": opp["abbrev"],
                          "homeRoad": "H" if side == "home" else "R", "shotsForPerGame": me["sog"],
                          "shotsAgainstPerGame": opp["sog"], "goalsFor": goals[side], "goalsAgainst": goals[opp_side]})
            group = box["playerByGameStats"][side + "Team"]
            for pos_group, code in (("forwards", "F"), ("defense", "D")):
                for p in group[pos_group]:
                    toi = _toi_seconds(p.get("toi"))
                    if toi:
                        skaters.append({"playerId": p["playerId"], "skaterFullName": p["name"]["default"],
                                        "positionCode": code, "gameId": game_id, "gameDate": game_date,
                                        "teamAbbrev": me["abbrev"], "opponentTeamAbbrev": opp["abbrev"],
                                        "homeRoad": "H" if side == "home" else "R", "timeOnIcePerGame": toi,
                                        "shots": p["sog"], "goals": p["goals"], "assists": p["assists"],
                                        "points": p["points"]})
        return skaters, teams
    except (KeyError, TypeError, AttributeError):
        return None
