# Project Edge, Data Scientist cycle 1 (2026-12-24)

Strict standard. Read-only on the repo. Nothing committed. Index of this folder at the bottom. Numbers below are all reproducible with `run_all.sh`.

## Headline (lead with the number)
| Item | NHL Gap+Guard | NBA (pin_solo + np1) |
|---|---|---|
| Record, graded at posted HR price | 89-89, +11.67u, 178 bets, ROI +6.6% (95% CI -12.4% to +25.5%, p 0.50) | 111-104-3V, -2.10u, 215 bets, ROI -1.0% (CI -14% to +12%) |
| Record math / duplicates / price integrity | clean | clean |
| True CLV coverage | 0 of 178 | 102 of 215 (47%); mean -1.14pp vs Pinnacle close (CI -2.5 to +0.25) |
| Calibration (claimed p vs outcome) | in-the-large +0.25pp, slope 0.82 (CI -0.5 to 2.1): fine, uninformative | in-the-large -1.1pp, slope 1.28 (CI -0.07 to 2.6): fine, uninformative |
| Worst drawdown | 16.4u (Nov 27 to Dec 14) | 20.6u (Nov 20 to Dec 18) |
| Is the drawdown unusual? (Monte Carlo, 20k sims, within-game correlation 0 to 0.30) | No. P(maxDD >= observed) 0.27-0.53 | No. 0.23-0.34 |
| Out-of-sample vs discovery window | explore (to Nov 15) +9.3%/bet (90 bets); after +3.7% (88) | explore (to Nov 22) +7.6% (127 pin_solo); after -12.0% (54) |

**Bottom line.** No rule has a demonstrated edge, and none has been shown to lack one. The December downswing in both sports is statistically ordinary (it is what a zero-edge or a small-edge process produces). The early profit looks like discovery-window luck plus rule fitting (NBA pin_solo was amended six times, v2.0 to v2.6, on data that included its own discovery days). At today's volume (NHL 2.7 bets/day, NBA 3.8/day) a true +5% ROI needs about 4,100 NHL / 2,300 NBA bets to detect (one-sided 5%, 80% power, cluster-adjusted), i.e. 1,500 and 620 days. ROI cannot validate these rules in any useful time. Only mechanism tests on dense universes can.

**What is verified.** NHL consensus fair is calibrated at the Hard Rock price: across 13,177 lines (63 nights), realised profit regressed on claimed EV has slope 1.006 (CI 0.65 to 1.36). So a line that truly shows +3% vs consensus is worth about +3% if the consensus is right. Whether HR's price actually sits that far off consensus out of sample is unproven (that is the ROI question, unanswerable at n of 300).

## Defects (evidence in AUDIT.md)
1. HIGH, cause NOT VERIFIED: zero NHL Gap+Guard flags or vetoes Dec 16-22 although all 54 games were read; independent replay finds 31 step-1 lines (19 pass approximate guard; step-1 set went 16W-15L +2.84u). NHL stats source is in fallback (HTTP 400 "Unsupported request (SEASON)"); `block_new` (stats missing/behind) is the leading suspect. Need status history to confirm.
2. MED: paper log (research log) has no events for Nov 5-9. 15 Record shots picks (4W-11L, -6.0u) have no flag/grade/close trace. All 15 reproduce at step 1 in replay. CLV coverage and summary understated.
3. MED: NHL has no true closing line. The "CLV" in the paper log is the 45-minute read of the same consensus; mean +4.96pp equals the mean gap (4.95pp) by construction. Must not be shown as CLV.
4. MED: NP1 Lab vs live divergence: Dec 8-18, Lab 75 bets -1.71u vs Record 34 bets -5.32u.
5. LOW: 19 shadow VOIDs on Oct 22 are false (player played). One Record regrade VOID to W (+1.3u) on Nov 3 shows the same class. Record unaffected after the regrade.
6. LOW: NBA lab tracks AH2 and AH6 have identical results (11 bets, 1-10, -9.23u): double counted.
7. PROCESS: rule amendments on the discovery window (pin_solo), and a Lab that now holds 30 live+retired NHL/NBA tracks that all count toward multiple testing.

## Experiments this cycle
K_new = 107 numbered tests (EXPERIMENTS.csv). BH over 107 + 600 prior. Survivors at q<0.10: 4, none is evidence of edge (two are the mechanical pseudo-CLV, one is the negative control that loses the vig, one is "claimed EV carries information" for NBA consensus gap, which is the vig structure). Zero positive-ROI cell survives. Strongest positive raw cell: NHL "gap 3-4%" p 0.050, q 1.0.

## Files
PREREG.md, AUDIT.md, FORENSICS.md, BETS_NOT_MADE.md, DATA_INVENTORY.md, CLASSIFICATION.md, NEXT_EXPERIMENTS.md, EXPERIMENTS.csv, tbl_*.csv, series_*_daily.csv, scripts (*.py, run_all.sh).
