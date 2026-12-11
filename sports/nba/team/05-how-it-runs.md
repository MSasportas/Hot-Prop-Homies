## 5. How it runs
- **Data (all free, no keys):** ESPN public JSON (`site.api.espn.com`): scoreboard (games, tip times, finals), summary (box scores for
  grading and the stats store), league injuries (status per player). Starting lineups: see section 7 item 2. The build sandbox cannot reach
  ESPN; only the GitHub runner can (checked 2026-10-20 and by the setup probe). cdn.nba.com and stats.nba.com block GitHub runners.
  **Game-day status and starters: Rotowire's NBA lineups page** (`scripts/lineups.py`, free HTML, one read per cycle from 3h before a
  tip): per team Expected/Confirmed starting five and tags Out / Doubt / Ques / Prob / GTD. Rotowire decides statuses for a team it
  covers today; ESPN's list adds only Out there (its Day-To-Day lags). Without Rotowire, ESPN decides. The official NBA injury report
  PDF (ak-static.cms.nba.com) is reachable from the runner but not parsed yet (gap 7). Probe samples: `probe/` (also the test fixtures).
- **Stats store:** `data/seed/players_<season>.json.gz` + `teams_<season>.json.gz` (2025-26 full season and 2026-27 so far, from the
  one-time `setup` workflow), then every final game is added from its box score.
- `scripts/run.py` is the only entry point; each run decides what is due: schedule, injuries, lineups, odds reads, evaluate, lock at tip,
  grade finals, rebuild `data/record.json`, write `data/slate.json` and `data/status.json`. Safe to run twice; writes are atomic. Stdlib
  Python 3.12.
- **Timer (copied from NHL):** GitHub cron barely fires, so `.github/workflows/nba-run.yml` is a self-dispatching chain: each run loops
  `scripts/loop.sh` ~50 min (`scripts/cycle.sh` every 10 min 10 AM-2 AM ET, every 30 min otherwise) then starts the next run via
  workflow_dispatch. Hourly cron and any push to scripts/, config/ or .github/workflows/ (re)start it. Off switch: commit `config/stop_timer`.
- **Is it alive?** `git pull` and read `data/status.json`: `finished_at` < 30 min old in the day window; `runner.chain_link` increments.
  Actions page: https://github.com/MSasportas/Hot-Prop-Homies/actions (readable with WebFetch or `gh api .../actions/runs`).
- **Record guard (copied from NHL):** every cycle runs `scripts/guard_record.py --history` before and after: every committed version of
  `data/record/events.jsonl` must be a byte-exact prefix of the next; otherwise the cycle pushes nothing. Only the timer writes
  `data/record/`. No chat ever edits it. A reset needs Matt's explicit order and a byte-exact archive (`data/record/resets.json`).
- **Odds keys:** GitHub secret `ODDS_API_KEYS` (comma-separated), optional `ODDS_API_KEYS_2` (added after the first set). NBA-only pool,
  never shared with NHL. Never in the repo, page or logs. A used-up or refused key is skipped; the ledger (`data/state/credits.json`) knows
  keys only by number. Page warns when the pool is low (fewer than 2 reads a game affordable) or when every key is refused.
- **Feed limits (checked 2026-10-25):** The Odds API free Starter plan = 500 credits a month per key. Event odds cost markets x regions;
  up to 10 bookmakers in `bookmakers=` bill as one region, so Hard Rock + 9 other books = 1 credit per MARKET a read (4 markets = 4). The events list is
  free. Need: 4 reads x 4 credits x ~225 games a month ≈ 3,600; 6 keys (3,000) = 3 reads (B, C, D). **6 keys (3,000 a month): Matt added 3 on 2026-10-25 7:44 PM and 3 more
  at 8:22 PM.** With fewer than ~16 credits a game the plan drops reads in the order A, D, B (C last).
- **Other books asked (9, same credit):** draftkings, fanduel, betmgm, espnbet, pinnacle, betonlineag, betrivers, novig, prophetx.
  Verified 2026-10-25/26: all 9 return rebounds, points and assists (10-26 A read: 7 books on 9/9 games; BetRivers 8/9; Pinnacle
  9/9 games but misses some lines). A silent book costs nothing; swap per NHL item 24 (quality sharp books).
  2026-10-27 A read: all 9 also return threes (BetMGM 3/4 games, the rest 4/4). **Hard Rock returned nothing** at the 11 AM A read
  (all 4 games; it had all markets at 11 AM on 10-26): its NBA props can post after 11 AM. B/C/D retry by design; the page now says so.
  2026-10-28 A read: all 9 other books returned all 4 markets on 12/12 games; Hard Rock posted all 4 at 11 AM this time.
  2026-10-29 A read: all 9 other books returned all 4 markets on 3/3 games; Hard Rock posted all 4 at 11 AM.
  2026-10-30 A read: all 9 other books returned all 4 markets on 10/10 games except BetMGM (3 markets on 1 game, absent on 2 games); Hard Rock posted all 4 at 11 AM.
  2026-10-31 A read: all 9 other books returned all 4 markets on 7/7 games except BetMGM (absent PHI@CHA, 2 markets ATL@NO); Hard Rock posted all 4 at 11 AM.
  2026-11-01: no A read (keys refilled, full-month plan = B, C, D; section 7 item 6). First B read 2 PM (BOS@ORL): Hard Rock all 4 markets, all 9 other books all 4 markets.
  2026-11-01 all 12 reads (4 games x B/C/D): Hard Rock all 4 markets, all 9 other books all 4 markets on every read (BetMGM complete).
  2026-11-02 all 45 reads (15 games x B/C/D): Hard Rock all 4 markets, all 9 other books all 4 markets on every read.
  2026-11-04 A read (first under v2.4 spare credits, 14 games x 4 = 56 credits): Hard Rock all 4 markets on 14/14; all 9 other books all 4 markets except BetMGM (absent MIL@BOS).
- **Page:** the root `index.html` is the only page (the standalone `sports/nba/index.html` was retired). Extra data it reads:
  `data/headshots.json` (ESPN pid -> a.espncdn.com photo, merged on each fresh roster read), `record.json` `summary.cuts`/`summary.days`
  (views only), `config/lab.json` (Lab entries). Slate adds `pulled.code/status` (status Out = scratch, hidden), `added_at` (NEW label),
  `games[].injury_clear`, `next_check_read`, `status.feeds`.
- **Live tab = in-browser polling (Matt, 2026-11-04 11:12 PM; replaced the timer's `live` step / data/live.json, which fed nothing else).**
  While Live is the open tab and the page is visible, the phone itself reads every 10 s: ESPN scoreboard
  (`site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=YYYYMMDD`) + one `summary?event=<id>` per started game with an
  ungraded pick. Stats are read exactly as grading reads them (PTS / REB / AST / made part of 3PT, same feed, same columns), so the live
  number is the graded number. Backup when ESPN fails (6 s timeout, error, bad JSON): NBA.com `cdn.nba.com/static/json/liveData/
  scoreboard/todaysScoreboard_00.json` + `boxscore/boxscore_<gameId>.json` (teams by tricode map, players by normalized name). Both fail ->
  "Live scores unavailable", scores/clocks/stats hidden (never old scores as live). Pauses when hidden or on another tab, polls at once on
  return, stops when no game with a pick is in progress (one wake-up at the next tip). "Updated Xs ago" on the tab. No relay needed:
  ESPN answers browsers directly (CORS check below). `?feed=espnfail|allfail` forces the backup / failure (fixture mode). `data/live.json` is a leftover: nothing writes or reads it.
  **CORS check (2026-11-04, from GitHub's servers, Origin https://msasportas.github.io):** ESPN scoreboard + summary GET ->
  `access-control-allow-origin: *`, cache max-age 7-10 s; OPTIONS preflight -> 403 (so the page sends simple GETs only, no custom
  headers). cdn.nba.com -> 403 to GitHub's servers (browser CORS unknown). **Live-game browser check (11:55 PM, `probe/qa_live.py`, workflow
  qa-live, push to it to re-run):** WebKit (iPhone 13 profile) and normal Chrome loading the PUBLIC site read ESPN every 10 s (scoreboard +
  summaries, 200), Live showed Q3 clocks/scores, "7 / 9.5 pts, 2 to spare", Derrick Jones O4.5 reb HIT mid-game, "Updated 2s ago", no
  console errors. HEADLESS Chrome is refused by ESPN (response without the CORS header): bot filtering, so QA must use WebKit or non-headless
  Chrome, never conclude from headless or curl alone. ESPN live box = grading source; NBA's official box could not
  be reached from any of our machines to cross-check player by player.
- **Discord:** `scripts/notify.py`, secret `DISCORD_WEBHOOK`. Sends NEW PICKS (batched), PULLED (only picks already sent, before tip, with
  the if-bet line), PRICE FINAL, ACTION NEEDED (keys refused / pool low, once a day each), a one-time hello. Never no-pick nights,
  heartbeats, grading or errors. Quiet 12:30-9:00 AM ET. Max 12 messages a day.
- **Debug:** `python scripts/run.py --explain` lists every line (all markets) on the latest reads and the first reason it did not pass.
  Tests: `python -m unittest discover -s tests` (90 on 2026-11-04; `tests/world.py` = fake day from the real probe payloads; `tests/test_qa_failures.py` = QA's regressions). Env: `PC_NOW`, `PC_DATA_DIR`, `PC_ODDS_FIXTURE_DIR`, `PC_ESPN_FIXTURE_DIR`.

