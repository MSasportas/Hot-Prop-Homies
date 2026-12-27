# Project Edge registry

One list of every hypothesis and numbered test, so the multiple-testing count never resets. Rows are appended by each cycle, never deleted or edited after a result is read.

## Count (the number every new test is charged against)

| Source | Tests | Where |
|---|---|---|
| Prior research (CEO figure) | 600 | `research/`, treated as non-competing placeholders (p = 1) |
| DS cycle 1 | 107 | [ds/EXPERIMENTS.csv](ds/EXPERIMENTS.csv) (families A 9, B 4, C 3, D 14, D2 2, E 8, F 63, H 4) |
| NBA Sharp cycle 1 | 76 | [nba-sharp/tests.jsonl](nba-sharp/tests.jsonl) |
| NHL Sharp cycle 1 | 300 | 232 screen + 40 price bands + 28 consensus review ([nhl-sharp/RESULTS.md](nhl-sharp/RESULTS.md)) |
| **Unified K in force** | **~976** | |

Reconciliation note: the gross sum of the rows above is 1,083 (600 + 107 + 76 + 300). The ~976 figure set for this registry equals 600 + 76 + 300, i.e. it leaves out the DS 107, which partly re-test the Sharps' live-rule and decomposition cells. The DS should confirm in cycle 2 which figure is correct and record the answer here; until then, a survivor must clear BH at q < 0.10 under both 976 and 1,083.

## Rule
- Benjamini-Hochberg at q < 0.10 over the whole registry (K above plus new cycle tests). No alpha reset between cycles, between sports, or between agents.
- Prior-test p-values stay as p = 1 placeholders (lenient to us); Bonferroni over the same K is shown beside BH.
- A test is counted when it gets a p-value or a pass/fail verdict, including descriptive cuts and tests that failed. Dropping a cell after seeing its result is not allowed; cells with n below the pre-declared minimum are dropped by rule before output is read.
- Lab tracks (live and retired) count: every look is a test.
- Cycle-1 outcome: 4 BH survivors in the DS set, none is evidence of edge (two mechanical pseudo-CLV, one negative control, one vig structure). 0 of 300 NHL Sharp cells passed validation. NBA Sharp: no SURVIVOR (Bonferroni z needed about 3.2); candidates did not hold out of sample.

## Hypotheses (cycle 1)

| ID | Sport | Owner | Hypothesis | Status |
|---|---|---|---|---|
| NHL-1 | NHL | NHL Sharp | Goalie-confirmation lag on team markets | needs logging |
| NHL-2 | NHL | NHL Sharp | Backup-goalie points over | FAIL (points-under cell failed validation: E +5.3%, V -5.2%) |
| NHL-3 | NHL | NHL Sharp | Stale-follow after consensus move | underpowered (21 events) |
| NHL-4 to NHL-9, NHL-20 | NHL | NHL Sharp | Alt ladder, period, team-total coherence, alt puck line, saves lag, assists, schedule density | needs logging |
| NHL-10 | NHL | NHL Sharp | Late-slot shots 1.5 unders | lead only (E +3.7%, V +3.7%, LB90 -5.3%); forward watch W1 |
| NHL-11 to NHL-17 | NHL | NHL Sharp | Price band, position, B2B, attention, hold, lineup state, TOI | FAIL (0 pass) |
| NHL-18 | NHL | NHL Sharp | Over-side tax | real, no change (within 1.5 SE of engine offsets) |
| NHL-19 | NHL | NHL Sharp | Pinnacle vs median consensus | no evidence to swap |
| NBA-1 to NBA-12 | NBA | NBA Sharp | Rest, b2b, 3-in-4, absence, garbage time, pace, defense, minutes surge, usage | FAIL (all negative vs hold) |
| NBA-13 to NBA-16, NBA-18 | NBA | NBA Sharp | Combos, price band, line structure, EV vs Pinnacle, low hold | FAIL |
| NBA-17 | NBA | NBA Sharp | Sharp-vs-soft split (NP1 replication) | PAPER-WATCH; live SUSPENDED |
| NBA-19 to NBA-24 | NBA | NBA Sharp | Game lines, halves, alt lines, injury lag, lineup lag, live | not testable, needs logging |
| NBA-25 | NBA | NBA Sharp | HR over shading vs Pinnacle | volume-starved, covered by NBA-16 |
| DS-A to DS-H | both | Data Scientist | Live-rule ROI, calibration, CLV, bets-not-made, decomposition, Monte Carlo, dense slopes | see ds/EXPERIMENTS.csv |

Full hypothesis text, design and results: [nhl-sharp/HYPOTHESES.md](nhl-sharp/HYPOTHESES.md), [nba-sharp/HYPOTHESES_RANKED.md](nba-sharp/HYPOTHESES_RANKED.md), [ds/PREREG.md](ds/PREREG.md).

## Forward-registered (not yet run; no outcome read)

| ID | What | Judged at |
|---|---|---|
| W1 | NHL late-slot (>= 21:00 ET) shots 1.5 unders, first read | n >= 150 forward, ROI > 0, LB90 > 0, CLV >= baseline. Status 12-27: 31 rows, 13-18, all from 12-26 (one night, correlated); the 12-27 shadow has 0 rows starting >= 21:00 ET, so n is unchanged (QA claim 5). DS built the log from shadow; no standalone log exists |
| W2 | NHL pull-C vs pull-B CLV | n >= 100 each, after the final-read log exists |
| X5 | NBA pin_solo frozen at v2.6, tested on Dec 25+ only | n >= 300 bets or CLV >= 0 over >= 200 closes |
| X6 | NHL line 1.5 and read C vs read B | once each at n >= 100, BH over the family |

## Cycle 2 counting (reconciled, QA section 6)
Cycle 2 added 80 counted rows: X4 33 + NHL-20 39 (T1 24, T2 12, T3 1, L1 2) + NBA Sharp 8 (C2N-1..8). No double count between X4 and NHL-20. One K for everything in force: **K = 1,056 lenient (976 + 80) / 1,163 gross (1,083 + 80)**. A survivor must clear BH at q < 0.10 under both.

The three authors reported different K figures because each added only its own rows to 976 (gross in brackets): DS 1,009 (1,116), NHL Sharp 1,015 (1,122), NBA Sharp 984 (1,091). Those are superseded by the combined figure above. Effect: DS cycle 2 q-values were understated by about 5%; no survivor status changes. The cycle 1 976 vs 1,083 question stays open as the two columns above; DS recommends 1,083 as primary. Source: [cycle2/qa-validation.md](cycle2/qa-validation.md).

Cycle 2 reports: [cycle2/ds.md](cycle2/ds.md), [cycle2/ds_prereg.md](cycle2/ds_prereg.md), [cycle2/nhl-sharp.md](cycle2/nhl-sharp.md), [cycle2/nba-sharp.md](cycle2/nba-sharp.md). Each new cycle appends its tests here before any outcome is read.

## Hypotheses (cycle 2)

| ID | Sport | Owner | Hypothesis | Status |
|---|---|---|---|---|
| C2-X4 (33 rows) | both | Data Scientist | De-vig method comparison (proportional, power, Shin, over-hold) by side; 33 rows in [cycle2/tbl_X4_devig.csv](cycle2/tbl_X4_devig.csv) | DONE. 3 BH survivors (C2-X4-L6, B15, B16, all NHL25 over-hold): descriptive, over-hold de-vig is shadow-only, no live change. They are one finding on one data set (over-hold understates P(over) by about 3pp; under-hold is equally worse, so asymmetric allocation is the error). NHL26 and NBA26 same sign, not significant |
| NHL-20 | NHL | NHL Sharp | Schedule density (3-in-4) mispriced in player props (T1 bets 24 cells, T2 mechanism 12 cells, 2 logging rows) | FAIL (0 of 18 pass, 0 mechanism leads; density is already priced) |
| NHL-21 | NHL | NHL Sharp | HR main puck line vs HR h2h + total (Skellam) | moved to logging: pooled n 90 < 150, NOT RUN, no result read; counted (1 row); forward log L2 |
| NBA S1 | NBA | NBA Sharp | Close coverage is cadence: add a last-read-before-tip close for every shown pick | logging / not run; blocked on Matt's credit call |
| NBA S2 | NBA | NBA Sharp | Restore B/D read so pin_solo can fire (X5 clock restart) | logging / not run; blocked on Matt's credit call |
| NBA S3 | NBA | NBA Sharp | NP1 pro-vs-casual split, paper only, read at n=150 | logging / not run (n=4) |
| NBA S4 | NBA | NBA Sharp | HR late teammate-prop repricing after rotation player Out | logging / not run (free injury log) |
| NBA S5 | NBA | NBA Sharp | Game lines vs pace/rest | logging / not run; Matt's call on credits |
| X3 | NHL | Data Scientist | NHL dense mechanism test on 2025-26 history | not testable: 2025-26 history is Hard Rock only, no consensus |
