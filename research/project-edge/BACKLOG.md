# Project Edge backlog

Ordered by information gain per week. Every item is pre-registered in [REGISTRY.md](REGISTRY.md) before any outcome is read. None changes a live rule; a rule change still needs the DS-named sample, the Sharp's decision, and Matt's approval for anything live.

## A. DS next experiments (from cycle 1; detail in [ds/NEXT_EXPERIMENTS_cycle1.md](ds/NEXT_EXPERIMENTS_cycle1.md))

| Pri | # | Experiment | Needs | Acceptance |
|---|---|---|---|---|
| 1 | X1 | Find why NHL made no picks Dec 16-22; reproduce `block_new` from status history. QA: stats failed from Dec 17 ~21:00 ET, cause partial (Dec 17's 2 lines unexplained) | Engineer + DS | Reason code logged per slate; zero silent pauses |
| 2 | X2 | Prospective true-close collection for all candidate lines (gap >= 1.5% NHL; ev_vs_pin > -3% NBA) from 2026-12-25 | Engineer (one extra read ~10 min before) | >= 70% coverage, then a CLV test with n >= 300 |
| 3 | X7 | Lab hygiene: merge AH2/AH6, cap Lab at <= 10 live tracks, alpha-spending budget for promotion | config only | Promotion needs the strict standard |
| 4 | X3 | NHL dense mechanism test, gap >= 3% tail, on 2025-26 history, then 2026-27 holdout | unpack `hist_2025-26_hardrock.tgz` | slope CI excludes 0 on 2025-26 |
| 5 | X4 | De-vig method comparison (proportional, power, Shin, over-hold) by side | existing data | method chosen by walk-forward log loss |
| 6 | X5 | NBA pin_solo stop-loss replacement test, frozen v2.6, Dec 25+ only | prospective | n >= 300 or CLV >= 0 over >= 200 closes; no ROI before |
| 7 | X6 | NHL line 1.5 and read C vs B watch | prospective | each judged once at n >= 100 |
| 8 | X8 | Volume plan: paper-only lower-threshold rules on dense universes | paper only | information gain per week reported before any rule talk |

## B. NHL Sharp untested hypotheses (needs logging; [nhl-sharp/PROSPECTIVE_LOGGING_SPEC.md](nhl-sharp/PROSPECTIVE_LOGGING_SPEC.md))
Ranked by prior x testability:
1. NHL-1 goalie-confirmation lag on team markets
2. NHL-4 alt shots ladder skew
3. NHL-6 team total vs (total, moneyline) coherence
4. NHL-5 period markets vs full game
5. NHL-7 alt puck line vs Skellam
6. NHL-8 saves line vs goalie confirmation
7. NHL-9 assists shading
8. NHL-3 stale-follow (forward log, needs about 300 events)
9. NHL-20 holiday and schedule density (flag `games_in_last_4_days` now, test after the break)
Forward watches: W1 late-slot shots 1.5 unders, W2 pull-C CLV.

Logging spec (research-only, append-only `data/team_markets/`, free feed, Engineer checks credit cost first, Matt only if credits are needed): Hard Rock team markets (h2h, spreads, totals, alts, team totals, period markets) on A, B, C reads and within 3 minutes of every goalie or lineup change; consensus for the same markets with timestamps; goalie status-change events; full alt shots ladder; assists, goals, power-play points, saves; a final read at pull_latest for every flag; schedule-density columns on every shadow row.

## C. NBA Sharp untested hypotheses (needs logging; [nba-sharp/PROSPECTIVE_LOGGING_SPEC.md](nba-sharp/PROSPECTIVE_LOGGING_SPEC.md))
1. D, closing coverage: CLV exists for 47% of bets (103 `no_close_missing`); worth more than any new rule
2. C, injury and lineup timing log (free, append per change to `data/state/injury_log.jsonl`): NBA-22, NBA-23
3. A, game lines (h2h, spreads, totals) at 11 AM and C read, under 10 credits a day from the reserve, Matt's call: NBA-19, NBA-20 (also replaces the season-margin proxy in NBA-5/6)
4. B, alt ladders and halves/Q1 on 3 sample games nightly, 30 nights before any test: NBA-20, NBA-21
Each tested at n >= 300 sides with the tier rule in [nba-sharp/REGISTRATION.md](nba-sharp/REGISTRATION.md).

## D. Open defects to close (Engineer builds, DS specifies)
- Paper log gap Nov 5-9 (15 shots picks with no flag trace)
- NHL pseudo-CLV must not be shown as CLV
- NP1 Lab vs live divergence Dec 8-18
- 19 false shadow VOIDs on Oct 22 (player played)
