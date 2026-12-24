# NBA Sharp, Project Edge cycle 1: ranked hypotheses (registered before testing; see REGISTRATION.md)
Rank = prior x testability. Status after run: FAIL = tested, no edge; NT = not testable now (see PROSPECTIVE_LOGGING_SPEC.md).
Hard Rock hold on these props is ~6.3%; a rule must clear that, so every cell is judged against -6.3% (overs -8.5%, unders -4.1%).

| # | Hypothesis (bookmaker view) | Data / availability | Pre-declared design | Result |
|---|---|---|---|---|
| 1 | Books under-adjust for back-to-back fatigue: unders on 2nd night (T1) | schedule + team box, in state/ | rest==1, unders, C read, flat 1u | FAIL -6.0% n2751 |
| 2 | Rested team vs tired opponent: overs (T2) | same | opp rest==1, own >=2, overs | FAIL -8.9% |
| 3 | 3-in-4 schedule density: unders (T3) | same | g3in4==1, unders | FAIL -2.5% (= under baseline) |
| 4 | Return-from-absence minutes cap: unders (T4) | player box | missed>=2 team games, unders | NO SAMPLE-ish +2.5% n277 z0.3 |
| 5 | Garbage time: big-favorite starters under (T5) | team margins | margin gap >=8, starter>=.7, unders | FAIL -8.7% |
| 6 | Garbage time: blowout bench overs (T6) | same | |gap|>=8, starter<.3, 8-20 min, overs | FAIL -17.9% |
| 7 | Pace: high-pace overs on pts/3s (T7) | team box possessions | explore top quintile | FAIL -8.5% |
| 8 | Pace: low-pace unders on pts/3s (T8) | same | bottom quintile | FAIL -9.1% |
| 9 | Opponent defense: weak-D points overs (T9) | team box | top quintile pts allowed | FAIL -9.9% |
| 10 | Strong-D points unders (T10) | same | bottom quintile | FAIL -3.6% |
| 11 | Role expansion: minutes-surge overs (T11) | player box | last-3 min minus season >=+4 | FAIL -8.7% |
| 12 | Usage redistribution: star out last 2 games, role-player overs (T13) | player box | star(28+ min) missed 2, own 15-32 min | FAIL -6.7% |
| 13 | Combo markets shaded by HR: combo unders (T14, T27, T28) | combos at C since 12-07 | unders | FAIL -2.8% to -6.6% (validate-only) |
| 14 | Favorite-longshot bias by HR price band x side (T15, 8 cells) | odds | 4 bands x 2 sides | FAIL, all negative; best -2.3% |
| 15 | Line-structure bias (low assists/threes/rebounds lines, star point lines) (T17, 28 cells) | odds | bucket x side | FAIL; best cells +3.2% (pts 21.5-27.5 unders n627 z0.9), +0.9% (3s 0.5 unders) |
| 16 | Pinnacle as truth: HR EV vs Pinnacle de-vig predicts return 1:1 (T18) | odds | 6 EV bands | FAIL below 0 (return does not track EV); EV>=0 only n284, +8.2% (explore +13.6, validate -5.4) |
| 17 | Sharp-vs-soft split replication (NP1, T20-T26) | B/C reads | rule as live, plus .05 and no-EV variants | PAPER-WATCH, see RULE_REVIEW.md |
| 18 | Low-hold unders (T29, T30, post-hoc) | odds | hold bottom quartile/decile | FAIL -5.0%/-7.0% |
| 19 | Game total / spread / team total mispriced vs pace and rest | NOT STORED | -- | NT (spec A) |
| 20 | Halves / quarters: first-half and Q1 lines shaded off full game | NOT STORED | -- | NT (spec A) |
| 21 | Alt lines: HR alt ladder vs Pinnacle main (prior Run 5 only converted via model) | NOT STORED nightly | -- | NT (spec B) |
| 22 | Injury news lag: HR post-news repricing delay for teammates | injuries.json is a snapshot only | -- | NT (spec C) |
| 23 | Lineup/starter confirmation lag (the NBA "goalie confirmed") | lineups.json snapshot only | -- | NT (spec C) |
| 24 | Garbage-time live / minutes redistribution in-game | no live | -- | NT |
| 25 | HR shading of popular overs (stars): HR devig over above Pinnacle's | odds | needs EV>=2% vs Pin: only 10-284 sides in 57 days | Covered by T18, volume-starved |
Multiple-testing count: 76 logged tests (tests.jsonl) + the descriptive calibration cuts. Bonferroni one-sided .05 over ~76 needs z>=3.2.
