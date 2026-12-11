## 7. Known gaps and risks
1. **Edge vs the book is unproven.** The model is calibrated (backtest 2025-26: stated 70-75% hit 72.1%), but at
   -200-or-better prices the book's fair chance is under ~63%, so a pick needs the model to beat the book by ~11-15
   points. On the first live game (CAR@PHI, Oct 11) 0 of 64 sides qualified. Expect empty or thin nights. Judge
   criterion 3 against criterion 1 at the first weekly review using `data/odds/` (how many lines came close, and
   did prices move toward our side). Don't loosen without the sample rule.
2. **Timer chain:** holds one runner around the clock (~1,440 min/day, free on public repos). GitHub's terms
   discourage disproportionate/always-on use; moderate risk. If the chain dies and the cron doesn't fire, the
   page says "Updates have stopped" until a push. Safer variant needs Matt: an outside scheduler (e.g. cron-job.org)
   calling workflow_dispatch with a fine-grained token, one cycle per run. Revisit if cron starts firing reliably.
3. ~~`toi_drop_sec` twitchy~~ Closed 2026-10-18: it removed 84 over sides in week 1 and 0 would otherwise have qualified.
4. **Lineup confirmation depends on Daily Faceoff, and it often never confirms (top build item).** Oct 17: 14 teams
   (incl. CBJ, CHI, PIT, VGK) never got a page dated today by 20 min before puck, so 2 of 4 qualifying sides stayed
   Early and missed the 0.03 bar, and 1 more (gap > 0.15) needed a confirmed lineup. Lost picks, not a bug. Next build:
   free fallback from NHL play-by-play `rosterSpots` ~20-30 min before puck. Needs a re-pull timing check before shipping.
   Daily lineup-history file: built 2026-10-18 (section 5, team logs), backfilled Oct 12-17.
5. No verified free injury source; no free opponent-adjusted ranks (model uses raw opponent shots/goals allowed).
6. The NHL schedule time is used for lock (it can be ~10 min before actual puck drop): conservative.
7. Name matching: exact, or last name + first initial; unmatched names are listed in `status.json` and skipped. First names go
   through a fixed transliteration list first (`names._FIRST_ALIAS`, 2026-10-22: Yegor = Egor fixes Chinakhov). Still unmatched by
   design: Elias Pettersson (two on VAN, never guessed); players not on the NHL roster (e.g. Seth Jarvis Oct 22, Zucker Oct 21).
8. QA minors open: slate `goalies_at` always null (engine.py, page skips it; 2026-10-25); R4 null-price pick renders as "—"; R6 chain recovery depends on the cron. Fixed 2026-10-12
   (QA round 2): R1 days left capped at the 1st; R2 rules sheet; R3 refused keys show "keys_refused"; R5 cycle runs
   `guard_record.py --history` after each pull (a force-pushed rewrite is caught only by a runner that saw the
   old Record, i.e. within one ~50 min run).
9a. **Closing read budget (fixed 2026-10-20):** C for every game used to need 3 credits per unstarted game left in today's budget,
   ignoring A/B already paid, so Oct 19's 7 PM games got no C. Now `odds.c_for_every_game` counts only B + C still owed.
   Open minors: it does not count a pull A still owed (Hard Rock posts late; can only under-reserve, never overspend);
   `scripts/market_menu.py` still uses a flat 3 per game reserve.
9. If a cycle pulled prices but its push failed, that cycle's credits are spent again next cycle. Rare.
9b. **Refused odds keys (fixed 2026-10-28):** a 401 key was re-asked every cycle and stamped a false "The odds feed did not answer." in
   `odds_day.json`, so the timer committed (and Pages rebuilt) every 10 min. Now a refused key is re-asked at most hourly (`odds.INVALID_RECHECK_MIN`)
   and only a real non-answer sets `last_fail_at` (`Client.refresh_failed`). Open minors (QA): while a game has no matched event the full refresh
   still asks every key every 30 min; 429-limited keys are re-asked every cycle (not saved as limited).
10. Discord: `notified.json` lives in the repo, so a cycle that fails after sending (run/push failure resets data/ to
   origin) can re-send that cycle's batch once. Rare, accepted. A webhook deleted in Discord gives 404: silently
   retried each cycle, no alert. Quiet hours also hold hello and action messages.
11. Regular season only; playoffs say "Only regular-season games are covered."
12. ~~Empty state promised "Next price check" with no keys~~ Fixed 2026-10-18 (run.py, 2 tests).

14. ~~Late night, the "Not covered tonight" banner names teams whose game already started; strip wraps to 2 lines~~ Fixed 2026-10-25 weekly (banner lists only unstarted games, strip one line, warnings first). Still open: one-sentence reason
    would show no reason (engine never makes one).
15. (2026-10-18: pull C now runs for every game at tier 3+ when the budget allows (live picks only at tier 2), so every shots line gets a close ~45 min out; the shadow log
    measures CLV on every line.) Closing-price check is weak: most picks get no price pull after they're shown (13 of 18 "flat"). Week 1: 3 moved
    toward us, 2 against, avg +0.5 pts toward us. Re-pricing every shown pick at C would cost credits; pool is 478
    (allowance ~5.2/game), so not now. Revisit when keys reset Nov 1. **Closed 2026-11-01 weekly:** C runs on every game at tier 4, so 29 of 35
    picks Oct 20-31 got a later 45-min read (the other 6 were first shown at it); pool 4,491 after the reset.

16. **Market focus tickets (2026-10-18), in order.** (a) DONE 2026-10-18 (`scripts/odds.py` `markets_for`, tests updated, 221 pass; no QA browser pass needed, no page change): points no longer
    pulled; B pulls shots + saves at tier 3. Still open: re-price every shown pick (item 15). (b) Saves
    model: needs goalie game logs (NHL stats API, free; skater/team files hold none) plus team shots-against; use
    `scripts/goalies.py` for the confirmed starter. Saves needs only the goalie confirmed, not the full lineup, so it
    dodges item 4. Log saves lines every game from pull B so the sample builds (only 33 two-way lines so far). (c) Shots:
    keep the lineup fallback (item 4) top priority, it is what costs shots picks. (d) Re-check at the first weekly review
    after 50 graded shots legs: is the second market earning its credits; if not, shots alone.
    Evidence behind the choice (Oct 12-18 odds log, Hard Rock): shots 1,233 two-way lines, 4 lines (1.5/2.5/3.5), hold ~7.6%,
    8-5 +0.82u, under 1.5 5-2 +1.96u, under 3.5 1-2 -1.44u (priced near -200). Points 924 lines, 94% on the 0.5 line,
    hold ~7.1%, 3-2 -0.14u, and it needs confirmed lineups (power-play units), the thing that fails most. Goals: one-sided
    prices, no de-vig, high hold. Not in our feed or log, so unverified: assists, blocks, PP points, alt shots, sides, totals.
    Saves as #2 is a judgment, not a result: 0 graded legs. Status 2026-10-18: saves lines now go to the shadow log every
    pull B with the existing team-level `goalie_prob` (no new saves model yet; Oct 12-17 backfill has 33 graded saves lines).
    Tools research (2026-10-18): no new source needed for saves. The NHL stats API we already use returns goalie game rows
    (`api.nhle.com/stats/rest/en/goalie/summary?isGame=true`: saves, shotsAgainst, gamesStarted, timeOnIce; tested live) and the
    boxscore has a `starter` flag. Optional later: MoneyPuck free downloads (shot-level xG, goalie games; non-commercial, credit
    MoneyPuck anywhere shown, no scraping beyond listed files) for shot quality. Skip: paid odds/stat APIs, public repos (none
    beat what we have, mostly xG/R packages). RotoGrinders mirrors Daily Faceoff lines + PP units: a possible lineup fallback,
    terms and JS-vs-HTML unchecked.

13. **ROI (2026-10-18, 18 singles + 7 parlays):** singles 61% vs 58% needed, +0.96u (+5% ROI); parlays -4.45u. Higher-edge
    picks did not hit more (edge 2-3 pts: 6-3; 3-4.5: 3-3; 4.5+: 2-1), so stake sizing by confidence waits until
    ~100 graded legs show the ranking sorts winners. 20 of 22 picks are unders; model sits 12-19 pts off the book on
    every pick (risk 1 above). Weekly review: track parlays after the fix, and edge-bucket hit rates for sizing.

17. **Edge study (team meeting 2026-10-18, DS + Sharp). Read before any rule change.** Shadow-graded 742 two-way Hard Rock shots
    lines Oct 12-17 (48 games), model rebuilt with only prior games (matches the Record on all 13 picks). Six nights = leads, not results.
    - Hard Rock puts the vig on the over: all overs 46.2% hit, -13.8% ROI; all unders 53.8%, +0.2%. Hold ~7.9%. No blind rule clears break-even.
    - Model has some real information (ranks players better than the book on every line; regression weight 0.68, CI 0.01-1.36;
      log loss 0.6852 vs book 0.6903, CI includes 0). But hit rate does NOT rise with the gap: gap 0-0.03: -5.7% ROI (n 254);
      **0.03-0.10: ~+12% (n 355, CI +1.6 to +23, found after looking = hypothesis)**; 0.10+: -6 to -20% (n 100). Current rules only
      bet gaps ~0.135+, the zone that lost. Early unders can never qualify (0.03 early bar needs gap > 0.15, which needs a lineup).
    - Prices move toward the model: +0.58 pts avg on 347 re-read lines, larger with larger gaps (16.5% of the gap). Real, but
      Hard Rock's own close is over-biased, so it is not proof of profit.
    - The 12-19 pt gap on every pick is mostly built in by the filter (0.6 blend + vig + margins), and it bets a 7.9%-hold book is
      wrong by 15 pts, almost always on the under: treat as a red flag (likely level bias), not insight.
    - Saves: 33 lines, model worse than book. Nothing to say yet.
    - Lineup history is rebuildable from git history of `lineups.json` (161 versions): 78/100 team-games got a page dated that day,
      61 by 20 min before puck. Regulars (last 3 games, steady TOI) missed 0.8% (a miss is a void, not a loss).
    - Time to detect a 3-pt edge: Record picks only ~750 nights; **model's side on every line ~15-20 nights**; CLV 3-5 nights (already seen).
    **Plan (Sharp's gates):** (1) Shadow log: every night grade the model's side on every two-way shots line priced -200 to +120,
    by gap band and side, at posted price, internal file only (never the Record). (2) Closing shots pull ~20-25 min before puck
    for every game (~1 credit each), CLV on every line. (3) Daily lineup-history file. (4) Fit the blend weight from shadow log loss.
    **Gates:** edge = best blend weight on the model >= 0.3 and beats book log loss on >= 1,000 lines; no edge = weight <= 0.1.
    Go = mean CLV > 0 (t >= 2) and ROI >= 0. **Kill rule: at 100 graded shots picks or Nov 30, if CLV <= 0 and ROI <= 0, shots go
    logged-only and the page says "no proven edge".** No value change until the shadow sample decides (gap band, de-vig on the over,
    blend weight are the candidates). Traps (not now): early-regulars rule, staking by edge, extra re-prices, threshold tuning on 13 picks.
    **Status 2026-10-18 (Builder):** plan items 1-3 built (section 5, team logs): shadow log live each cycle + backfilled
    Oct 12-17 (751 shots, 33 saves, 850 points lines; shots results and model match the DS study exactly), C for every
    game, lineup history. Plus a weekly Hard Rock market menu. Item 4 (fit the blend weight) is the DS's, from `data/shadow/`.
    The DS method is ported to `scripts/shadow_backfill.py`.
18. **Rules v2.0 forward gates (Sharp, 2026-10-18).** Judged on the shadow log (the v2.0 bet on every line, not only page picks).
    - **Kill** = ROI <= -5% at 300 shadow bets, or <= 0% at 600, or open-to-close CLV < 0 at t <= -2 → page back to logged-only
      (50-leg pause stays on page picks).
    - **Confirm (~Oct 30):** 400 shadow bets ROI > 0 and mean CLV >= 0 → keep, consider 10/night.
    - **Strongly profitable (~mid-Nov):** 1,000 shadow bets ROI >= +5% with 90% lower bound > 0 → revisit parlays and edge cap.
    - **Stop doing:** proportional de-vig, gaps >= 0.05, 3.5 line, re-slicing Oct 12-17 (frozen; new variants forward only),
      mid-test value changes.
    - Builder replay (approximate: engine rules on every Oct 12-17 Hard Rock read, lineups unknown, missed-last-game players
      left out): 42 shown (6, 9, 4, 10, 4, 9 a night), 8 pulled, 21-13, +3.24u (+9.5% on 34 graded). In-sample, not evidence.

19. **Historical backtest, PRE-REGISTERED 2026-10-19 9:31 AM ET (commit 79d745c), before any historical price was looked at.** Matt gave a
    historical-odds key (The Odds API, 20,000 credits; held only in session scratch, never in the repo, secrets, page or logs).
    Probe: Hard Rock 2025-26 NHL shots props exist (10 credits per market per game snapshot). Model params were fit on 2024-25
    and the v2.0 rules on Oct 2026 lines, so the 2025-26 season is out of sample for both.
    - **Frozen hypotheses** (exact current code/config, no tuning): H1 v2.0 as in config; H2 rule A (no edge cap, lines 1.5/2.5/3.5,
      no caps); H3 v1.0 (expect a loss); H4 blind unders 1.5+2.5 in -200..+120 (baseline); H5 model vs over-hold-de-vigged book log loss.
    - **Prices:** primary = Hard Rock snapshot 45 min before puck (our pull C); secondary = 1 PM ET snapshot (our pull A) for a
      sample, for CLV. Graded 1u flat at that price; regulation + OT, no shootout; no ice time = void.
    - **No leakage:** model state for each game built only from games strictly before that date; no closing price, result, lineup
      or later stat used in a projection; stat corrections ignored. No historical lineups exist, so v2's early bar is the honest test.
    - **Primary success:** H1 full-season ROI >= +3% with 90% lower bound > 0 (game-clustered bootstrap), and positive in at least
      4 of 6 months. **Fail:** H1 ROI <= 0: v2 goes back to logged-only on the page and the edge question restarts.
    - **New ideas** (anything: subsets, home/away, rest, saves models, de-vig/blend variants): walk-forward only. Fit on months
      up to m, test on m+1, rolling. **Lockbox:** Mar 1-Apr 2026 games are not scored for any new idea until its rule is frozen
      and logged here. Count every variant tried; report the multiple-testing view.
    - **Budget:** max 18,000 credits, 2,000 kept in reserve. Order: shots at -45 min for all 2025-26 regular-season games;
      then saves at -45 min for a sample; then 1 PM shots for a sample (CLV). Raw historical data stays in session scratch (not
      committed); summaries and the scripts' method go in this file.

20. **Backtest result (2026-10-19): v2.0 FAILS the pre-registered bar. Picks are PAUSED (`ops.pause.active`).** 16,818 credits;
    1,287 of 1,312 2025-26 games with Hard Rock shots, 18,383 two-way lines, 0.7% names unmatched (two Elias Petterssons on VAN;
    Chinakhov spelling, also live). Production engine read-only, prior-game rows only; 6 lines checked by hand; replica = engine picks.
    | Hypothesis | n | ROI | 90% CI | months > 0 |
    |---|---|---|---|---|
| 2026-10-20 (CEO, Matt; Builder) | **v3.1: per-game (2) and nightly (3) caps removed.** Every leg that passes Gap + Guard is shown, ranked by final EV, in the Record and Discord. 1 side per player stays (you can't bet both sides). Page rules sheet reworded | Matt: "The limits I don't like. At the very least they should track all picks even if they exceed the limit." The product spec is every qualifying leg, ranked; the caps were exposure limits, not evidence-based | No picks shown under v3.0 yet (first live slate tonight); Nov 2 checkpoint now judges every passing leg |
    | H1 v2.0 uncapped / capped (live caps) | 3,918 / 1,198 | -2.7% / -6.1% | -5.2..-0.2 / -10.3..-1.9 | 1/7, 2/7 |
    | H2 rule A | 4,774 | -1.4% | -3.5..+0.8 | 2/7 |
    | H4 blind unders 1.5+2.5 | 13,427 | -6.3% | -7.7..-4.9 | 0/7 |
    - H5 log loss: proportional book 0.6814 < model 0.6832 < over-hold book 0.6836. The model is WORSE than Hard Rock (CI +0.0005..+0.0032).
      Model leans under by 1.5-2.5 pts on listed lines (1.5: says 53.2% over, actual 55.0%). That lean is where "under edges" came from.
    - Over-hold was NOT structural: share of hold on the over 0.52 for the season (Oct .45, Nov .58, Dec .38, Jan .29, Feb .33, Mar .80, Apr .75).
      Oct 2026's week was noise. Proportional de-vig is the better book estimate.
    - Hard Rock prices are sticky: 81% of lines unchanged 1 PM to -45 min; 2.9% of the model-book gap closes (t 2.0): real, ~1/20 of the vig.
    - Placebo: shuffled model -5.2% vs real -2.7% (p 0.02): the model has a little information, not enough to beat ~7% hold.
    - Walk-forward Nov-Feb, 11 idea families / 156 variants (rest/B2B, opp suppression, lines, TOI trend, PP role, edge band, price band,
      fitted blend, saves): every family negative out of sample; best -0.2%. Fitted blend gives the model ~0.1-0.4 weight.
      Frozen candidate (v2 + team on a B2B), lockbox Mar-Apr: n 268, +2.4%, CI -6.8..+11.4 = noise.
    - Saves (406 lines): model worse than book; walk-forward -4% to -14%.
    **Decision (pre-registered fail rule, CEO 2026-10-19 ~11 AM, before any v2 pick was shown):** no new picks in any market; page
    says "No picks for now: no proven edge." Odds pulls and the shadow log keep running (forward test of the one untested angle:
    Hard Rock's slow prices around lineup/goalie news). Item 18 gates are moot while paused.
    **Before picks return:** a new rule must be (1) pre-registered here, (2) positive walk-forward AND on a lockbox in history where
    testable, (3) then forward on the shadow log. Fix first: refit calibration on 2025-26 listed lines (removes the under lean),
    proportional de-vig, blend weight fitted walk-forward. Do not spend more historical credits re-slicing shots main lines.
    Historical key: 3,182 credits left (session scratch only). Raw data and scripts were in session scratch (not committed).
21. **Gap + Guard (LIVE since slate 2026-10-20; was a paper test).** STATUS 2026-10-19: Matt ordered "there should only be one
    version, the gap + model part". The CEO unpaused it as THE engine: real picks on the page, in the Record and in Discord from the first
    slate it covers (2026-10-20). Parlays stay off. v1.0/v2.0 code and rules removed (section 8). Hypothesis, not proven edge:
    the checkpoint is 2026-11-02 and the -10 unit safety pause protects the Record meanwhile. Keep the idea, frozen offsets and the Nov 2
    go / stop bullets below as written (they now judge a live rule: "GO" = keep, "STOP" = the Sharp pauses new picks via `ops.gap_guard.active`
    and logs it in section 8; the "hard stop Nov 23" and "paper only until Nov 2" wording is obsolete).
    Original item text (history):
21. **Gap + Guard PAPER test (Sharp final spec 2026-10-19 ~7 PM; Builder shipped, QA SHIP WITH FIXES (1 minor fixed), pushed 2026-10-19 evening).** Idea: Hard Rock's price sometimes lags the other books'
    consensus; buy only when the gap is >= +3.0% EV with Pinnacle agreeing, and let our model veto. Hypothesis, not evidence. Paper only until Nov 2.
    - **Frozen model offsets (do not change mid-test).** Refit once from the 2025-26 historical bundle (`research/data/hist_2025-26_hardrock.tgz`,
      `work/shots45_lines.jsonl`): Hard Rock shots lines at -45 min, production model from prior games only (`p_over` = engine `model_p_over`, raw,
      before blend), eligible = ok pair, >= 10 games, not sitting, not missed last game, result OK. Offset = actual over rate - mean model over:
      **1.5: +0.0179** (9,892 lines, actual 54.95% vs model 53.16%, SE 0.5 pt; reproduces item 20's "+1.8 pts") and **2.5: +0.0158** (6,610 lines,
      46.04% vs 44.45%, SE 0.6 pt). In-sample on the whole season (a one-number bias correction, not a rule); by month the 1.5 offset ran
      +0.5 to +3.8 pts.
    - **Nov 2 go / stop (CLV-based; ROI is reported, not judged).** Measured gap = a step-1 candidate (flag, veto or capped) with a CLV value.
      GO needs ALL: >= 30 measured gaps; >= 10 graded picks (W/L only); mean CLV >= +2.0% with 80% bootstrap lower bound > 0; >= 60% of CLV
      values positive; picks on >= 50% of nights; population slope > 0 (computed by the DS from `data/shadow/`, `summary.json` leaves it null);
      vetoed gaps do worse than passed ones (else drop the model guard). STOP if ANY: mean CLV <= 0 at >= 25 measured gaps; units <= -8; wins
      z < -2 against the sum of the flags' final probabilities; population slope <= 0 at >= 1,000 lines. Otherwise extend in 7-night blocks;
      hard stop Nov 23: STOP if N < 30. `summary.json` -> `nov2` holds gaps_measured, graded_picks, w/l/void, units, wins_z, CLV stats
      (n, mean, lb80, pos_share) for all measured gaps (headline), flags only and vetoed only, nights, nights_with_flags.
    - Open: no model for a player = no flag (not a veto); `toi_drop` is not applied (spec silent); the night cap is first-come within a read order
      by start time, ranked by final EV only inside one game's read; the page shows only the plain list (UX restyle pending); when the allowance is
      under 3 credits a game pull C runs only for games with a live pick (none while paused), so there is no close and no CLV on those nights.

22. **Bet early or wait for Price final? (registered 2026-10-21, DS at the Nov 2 checkpoint).** For every shown pick: units at the shown price
    vs units at Hard Rock's price on the 45-minute read (shadow `close`), counting a pick as skipped if it would not have passed at that read;
    plus how often the price moved against / for us between them. One-line answer to Matt. No build needed (flags + shadow closes hold it).

23. **Key pool drained outside the timer (2026-10-21 daily check).** Between the Oct 20 and Oct 21 5 AM key checks, key 2 fell 109 -> 66 and
    key 3 129 -> 2 (-170 credits) while our ledger charged neither (Oct 20 used only key 1, 33 credits). Something outside this repo is using
    those keys. Pool 190 for 75 games Oct 21-31 = allowance ~2.5 -> tier 2: C (45-min read) only for games holding a live pick, so fewer
    C-read picks and fewer closes/CLV for the Nov 2 checkpoint. Full plan needs ~225. Matt asked once (2026-10-21) for one new free key in
    secret `ODDS_API_KEYS_2`. Keys reset Nov 1. Oct 22 overnight the outside drain hit again (key 2 66 -> 0, key 3 2 -> 0; pool 120, tier 1).
    **Resolved 2026-10-22 10 AM:** Matt updated the secrets; the 10:00 run reads 7 keys (2 with 288 and 415 credits, the old 120 key, 4 empty), pool 823, tier 4, allowance 11.3. Key numbers changed order.

24. **3.5 line: LIVE as a pick line since 2026-10-23 (Matt: "Add the 3.5 to the live process. No more behind the scenes").** Supersedes the 3-day
    watch gate registered the same morning (never read: Matt's order came first; the tracker ran for under a day). Offset 3.5 = +0.017 PROVISIONAL (mean
    of the 1.5 and 2.5 offsets; at a 20% model weight the effect is ~0.3 pt of probability). **Open: refit it from the 2025-26 bundle (model from prior
    games only, Hard Rock 3.5 at -45 min, same method as item 21; DS names the sample, Sharp logs the change in section 8).** Evidence before the switch:
    Oct 20-22 shadow had 35 lines at 3.5, 82% with >= 4 books, 85% with Pinnacle, 0 at gap >= 3%; first week: 3.5 unders 1-2 (-1.44u, priced near -200);
    no walk-forward on 3.5. It is judged on its own line at the Nov 2 checkpoint and can be cut (a 3.5-only kill: wins z < -2 or CLV <= 0 on 3.5 legs).
    Volume: 3.5 is a thin source (~12 lines a night); expect well under one pick a night from it.
    **Watch tracks stay as machinery** (`ops.gap_guard.watch`, empty now): the same Gap + Guard maths on the same reads into `data/paper_watch/<id>/`,
    research only, 0 credits, can't touch picks, the Record, page, Discord or status.json (`paper._watch_one`, QA SHIP 2026-10-23). The `line35` log
    (Oct 23 morning) stays in the repo untouched. **Volume ladder (rungs tracked in `watch` first, promoted only on a gate pre-registered here; not started until
    Matt says go):** (2) near-miss band, gap 2.0-3.0% on 1.5/2.5/3.5; (3) books_min 4 -> 3 (Pinnacle still required); (4) better books, in progress: after the 2026-10-23 swap novig and prophetx return NHL shots, lowvig returned nothing (Oct 23-24 reads); Matt wants QUALITY SHARP books over a bigger count, so the list is chosen from the one-time all-books probe (section 5) by hold, gap to Pinnacle, coverage of 1.5/2.5/3.5 and freshness, not from guesses; (see section 5, "Other books":
    asking is free up to 10 books per read; only 6 of the 9 asked return NHL shots, so 3 slots are dead weight). Never: dropping the guard or Pinnacle, tuning a
    threshold on the live sample.

25. **Saves behind the scenes (registered 2026-10-25, before any saves flag; Matt: "expand to goalie saves using the exact same logic", watch it on
    the site, not in the Record or Discord).** Same Gap + Guard thresholds as shots; lines any; model offset 0 (no saves calibration exists; at 20%
    weight it can only veto). Priors are poor: 2025-26 saves model worse than the book, walk-forward -4% to -14% (item 20); Researcher run 3: Hard
    Rock saves -6.6% EV vs books on every side. Gap + Guard is a different bet (Hard Rock lagging the books), so it gets its own forward test.
    Oct 19 check: 5 of 8 Hard Rock saves lines had >= 4 other books incl. Pinnacle on the same line; Hard Rock saves hold ~9-10%, so expect
    well under one flag a night. **Promote to live picks only when ALL:** >= 150 graded W/L saves flags; units > 0 at the flagged price; mean CLV
    > 0 with 80% bootstrap lower bound > 0. **Stop early (track off, page says so):** mean CLV <= 0 at >= 50 measured flags, or units <= -10.
    Promotion is a section 8 entry by the Sharp after the DS names the sample. No threshold tuning on this sample.
    **STOPPED 2026-10-28 (Matt, replaced by points, item 28) and REMOVED from the repo the same day.** Result when stopped: 4 nights, 0 flags, 0 vetoes. Oct 25-27: Hard Rock saves prices sat on the market (of 13 lines with >= 4 books, 1 cleared +3%; Hard Rock posts ~1-2 goalies a game; Pinnacle is on ~1 in 3 of Hard Rock's lines). The one line that cleared (Skinner U25.5 Oct 25, +4.8% vs the median, +15% vs Pinnacle) was dropped by the confirmed-starter gate (Daily Faceoff still said "expected" at the 45-min read) and won. Hard Rock posted a line for a goalie who then did not play: 0 of 44. If saves ever restarts: treat "Hard Rock posted a line" as the starter, not Daily Faceoff "confirmed".

26. **NHL scope is closed (CEO, 2026-10-25).** The product is shots on goal (live) plus saves (behind the scenes, item 25). If saves fails
    its gates, the product is shots only. **Sides and totals are out, and no other NHL market gets added.** Evidence: Researcher run 3 (2026-10-19):
    Hard Rock moneyline was within 0.5 pts of the 9-book consensus with no Florida-team shading, so there is no gap to buy. Don't reopen this
    without new evidence. **2026-10-28: Matt ordered saves out and PLAYER POINTS in as the research market (item 28). Sides and totals stay out.**

27. **Weekly review 2026-10-25 (DS read, Oct 20-24).** Record: 21 shots legs graded, headline 11-6 +4.58u (64.7% vs 50.4% BE), pulled 3-1 +1.22u,
    16 of 21 unders, no 3.5 or saves legs; calibration within noise (wins z +1.17); one zero-pick night (Oct 21, 2 games, low tier). Nov 2 status:
    19 of 30 measured gaps, other GO bars met, no STOP triggered. **CLV caveat (DS):** logged CLV (our price vs the books' median at close) is
    close to the original gap by construction, because the median barely moves (toward us 1, flat 11, against 6 of 18; Hard Rock's own price
    moved our way 4, against 3). At Nov 2 the DS also reports the median's move from our read to close and Hard Rock's own move; the gates are not changed.
    **Parlays stay off (Sharp):** 3 hypothetical top-2 parlays went 1-2 (+0.73u), no evidence; a parlay multiplies any missing edge and hits ~30%,
    which cuts against "picks hit". Revisit only if the Nov 2 checkpoint is GO: then 2-leg parlays from the top 2 headline legs (different games)
    are a section 8 entry. Key 1 refuses (401) since this week; pool 1,745 without it, no action needed.

28. **Points research (CEO, Matt's order 2026-10-28: "stop pulling saves and replace them with points; let's see if we can find an edge on points").** Points is research-only
    behind the scenes, like saves was; shots stays the only live market. Points can go live only by Matt's explicit order after the gates below. Scope note: the earlier
    "no other NHL market gets added" (item 26) is reopened for points only.
    - **Built (QA: 376 tests pass, Backstage tab checked at 380px in Chromium, no overflow):** watch track `points` (section 5), saves removed from `watch`, page tab reads points. Data
      accrues from tonight's 90- and 45-minute reads (Hard Rock + the 9 other books, Pinnacle required, same thresholds as shots), also into `data/shadow/` (market points) and `data/odds/`.
    - **What we already had (Oct 12-17, Hard Rock only, no other books, 850 graded points lines, 793 on the 0.5 line):** blind over 0.5 369-417 -5.6%, blind under 0.5 417-369 -9.2% (Hard Rock's vig, no free edge);
      book fair over 46.0% vs actual 46.9% on 0.5 (calibrated). **Lead (post-hoc, six nights, so hypothesis Q14 forward only):** when the model's chance of the OVER on the 0.5 line beats the book's fair, overs went 171-156 +7.4%
      (n327); by gap >= 3% 81-80 +7.6%, >= 6% 31-29 +19.4% (n60). Model-side unders -2.0%. Points lines are mostly 0.5 and many overs price above +120 (outside the -200..+120 window), so volume may be thin.
    - **Gates (registered before any points flag; same as saves, item 25):** promote to live picks only when ALL: >= 150 graded W/L points flags; units > 0 at the flagged price; mean CLV > 0 with 80% bootstrap
      lower bound > 0. Stop early (track off): mean CLV <= 0 at >= 50 measured flags, or units <= -10. Promotion is a section 8 entry by the Sharp after the DS names the sample, plus Matt's order. No threshold tuning on this sample.
      The Researcher also runs points hypotheses on the forward data daily (research/RESEARCH.md scope updated; Q12-Q14 registered in HYPOTHESES.md).
    - **Open:** points model offsets are 0 (no 2026-27 calibration; refit from history needs a historical points pull, which costs credits, and a paid source is Matt's call); points need lineups for power-play roles (Daily Faceoff
      often never confirms, item 4); Pinnacle must price the player (not checked for points yet: check `others` in `data/odds/<date>.json` after tonight's B read).
    - **Pinnacle backtests run 2026-10-28 (Matt's questions; `research/code/pin_move.py`; Oct 19-27; hypotheses Q12, Q13, forward only):** (a) at the 45-min read, Hard Rock beating Pinnacle's no-vig fair by >= 5% on shots: 18-7 +11.47u (n25), >= 3%: 29-21 +7.83u (n51);
      cutoffs chosen after looking, so optimistic; overlap with live Gap + Guard picks not yet checked. (b) Pinnacle moving >= 2 pts between reads with Hard Rock flat: shots 5-2 +1.92u (n7) but 14-13 -2.33u at >= 1 pt (n28): no edge shown; Hard Rock's flat price was ~5% worse than Pinnacle's new fair.
      (c) saves: 28 goalies at both reads, 1 move >= 2 pts (Skinner above), too thin to test.
29. **Empty-night wording + false post-game banner (found 2026-10-30 9 PM, Matt: "I got no plays"; FIXED 2026-10-31 daily check: (a) `engine._empty` all_started now says "No picks were posted tonight. N lines read across K games, none cleared both checks." (+ veto line), or "Tonight's N picks were pulled; see Pulled today." when every pick was pulled; (b) `stats.team_status` skips team-games dated on/after the slate date, so a finished game tonight no longer marks its teams "stats behind" or counts toward `too_far_behind`; QA fixture `allstartednone`. Text below is the original finding.)** Tonight's 3-game slate was fully read before puck (NJD@VGK B 4:30 / C 5:20, WPG@FLA B 5:30 / C 6:20, SEA@CGY B 6:30 / C 7:20; 59 lines, no team excluded, no failed step) and nothing cleared the +3.0% gap; the run was correct. Two page problems: (a) once every game has started the empty state says only "Every game has started. No picks were posted tonight." (code `all_started`), not the real reason ("59 lines read across 3 games, none cleared both checks", as the pre-game empty state does); (b) once NJD@VGK went FINAL its own game counted as "expected" team-games, so `status.excluded_teams`/the banner said "Not covered tonight: NJD, VGK (stats behind)" for a game that had been fully evaluated before puck (`stats.team_status` should ignore a team's game dated the slate date). Data point for the Sunday review, not a rule change: Rodrigues (NJD) UNDER 1.5 shots +120 showed a +11% gap vs 5 books but Pinnacle did not post him, so the Pinnacle-present rule blocked it (n=1; the DS to count how often Pinnacle-missing blocks an otherwise big gap before the Sharp looks).

30. **Weekly review 2026-11-01 (DS read, slates Oct 20-31; Sharp rulings).**
    - **Record:** 35 shown, all graded. Headline 21-10 (67.7% vs 50.9% avg break-even) +9.81u; pulled 3-1 +1.22u. By line: 1.5 under 10-4 +6.03, 2.5 under 9-3 +4.66,
      1.5 over 1-2 -1.09, 2.5 over 1-1 +0.20, 3.5 none. Calibration: stated 50-55% hit 66.7% (n18); all buckets above stated except <50% (n7, 42.9% vs 47.8%); wins z +1.72 (noise).
    - **Closing price:** Hard Rock's own price moved toward us 5, flat 20, against 4 (median 0; avg +0.78 pts driven by one pick). Books' median, our read to close: median 0,
      mean -0.25 pts (moves >= 0.5 pt: flat 21, against 8). Logged CLV +4.41% mean, 29/29 positive, vs +4.91% gap at the read: **CLV is the gap still standing, not the
      market coming to us (item 27 caveat holds).** The edge claim rests on results so far (n31) and Hard Rock lagging, not on line movement.
    - **Volume:** 1,456 lines over 12 nights, 35 picks, 3 zero-pick nights (Oct 21, 25, 30; all 2-5 game slates). 79 near misses (gap +1.5 to +3.0%). Gaps >= +3% blocked:
      price window 22, books < 4 17, no Pinnacle 13, Pinnacle sign 3; guard vetoed 2.
    - **Nov 2 gates (item 21): GO.** Measured gaps 30 (exactly at the bar), graded 35, mean CLV +4.42% (80% LB +3.99%), 100% positive, picks on 75% of nights, population
      slope +2.13 (t 6.2, 1,143 lines; DS definition: units won at Hard Rock's price regressed on gap EV vs the median, every 4+ book shots side -200..+120 at the close read,
      W/L only; overs +1.75, unders +2.28). No STOP condition near (units +11.03, z +1.72). Veto clause unjudgeable (1 veto): **Sharp: the guard stays (item 24 "never drop
      the guard"); the veto comparison is read again at >= 10 graded vetoes.**
    - **Item 22 answered: bet when the pick shows.** At the shown price +11.03u on 35; waiting for the 45-min price +8.74u on 26 (9 picks would not have passed then; they went 6-3).
      Hard Rock's price at 45 min was better 4, same 26, worse 3. The page already says "bet at this price or better"; no change.
    - **3.5:** 182 sides, 6 with gap >= +3%, 0 passed, 0 legs; kill rule not evaluable. Offset refit still open (the bundle has raw odds only; model probs must be rebuilt first).
    - **Points (item 28):** 6 flags 3-3 +0.30u, CLV +4.09%, 3 pulled. Far from both gates; keep running.
    - **Item 29 (Pinnacle missing only):** 13 lines 6-7 -0.94u. No edge seen; Pinnacle stays required.
    - **Sample verdicts (DS):** near-miss band 2-3% (25 lines 13-11), books_min 3 (1 line), Pinnacle-missing (13), +120 cap (12 lines 8-4): all too small; no value change.
    - **Parlays (Sharp ruling, registered before any parlay is built or scored):** still off. The CLV caveat means the edge is unproven and a parlay multiplies it; a top-2 parlay
      at our stated ~52% legs hits ~27%, against "picks hit". **Gate to offer 2-leg parlays** (top 2 headline legs, different games, same night, graded on the Record at the product of
      the frozen prices): >= 75 graded headline legs, headline units > 0, wins z >= 0 vs stated chances, and mean CLV > 0. The DS checks it each weekly review; when met it is a
      section 8 entry and a Builder + QA build. 3-leg parlays only after 2-leg ones have their own 30 graded.
    - **Page (UX -> Builder -> QA SHIP WITH FIXES, fixed):** status strip drops "Odds keys: N days" when the pool is fine (it was cut off on every view; low pool still warns);
      a null-price pick shows "No price"; "Our model agrees." stripped from the reason (the chance line says it); Backstage says "Hard Rock +x% vs books" / "at close +x%" (was gap / CLV);
      tab bar near-opaque so cards don't show through; rank number spaced from the name. QA: 375 tests, 15 views at 380px, no overflow or JS errors.
      Still open (minor): `allstartednone` fixture counts 3 games but lists 7 (engine wording "across K games" counts games with prices); fixtures lack optional
      `record/resets.json` and `paper_watch/points/summary.json` (404s in the console, harmless); if the guard verdict were ever not "agrees", the stripped reason would lose that word.

