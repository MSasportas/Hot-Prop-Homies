# Next experiments (cycle 2). Each is to be pre-registered before any outcome is read; none changes a live rule.

| # | Experiment | Why | Data | Acceptance |
|---|---|---|---|---|
| X1 | Find why NHL made no picks Dec 16-22 (Engineer + DS): reproduce `block_new` from status history | Defect 1: 31 lines missed, silent | status.json history, run.py, paper cursor | Reason code logged per slate; zero silent pauses |
| X2 | Prospective true-close collection both sports from 2026-12-25, for all candidate lines (gap >= 1.5% NHL; ev_vs_pin > -3% NBA), not only picks | CLV is the only power-efficient test; currently 0% NHL, 47% NBA | one extra read -10 min | >= 70% coverage; then CLV test pre-registered with n >= 300 |
| X3 | Dense mechanism test, NHL: does realised ROI at HR price track consensus gap in the tail (gap >= 3%) with the Gap+Guard filters, on 2025-26 history (unpack hist_2025-26_hardrock.tgz) as an independent season | Slope 1.006 over all lines is dominated by the vig; need the right tail on a second season | 2025-26 HR lines + results | slope in the gap >= 2% region with CI excluding 0 on 2025-26, then confirmed on 2026-27 holdout |
| X4 | Devig sensitivity (proportional, power, Shin, over-hold) on both sports' dense universes: which method has slope 1 in the tail and by side | NBA H1 slope 2.16 suggests proportional de-vig is biased on asymmetric lines; NHL over slope 0.82 vs under 1.01 | existing odds + results | method choice pre-declared by log loss of realised outcome walk-forward |
| X5 | NBA pin_solo: stop-loss replacement test, pre-registered holdout. Replay the exact engine (get decision trace first), freeze the rule at v2.6, test Dec 25+ only | Rule fit on discovery data; OOS -12% (54 bets) | prospective | n >= 300 bets or CLV >= 0 over >= 200 closes; do NOT use ROI before |
| X6 | Line 1.5 NHL (and read C vs read B) prospective watch with fixed definitions | Only raw p < 0.10 cells in cycle 1 (p 0.05, 0.14); registered now so they are not mined | prospective | each judged once at n >= 100 with BH over the family |
| X7 | Lab hygiene: merge AH2/AH6, cap Lab to <= 10 simultaneous tracks, register a family-wise error budget (alpha spending) for promotion | 30 live+retired tracks and 40-bet looks inflate false promotions | config only | promotion needs the strict standard or is labelled trial ticket |
| X8 | Volume plan: with 2.7/3.8 bets a day no ROI test is possible in a season. Decide whether to test lower-threshold (more volume, paper only) rules on the dense universe where n is in the thousands | Power table | paper only | information gain per week reported before any rule talk |

Cycle-2 counting note: K_prior for the next cycle = 600 + 107 = 707 (plus whatever Researchers add).
