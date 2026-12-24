# Project Edge, Data Scientist cycle 1: PRE-REGISTRATION (2026-12-24)

Written before any per-cell statistic below was computed. Seen before writing (descriptive only): Record headline totals (NHL 89-89 +11.67u, NBA 111-104-3V -2.10u), monthly units, and the existence/format of files. Nothing else.

## Standard
Strict standard governs, not the 40-bet Lab bar. All inference at Hard Rock posted price, flat 1u, graded exactly as Record (push = 0, void excluded), price >= -200. Night = cluster. SE = max(iid, night-cluster CR1); p from t(nights-1). All cell p-values are two-sided (a cell can be significantly negative).

## Multiple testing
K_prior = 600 (CEO figure; mechanical count of prior rows in /research is larger: ~359 hypothesis entries + 200 trend-100 + ~275 idea backtests; cell-level files hold 3,424 + 916 + 760 cells). K_new = every cell this cycle that gets a p-value (counted and numbered in EXPERIMENTS.csv, including descriptive decomposition cells). BH over K_prior + K_new, with prior p-values treated as non-competing (p = 1 placeholders). That is lenient to us; Bonferroni on 600+K_new is also shown. q < 0.10 required for "survives".

## Date splits (by slate date, fixed now)
| Sport | Explore | Validate | Pseudo-holdout |
|---|---|---|---|
| NHL | 2026-10-12 to 2026-11-15 | 2026-11-16 to 2026-12-05 | 2026-12-06 to 2026-12-24 |
| NBA | 2026-10-25 to 2026-11-22 | 2026-11-23 to 2026-12-08 | 2026-12-09 to 2026-12-24 |
Holdout is "pseudo": the December downswing is already known to the team, so it is not clean. The only clean holdout is prospective data from 2026-12-25. Holdout evaluated once; nothing tuned after seeing it.

## Pre-declared experiment families
- A (live-rule edge): ROI vs 0 at posted price, whole live window. NHL: gap_guard all / shots / points. NBA: pin_solo all / rebounds / points / assists / threes; np1. 9 tests.
- B (calibration): per sport, calibration-in-the-large (sum(y) vs sum(p)) and calibration slope (logistic y on logit p). 4 tests.
- C (CLV): NBA true-close CLV vs Pinnacle fair (covered bets); NHL 45-min pseudo-close CLV (paper log, NOT a true close) shots and points. 3 tests.
- D (bets-not-made, NHL, own re-implementation of Gap+Guard from raw odds, pulls B and C, first qualifying/first read per line-side, graded at that read's HR price, results from shadow log): 14 filter cells N1-N14 (defined in code header of bets_not_made.py), evaluated on validate+holdout combined as primary (explore reported, not tested against).
- E (bets-not-made, NBA, pin_solo candidate universe from shadow `solo` rows, graded from box score): 8 cells S1-S8 (code header of bets_not_made_nba.py).
- F (decomposition of live picks): sport x {month, market, side, odds band, edge bucket, n_books, read/pull}: every cell with n>=10 gets a p-value and is counted. Exploratory, label EXPLORATORY.
- G (Monte Carlo): not a hypothesis test per se; reported as tail probabilities (3 numbers per sport), not BH-counted, labelled descriptive.

## Acceptance criteria (classification)
- VALIDATED: effective n >= 300 bets and >= 30 nights on live (post-registration) data; ROI > 0 with BH q < 0.10; CLV >= 0 where closes cover >= 70% of bets; calibration slope CI contains 1; no unexplained pipeline defect.
- PROMISING: ROI > 0 one-sided z >= 1.28 (cluster) and CLV not significantly negative, but q >= 0.10 or n below VALIDATED.
- EXPERIMENTAL: n < 100 graded, or Lab track inside its first look.
- INCONCLUSIVE: 95% ROI interval contains meaningful positive and negative values and none of the above applies.
- REJECTED: 95% upper bound of ROI < 0, or CLV significantly < 0 with coverage >= 50%, or a material math defect.
- SUSPEND: leash tripped (kill_gate suspended).  RETIRE: already in lab_retired or fails the retire horizon.

## Known limits declared up front
NHL: no true closing line exists (Record CLV coverage 0 of 178). NHL results in shadow log are the only grading source for non-picks. NBA closes cover only games since 2026-11-12 and only games that held a pick. Reproduction of the engine's model guard uses the shadow `open` model probability, an approximation of the read-time model.

## Amendments (logged, not hidden)
- Family D2 (NHL gap-vs-realised-ROI slope, 2 tests) and family H (NBA dense-universe slopes, 4 tests) were added during the cycle after D and E ran; designed from the data inventory (not from any outcome view of those universes) but NOT in the original list. Counted in K_new.
- Family F (63 decomposition cells) was fixed by the code in forensics.py before output was read; cells with n < 10 were dropped by rule.
- Final K_new = 107 (A 9, B 4, C 3, D 14, D2 2, E 8, F 63, H 4). Prior-test placeholders: 600.
- Pseudo-close CLV tests (C2, C3) are mechanical and are reported only to show why they cannot count as evidence.
