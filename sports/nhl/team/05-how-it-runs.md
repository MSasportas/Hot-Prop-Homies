## 5. How it runs
- `scripts/run.py` is the only entry point; each run decides what's due: stats build, slate, odds pull A/B/C,
  lineup check (Daily Faceoff, within 3h of puck), re-evaluate picks, lock at puck drop, grade finished games,
  rebuild `data/record.json`, write `data/status.json`. Safe to run twice; writes are atomic. Stdlib Python 3.12.
- **Timer:** GitHub's cron barely fires for this repo (once in ~4 hours on day 1), so `.github/workflows/nhl-run.yml` is a
  self-dispatching chain: each run loops `scripts/loop.sh` ~50 minutes (`scripts/cycle.sh` every 10 min from
  8 AM to 3 AM ET, every 30 min otherwise) and then starts the next run via workflow_dispatch. Hourly cron and any
  push to scripts/, config/ or .github/workflows/ (re)start it. Commits only when data changed (heartbeat every
  20 min) to stay under Pages' ~10 builds/hour. Off switch: commit `config/stop_timer`. Details: section 7 risks.
- **Is it alive?** `git pull` and read `data/status.json`: `finished_at` should be < 30 min old (8 AM-3 AM ET);
  `runner.chain_link` increments each hand-over; `steps` show what ran; `keys` show credits per key (never keys).
  Chats can't see Actions history, Secrets or the live link; the public Actions page can be read with WebFetch:
  https://github.com/MSasportas/Hot-Prop-Homies/actions
- **Restart a dead chain:** push any commit touching `scripts/`, `config/` or `.github/workflows/`.
- **Record guard:** every cycle runs `scripts/guard_record.py --history` after pulling and again just before pushing:
  every committed version of `data/record/events.jsonl` must be a byte-exact prefix of the next. If not, the cycle
  pushes NOTHING and the page soon says "Updates have stopped". Repair: a fix commit on top does not clear it (the
  edited version stays in history); only a force-push that removes the bad commit(s) does, restoring the last good
  log. `python scripts/run.py --rebuild-record` regenerates the derived Record views. Only the timer writes
  `data/record/`. No chat ever edits it.
- **Customer-ordered reset (only exception to append-only):** a reset is accepted by `guard_record.py` only when the old
  Record is preserved byte-exact in the repo. `data/record/resets.json` (append-only list) has an entry
  `{at, ordered_by, archive, sha256, lines}`; the archive file lives under `archive/` and is never rewritten. A
  (old -> new) pair that fails the prefix rule passes iff new is an empty file AND resets.json (read from the newer side:
  the working file, or that commit's tree) has an entry whose sha256 equals sha256(old) AND the archive it names, read from
  the same side, is byte-identical to old. The same rule applies in the HEAD check, the `--history` walk (including the
  cached `.git/pc_record_verified` path) and the `--origin` remembered-Record check (a remembered Record that is a prefix of
  an archived one is fine). Every run also requires: resets.json only ever gains entries (checked across all commits), and
  every archive it names still matches its sha256 in the working tree. Anything else (plain truncation, wrong sha, missing
  or edited archive, shallow clone) is the same breach as before. First use: 2026-10-19, archive `archive/record_2026-10-19/`
  (events.jsonl byte-exact, 82 lines, plus the old record.json view). The page shows one line on the Record view when
  resets.json exists. **Future resets need Matt's explicit order**; no one else may add a resets.json entry.
- **Odds keys:** GitHub secret `ODDS_API_KEYS` (comma-separated), plus optional `ODDS_API_KEYS_2` (2026-10-21: extra keys appended after the first set, so Matt can add a key without re-typing the old ones; key numbers 1..n never move). Never in the repo, page or logs. Rotates when a key
  is out or refused; a refused key is "unknown", not empty. Page warns when the pool is low.
- **Discord notifications:** `scripts/notify.py`, called at the end of `run.py` (never fails or slows a run: 5 s
  timeout, one retry, whole run capped at 14 s). Webhook = GitHub secret `DISCORD_WEBHOOK` (the script reads it from env `DISCORD_WEBHOOK_URL`), passed to the loop step
  in `run.yml` like `ODDS_API_KEYS`; env only, scrubbed from stdout/files, never in state; unset or empty = does
  nothing. Sends only: NEW PICKS (one batched message per cycle, 8 lines then "+N more"; parlays included; each pick
  once, a price move or Early -> Lineup confirmed never repeats), PULLED (only picks already notified, before puck),
  ACTION NEEDED (keys refused, pool low/empty: the page's sentence, once per ET day each), a one-time hello. Never
  no-pick nights, heartbeats, grading, errors. Quiet 12:30-8:00 AM ET (held items go out at 8 if still ahead). Max 6
  messages per ET day. Message format (2026-10-18): bold bet line, game · time · lineup state, "We say X% to hit · price
  needs Y%", "Why:" (page reason minus its first sentence), parlays as bulleted legs, footer "Bet only at these
  prices or better", link last and never cut (blocks dropped to fit under 1,900 chars). State `data/state/notified.json` (ids and timestamps only; marked only after a 2xx; 429/5xx =
  retry next cycle). Tests: `PC_DISCORD_FIXTURE_URL` posts to a local server; in `PC_NOW`/`PC_DATA_DIR` mode nothing
  ever reaches Discord without it. Matt adds the secret: repo Settings > Secrets and variables > Actions > New
  repository secret, name `DISCORD_WEBHOOK`, value = the Discord channel webhook URL.
- **Sides and totals tracking (2026-11-03, Matt: "track sides and totals from all the same books"):** soft step `featured` (`scripts/featured.py`, after `market_menu`).
  Whenever a shots read (A, B or C) lands for an unstarted game without a snapshot, ONE bulk call (`odds.Client.featured_odds`, feed `/odds`, markets h2h,
  spreads, totals, bookmakers = Hard Rock + `ops.consensus_books`, one billed region) snapshots every unstarted game on the slate: ~3 credits per call
  whatever the game count (ledger pull `F`); games with the same start share a call (~9 calls on an 11-game night, ~25-30 credits). Skips when today's
  budget would not cover the shots reads still due (3 per game ahead). File `data/featured/<slate>.json` {done ["gid:pull"], snaps [{at, pulls, missing,
  cost, games {gid: {away, home, start, books {book: {market: {last_update, outcomes [{name, price, point}]}}}}}}]}. Never picks, the Record, the page,
  Discord or status picks; a failure is a `warn`. Results: final scores from the NHL API at analysis time. Tests `tests/test_featured.py`.
- **Checks done mark (2026-11-02, Matt):** each unstarted game in the page's game list gets `reads_done` (slate.json games[]) once no read that
  can make a pick is still coming: the 45-minute read returned shots with the other books (tier 2+; tier 1: the 90-minute read), or the last
  read's window closed (10 min before puck). Rule: `odds.shots_reads_done`; set in `run.py` facts only when Gap + Guard is active, keys can read
  and this run's `gapguard` step did not fail (so the mark never shows before that read was judged). Page: row dimmed, line
  `✓ Checks done · no pick coming` (or `· prices final` when it holds picks). Display only; Daily Faceoff can still pull a pick. Tests: `tests/test_reads_done.py`.
- **Game list status (2026-10-18):** each unstarted game on the page shows, per team, lineup (confirmed / not set / not checked
  yet, from `data/state/lineups.json`) and the starting goalie (confirmed / expected / not posted, from `scripts/goalies.py`,
  Daily Faceoff starting-goalies page, one read per cycle, `data/state/goalies.json`, written only when it changes). Display
  only, no pick depends on it. Verified live 2026-10-18 (status ok, real names on the page). Page text: `lineup later` /
  `lineup not out` / `✅ lineup`, then `G <Last> ✅` / `G <Last> (likely)` / `G not posted`.
- **Team logs (2026-10-18, item 17; internal: never on the page, the Record or Discord; "soft" steps in `run.py`, a
  failure shows as `warn` in status.json steps and never fails the run):**
  `shadow` (after grade) -> `data/shadow/<slate>.json` (`scripts/shadow.py`): one row per game x market x player x line for
  every two-way line in `data/odds/`; `open` = first pre-puck read, `close` = last pre-puck read (prices, de-vigged fair
  over, the engine's own model chance of the over before blend, blended chance each side, lineup + goalie state), `ctx`
  (home, team/opp, position, history, thin, back-to-back, rest days, TOI last 5 / season, start), `result` (boxscore as
  grade.py reads it; W/L/PUSH/VOID per side). Open/close never written after puck. Saves rows use `model.goalie_prob`
  (team-level, assumes that goalie starts). Backfill: `scripts/shadow_backfill.py FROM TO` (model from prior games only;
  check: 13/13 Record shots picks match). Done for Oct 12-17; run it for Oct 18 once final.
  `lineup_history` (after lineups) -> `data/state/lineup_history/<slate>.json`: per team, first page dated today
  (`first_today_at`) and last page before puck, incl. Daily Faceoff units (`groups`: f1-f4, d1-d3, pp1/pp2, pk, g; kept
  by `lineups.parse_page` from Oct 18 on). Written only on change. Backfill from git: `scripts/lineup_backfill.py`
  (needs full history; done Oct 12-17, no `groups` in those).
  `market_menu` (after odds) -> `data/state/market_menu.json`: once per ISO week, one event-markets call (~1 credit,
  ledger pull `M`) listing every market key Hard Rock posts for NHL, first/last seen. Skips if budget is tight.
  **Other books (2026-10-19, Researcher Q1):** every price read asks `bookmakers=hardrockbet` + `ops.consensus_books` (9: DK,
  FD, MGM, Caesars, ESPN, BetRivers, Fanatics, Pinnacle, BetOnline; max 9 so the list stays <= 10 = one billed region = same
  credits as Hard Rock alone; ledger uses the feed's `x-requests-last`, fallback = markets returned x regions, never x books).
  Hard Rock stays THE book: a fetch's `markets` is Hard Rock exactly as before; other books sit under `others`
  {book: {market: {last_update, outcomes}}} (pid-matched like Hard Rock; no `others` key = Hard Rock-only read). Engine, page,
  Record and status read `markets` only (byte-for-byte test: `tests/test_consensus.py`). Cost catch: a market only another
  book has IS billed, so a retry of a market Hard Rock had not posted asks Hard Rock only (max ~1 extra credit per game-market
  per day, e.g. saves at B). Shadow rows (open/close) add `cons_books`, `cons_stale_books`, `cons_fair_over_med/_mean`
  (proportional de-vig), `pin_fair_over`, `hr_vs_consensus` (HR proportional fair over - median), `best_over/_under` + `_book`;
  close adds `cons_move` and `stale` (HR prices unchanged since the previous read while the median moved >= 0.03); each stale
  read is kept in the row's `stale_events`. Market menu stays Hard Rock only.
- **Doc fix (2026-10-19):** in the "Other books (2026-10-19, Researcher Q1)" bullet and the Files bullet: it says "9 books" / "9 other books".
  We ASK for 9 (`ops.consensus_books`, max 9 so the list stays <= 10 = one billed region), but only 6 books actually return data
  for NHL shots: fanduel, betonlineag, draftkings, betmgm, espnbet, pinnacle. williamhill_us (Caesars), betrivers and fanatics
  return nothing. Any "9 books" in docs means "asked", never "counted". Paper counts only books that returned fresh two-sided prices.
- **Books swap (2026-10-23, Matt: "replace the 3 dead ones with historically sharp books"):** `ops.consensus_books` is now draftkings, fanduel, betmgm,
  espnbet, pinnacle, betonlineag + **lowvig, novig, prophetx** (replacing williamhill_us and fanatics, which The Odds API lists as paid-plan-only keys, and
  betrivers, which sent no NHL shots). Still 9 asked + Hard Rock = 10 = one billed region = no extra credits. **Unverified until the first read** that the three
  new keys return NHL shots (a silent book costs nothing); check `others` in `data/odds/<date>.json` and the shadow `cons_books`. Exchanges (novig, prophetx) can
  be thin or stale: the existing freshness, two-sided and hold 0-15% rules apply, the median limits one odd book, and a book that proves noisy comes out
  (a section 8 entry). Next candidates if one is silent (all keys from the-odds-api.com bookmaker list): bovada, betanysports, kalshi, matchbook. Never
  go past 10 books a request (a second billed region).
- **DraftKings button OFF 2026-11-03 (Matt): `odds.LINK_OTHER_BOOKS = ()`, `bet_links` skips DK. DK paid worse than Hard Rock on all 34 of our graded picks it had (+7.2u at Hard Rock vs +3.0u at DK) and beat the ex-DK market fair on only 2% of its sides with no edge (session log). Hard Rock button only. DK stays a consensus book.** - **Bet-slip links BACK 2026-11-02 (Matt tested on his phone: this format fills the Hard Rock slip).** `ops.odds_links` true again (B/C reads only, same credits). Hard Rock: the feed's `app.hardrock.bet/?deep_link_value=betslip/<19-digit id>` only opened the app; we take the id (`odds.hardrock_id`) and build Hard Rock's own share format `https://share.hardrock.bet/Pt0T/bet?deep_link_value=hardrock://betslip/<id>` (`odds.hardrock_slip`; several ids comma-joined = a parlay slip, for when parlays come back). DraftKings: its outcome links are now kept too (`odds.LINK_OTHER_BOOKS`), host must be `sportsbook.draftkings.com`, shown with DK's own price (UNVERIFIED on a phone until the first DK link comes back; if DK's link only opens the app, drop it the same way). Links come from the NEWEST odds read (`odds.bet_links`, `slate.picks[].links` = {hardrock {id,url}, draftkings {url,price}}), not from the Record, so a pick flagged before links were on still gets them. Page: two short buttons "Hard Rock +115" / "DraftKings -110" on open picks only (not pulled, graded, locked or stale page). Discord: `[Hard Rock +115](<url>) · [DraftKings -110](<url>)` masked links, never a bare URL (Matt: no huge links). Tests `tests/test_links_probe.py` (SlipFormat, end to end).
- **Bet-slip links REMOVED 2026-10-26 (superseded 2026-11-02, see above) (Matt: the link opened the Hard Rock site but did not add the bet to the slip).** `ops.odds_links` = false (not requested), page button and Discord `Bet slip:` line deleted; old Record `shown` events may still carry a `link` (append-only, unused). Do not rebuild without a link format that fills the slip. Notes below are history.
- **Bet-slip links, team pill, all-books probe (2026-10-25, Matt):**
  (1) `Client.event_odds` adds `includeLinks=true` on B and C reads (not A; `ops.odds_links` false switches it off); a failed OR empty read with it is asked again once
  without it (never an unreadable 200, which was probably billed). Only Hard Rock's outcome links are kept (`odds.safe_link`: https, <= 590 chars, no whitespace,
  control, bidi or `< > " ' \\`), only on B/C rows; other books' links are never stored. The flag event carries `link` (flags only), the pick body freezes it in the
  Record `shown` event, slate.json has `link`, the page shows a "Bet on Hard Rock" button (not for pulled, locked, graded or stale picks), Discord adds `Bet slip: <url>`.
  **Unverified until the first live B read** whether Hard Rock player props come back with links and whether credits per read stay the same (check `data/odds/<date>.json`
  outcomes for `link` and the ledger cost per fetch); no link = no button, nothing breaks. About +0.4 MB/day of odds data if links come.
  (2) Page: the player's team is a pill first, like Discord ("[COL] @ DAL" away, "[COL] vs DAL" home).
  (3) `scripts/book_probe.py`, a ONE-TIME soft step: no `bookmakers=` filter, `ops.book_probe.regions` (default us, us2, us_ex, eu, uk), about 5 credits (ledger pull "P"),
  for one game 35-120 min from puck after pull A, budget-guarded, 3 tries. Writes `data/state/book_probe.json` (per book: two-sided pairs, players, lines, hold, age,
  gap to Pinnacle) and `book_probe_pairs.json.gz`. Used to choose the sharp-book list (item 24). Research only.
- **Points behind the scenes (2026-10-28, Matt; replaces saves):** watch track `points` in `ops.gap_guard.watch` (`market: points`, `lines: "any"`, `offsets {"*": 0.0}`, `from_slate` 2026-10-28), same machinery as the saves track below: log in `data/paper_watch/points/`, page tab **Backstage** reads `data/paper_watch/points/summary.json`, never the Record, Discord or status.json. Skater eligibility (not the goalie gate): >= 10 games, not sitting, lineup rules as shots. B and C ask points at tier 3+ (~1 credit a game per read, what saves cost); A stays shots. Model = `model.py` points (own calibration table, offset 0 here, 20% weight, can only veto). Tests: `tests/test_points_watch.py`.
- **Saves behind the scenes (2026-10-25, Matt; STOPPED then REMOVED 2026-10-28: Matt said remove anything for saves. Deleted: the track, the saves code (goalie model, confirmed-starter gate, saves pulls, `saves` market), its tests, `data/paper_watch/saves/`, saves prices in `data/odds/` and `data/shadow/` through Oct 27, the saves research scripts. Kept: `research/data/hist_addon_2026-10-19_h2h_saves.tgz` (also holds the moneyline data), Daily Faceoff goalie status for the game list. The text below is history, not live):** watch track `saves` in `ops.gap_guard.watch` (`market: saves`, `lines: "any"`, `offsets {"*": 0.0}`,
  from slate 2026-10-25). `paper.py` swaps `MARKET` with `_LOG` for the track, so the exact live maths runs on Hard Rock saves into
  `data/paper_watch/saves/` (events, summary with every night, cursor). Saves only: the model is `shadow.model_over` (team-level), eligibility =
  Daily Faceoff lists that goalie as CONFIRMED starter (`paper.goalie_starts`, last name + first initial), a flagged goalie is pulled "not the
  starter" if another goalie is confirmed. Odds: `odds.paper_markets(cfg, slate)` = shots + watch markets; B and C ask saves at tier 3+ only (about
  +1-2 credits a game), A stays shots. Page: third tab **Backstage** (`#backstage`) reads `data/paper_watch/saves/summary.json`: W-L, units, avg
  CLV, tonight's flags and vetoes, every past night. Never the Record, Discord or status.json. Tests: `tests/test_saves_watch.py`.
- **Gap + Guard (live from 2026-10-20).** `scripts/paper.py` is the single source of the maths and writes the research log
  (`data/paper/`); `scripts/engine.py` turns each flag into a Record `shown` event (`pick.gg_id` = the flag id) with the
  price frozen, then looks after it (state, pull, lock). Spec: section 4. Config `ops.gap_guard` {active, live_from
  "2026-10-20", checkpoint "2026-11-02", thresholds}; nothing is shown or appended for a slate before `live_from`
  (`common.gap_guard_active`, enforced in both paper.py and engine.py). `data/rules.json` carries the page's numbers under
  `values.gap_guard` (never the frozen offsets).
- Research log files and guard: unchanged from the old paper bullet (events.jsonl, summary.json, cursor.json; `guard_paper.py` in
  `cycle.sh`; `paper.py` never imports `record`). Event types: flag, veto, capped, pull, close, grade.
- `--explain` prints, for each unstarted game's latest 90/45-minute read, every shots side with books, market fair, gap EV,
  final EV and the first reason it did not pass ("PASSES BOTH CHECKS" for the ones that do). Writes nothing.
- Page: each pick shows player, bet, Hard Rock price (frozen, with its read time and "bet at this price or better"), gap vs
  market with the books count and market fair, "Model agrees · We say X% · price needs Y%", the settled chip (Early / Lineup
  confirmed / Goalie confirmed, or Locked) and time to puck. Empty state: "No picks yet today" plus the next read time and
  the real reason ("108 lines read, none cleared both checks."). Stale and low-credit warnings unchanged. The paper section, the
  paused banner and the goal-watch list are gone. One rules sheet (the 9 lines in `RULES`; that page was the retired `sports/nhl/index.html`), numbers from rules.json.
- **Discord (v3.0, replaces the older Discord and PAPER wording in this section):** cycle, 8 blocks then "+N more"; each pick once), PULLED (only picks already notified, before puck), ACTION NEEDED (keys refused, pool low/empty, once per ET day each), a one-time hello. NEW PICK block = bold bet line `**P. Name OVER 1.5 shots +100**`, `CAR @ PHI · 7:00 PM ET · ⏳ Early` (or `✅ Lineup confirmed`), `Gap +5.7% vs market, we say 53%, price needs 50%`; footer "Bet only at this price or better. If Hard Rock shows worse, skip it." and the link last, never cut. Never: no-pick nights, heartbeats, grading, errors, vetoes. Quiet 12:30-8:00 AM ET (held items go out at 8 if still ahead). Max 6 messages per ET day. Delete "parlays included", "Why:" and "Bet only at these prices or better". State `notified.json` keys: picks, pulled, sent, action, hello.
- **Pull advice + Price final (v3.2, 2026-10-21):** `paper.at_your_price()` adds `now_price`, `yours_ev`, `yours_gap_ev`, `yours_pin_ev`
  (at the FROZEN price, on the pulling read) to research-log pull events; `engine.advice()` writes the Record `pulled` event's `reason`
  (what happened) and `if_bet`. slate.json `price_final` = flag has a close from a read <= 45 min before puck (`engine._is_final`).
  Discord: PULLED lists each with its `if_bet` line ("Don't bet these now"); ✅ PRICE FINAL once per told pick; a pick first shown at
  the last read says "✅ Price final" in its NEW block. **Max 12 messages per ET day; FINAL pings only while < 9 sent** (replaces the 6/day
  wording above). `notified.json` gains `final`.
- Tests: `python -m unittest discover -s tests`, 394 tests (2026-11-04) (`tests/test_live_picks.py` end to end; `tests/test_paper.py` research-log maths; `tests/fixtures/paper_oct19/` = real Oct 19 reads).

- **Files:** the root `index.html` (the only page; reads `data/slate.json`, `data/record.json`, `data/rules.json`), `data/odds/<date>.json`
  (every price pulled: Hard Rock in `markets`, 9 other books in `others`; ~10x bigger: ~1.5 MB on a 16-game night, ~2.5-3 MB
  with C on every game, ~250 MB a season in the working tree; git-compressed ~60 KB/day. Gzip/rotate old days before ~Dec:
  Pages' 1 GB site limit and full-history checkout), `data/shadow/` (shadow log), `data/state/` (stats store, schedule,
  credits ledger, lineup history, market menu), `tests/`
  (`python -m unittest discover -s tests`, 282 tests; `tests/replay_day.py` replays a day).
- **Debug:** `python scripts/run.py --explain` shows why each line did or didn't qualify. Test env vars: `PC_NOW`,
  `PC_DATA_DIR`, `PC_ODDS_FIXTURE_DIR`, `PC_LINEUP_FIXTURE_DIR`, `PC_NHL_FIXTURE_DIR`. Never test against the live data/.

