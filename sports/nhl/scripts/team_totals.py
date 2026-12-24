"""team_totals.py: NHL team totals (goals), PAPER ONLY (Matt, 2026-12-24: a forward log to size the market before any rule).

Never a pick, never the Record, the page, Discord or status.json picks. Research data for the team, like data/featured.
Goalie saves, shutouts and goals against are no longer listed at Hard Rock (market_menu 2026-12-21); team totals still are.
Once per game, from pull A's time on, while the game has not started: ONE per-game call (the same event-odds call the
shots reads use) asking only the feed's team_totals market from Hard Rock + ops.consensus_books (one billed region).
Cost: 1 market x 1 region = 1 credit per game, once a day per game (ledger pull "T"), about 1 credit x the games on the slate.
Writes data/team_totals/<slate>.json:
  done    ["<game_id>", ...]          games already read (a game is read once: the first read is the one logged)
  games   {game_id: {away, home, start, read_at, cost, books: {book: {last_update, lines: [{team, point, over, under}]}},
           result}}                   team is "away" or "home"; prices are American, None when the book left a side out
Grading: once the NHL boxscore is OFF, the team's goals (overtime in, shootout goal out, as the books settle) are set on
`result` and each Hard Rock line gets {over, under} = W / L / PUSH (VOID if the game was postponed). The previous slate is
graded too, since games end after midnight. Soft step: a failure is a "warn" and never touches picks.
Runs only when today's budget (the odds plan) still covers the shots reads left today, never at tier 0.
"""
from datetime import date, timedelta

import common
import grade
import nhl
import odds
import sched

MARKET = "team_totals"
PULL = "T"
RETRY_MIN = 10
RESERVE_PER_GAME = 3          # credits kept back for each game still ahead today (shots A, B, C)
MIN_GAME_HOURS = 2            # no NHL game is final sooner than this after puck: no boxscore call before it
SIDES = ("over", "under")


def path(slate):
    return common.dpath("team_totals", "%s.json" % slate)


def load(slate):
    st = common.read_json(path(slate))
    if not isinstance(st, dict):
        st = {"date": slate, "version": 1}
    st.setdefault("done", [])
    st.setdefault("games", {})
    st.setdefault("last_try_at", None)
    return st


def book_lines(book, sides):
    """One book's team_totals market -> {last_update, lines: [{team, point, over, under}]}; sides: {team name: away|home}."""
    rows = {}
    for o in book.get("outcomes", []) or []:
        team, side, point = sides.get(o.get("description")), str(o.get("name", "")).lower(), o.get("point")
        if team and side in SIDES and point is not None:
            rows.setdefault((team, point), {"team": team, "point": point, "over": None, "under": None})[side] = o.get("price")
    return {"last_update": book.get("last_update"),
            "lines": sorted(rows.values(), key=lambda r: (r["team"], r["point"]))}


def snapshot(payload):
    """The feed's answer for one game -> {book: {last_update, lines}}; books that listed no team total are left out."""
    sides = {payload.get("away_team"): "away", payload.get("home_team"): "home"}
    books = {}
    for b in (payload or {}).get("bookmakers", []) or []:
        for m in b.get("markets", []) or []:
            if m.get("key") == MARKET:
                one = book_lines(m, sides)
                if one["lines"]:
                    books[b.get("key")] = one
    return books


def due_games(games, day, now, started, done, pull_a):
    """Games that have a feed event, have not started and have no team totals read yet, once pull A's time has come."""
    if now < pull_a:
        return []
    return sorted((g for g in games if str(g["id"]) not in done and day["events"].get(str(g["id"]))
                   and not started.get(g["id"]) and not sched.started(g, now)),
                  key=lambda g: (g["start"], g["id"]))


def goals_of(box):
    """boxscore -> {"away": goals, "home": goals} as the books settle a team total: overtime counts, the shootout goal does not.
    None when the game is not final or the box is unusable."""
    try:
        if box.get("gameState") != "OFF":
            return None
        goals = {"away": box["awayTeam"]["score"], "home": box["homeTeam"]["score"]}
        if box["gameOutcome"]["lastPeriodType"] == "SO":
            goals[max(goals, key=goals.get)] -= 1
        return goals
    except (KeyError, TypeError, AttributeError):
        return None


def settle(entry, goals, now):
    """Set the result on a game entry: the goals, and W / L / PUSH for each side of each Hard Rock line (goals None = VOID)."""
    entry["result"] = {"goals": goals, "at": common.iso(now)} if goals else {"void": "game postponed", "at": common.iso(now)}
    for row in entry["books"].get("hardrockbet", {}).get("lines", []):
        row["result"] = {s: grade.result_for(s, row["point"], goals[row["team"]]) if goals else "VOID" for s in SIDES}


def grade_slate(st, now):
    """Grade every logged game of this slate file that is final. Returns (games graded, notes)."""
    n, notes = 0, []
    for gid, entry in sorted(st["games"].items()):
        if entry.get("result"):
            continue
        start = common.parse_iso(entry["start"])
        if now < start + timedelta(hours=MIN_GAME_HOURS):
            continue
        box = nhl.boxscore(gid)
        if box is None:
            notes.append("boxscore for %s not available" % gid)
            continue
        if box.get("gameScheduleState") in ("PPD", "CNCL"):
            settle(entry, None, now)
            n += 1
            continue
        goals = goals_of(box)
        if goals:
            settle(entry, goals, now)
            n += 1
    return n, notes


def grade_recent(now, slate):
    """Grade this slate's file and the previous one (games end after the slate rolls over). Returns (graded, notes)."""
    graded, notes = 0, []
    prev = (date.fromisoformat(slate) - timedelta(days=1)).isoformat()
    for s in (prev, slate):
        if not common.read_json(path(s)):
            continue
        st = load(s)
        n, nt = grade_slate(st, now)
        notes += nt
        if n:
            common.write_json(path(s), st, pretty=False)
        graded += n
    return graded, notes


def read_new(now, slate, games, started, cfg, day, st):
    """Read every due game once. Returns (games read, status or None, note)."""
    keys = odds.load_keys()
    if not keys and not odds.fixture_dir():
        return 0, "skipped", "no odds keys"
    plan = day.get("plan")
    if not plan or plan.get("tier", 0) < 1:
        return 0, "skipped", "odds plan not made or credits too low"
    due = due_games(games, day, now, started, set(st["done"]), odds.pull_times(slate, games, cfg["values"])["A"])
    if not due:
        return 0, None, ""
    last = common.parse_iso(st.get("last_try_at"))
    if last and timedelta(0) <= now - last < timedelta(minutes=RETRY_MIN):
        return 0, "skipped", "tried in the last %d minutes" % RETRY_MIN
    pool = odds.Pool(keys, now)
    client = odds.Client(pool, cfg)
    ahead = len([g for g in games if not started.get(g["id"]) and not sched.started(g, now)])
    read = 0
    for g in due:
        if plan["budget_today"] - pool.spent_on(slate) < 1 + RESERVE_PER_GAME * ahead or pool.total_left() < 1 + RESERVE_PER_GAME * ahead:
            return read, "skipped" if not read else None, "budget kept for today's shots reads"
        payload, cost = client.event_odds(day["events"][str(g["id"])], g["away"], g["home"], (MARKET,), slate, PULL, g["id"])
        pool.save()                                        # credits were (or may have been) spent: ledger first
        st["last_try_at"] = common.iso(now)
        if payload is None:
            if not client.errors:
                return read, "skipped" if not read else None, "team totals not available"   # fixture mode without a file
            return read, "failed", "team totals not read: %s" % client.errors[-1]
        st["done"].append(str(g["id"]))                    # asked once: a game no book priced is not asked again
        books = snapshot(payload)
        if books:
            st["games"][str(g["id"])] = {"away": g["away"], "home": g["home"], "start": g["start"],
                                         "read_at": common.iso(now), "cost": cost, "books": books}
            read += 1
    return read, None, ""


def check(now, slate, games, started, cfg, dry_run=False):
    """The run.py step. Returns a step result dict."""
    if dry_run:
        return {"status": "skipped", "note": "dry run"}
    st = load(slate)
    tried_before = st["last_try_at"]
    read, status, note = (0, None, "") if not games else read_new(now, slate, games, started, cfg, odds.load_day(slate), st)
    if st["last_try_at"] != tried_before:
        common.write_json(path(slate), st, pretty=False)
    graded, notes = grade_recent(now, slate)
    if status == "failed":
        return {"status": "failed", "note": note}
    if not (read or graded):
        return {"status": "skipped", "note": "; ".join([note] + notes) or "nothing to read or grade"}
    return {"status": "ok", "note": "team totals: %d game(s) read, %d graded" % (read, graded)}
