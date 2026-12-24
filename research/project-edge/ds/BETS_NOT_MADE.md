# Task 3: Bets not made (rejected / near-miss universe)

Method. NHL: own re-implementation of Gap+Guard step 1 on raw odds (pulls B and C, shots lines 1.5/2.5/3.5, price >= -200), one row per game-player-line-side at the first read where the cell condition holds, graded at that read's HR price from the shadow log. 119 of 119 Record/paper flags are reproduced (step 1 exact). 13,177 lines with >= 4 books and a result across 63 nights. NBA: shadow `solo` candidates (Pinnacle moved >= 2pts) and `reads` rows, graded from box scores (state/box). Splits fixed in PREREG.md. Replays are NOT the Record (no per-player cap, approximate guard): the replay N1 has 102 validate+holdout bets at -7.4% while the Record's shots bets in the same dates are 51 at -2.1%.

## NHL (tbl_D_bets_not_made_nhl.csv): primary period = Nov 16 to Dec 22
| Cell | Explore n / ROI | Validate+holdout n / ROI (95% CI) | raw p |
|---|---|---|---|
| N1 step 1 + guard (rule replay) | 86 / +16.2% | 102 / -7.4% (-28 to +13) | 0.49 |
| N2 step 1 but guard veto | 32 / -5.9% | 35 / -18.0% (-64 to +28) | 0.46 |
| N3 near-miss gap 1.5-3% | 109 / +6.3% | 138 / -5.8% (-23 to +11) | 0.52 |
| N4 gap >= 3% with 2-3 books | 2 | 0 (never occurs; books_min = 4 is not binding) | |
| N5 gap >= 3%, >= 4 books, Pinnacle disagrees or absent | 62 / -14.9% | 64 / +6.3% (-25 to +38) | 0.70 |
| N6 step-1 over | 23 / -7.1% | 31 / -6.5% | 0.75 |
| N7 step-1 under | 95 / +14.4% | 106 / -11.2% (-32 to +9) | 0.29 |
| N8 step-1 line 1.5 | 70 / -2.8% | 84 / -23.9% (-47 to -1) | 0.050 |
| N9 step-1 line 2.5 | 43 / +24.6% | 45 / +7.2% | 0.66 |
| N10 step-1 line 3.5 | 5 | 8 / +37% | 0.51 |
| N11 control: HR worse than consensus (gap < 0) | 4,105 / -8.4% | 5,931 / -8.0% (-10.4 to -5.6) | <1e-6 |
| N12 step-1 gap 3-5% | 81 / +31.8% | 100 / -7.5% | 0.49 |
| N13 step-1 gap 5-10% | 46 / -14.5% | 49 / -5.7% | 0.72 |
| N14 step-1 gap 10%+ | 1 | 4 / +59% | 0.35 |
BH q with 600 prior: all 1.0 except N11 (the loss control, expected from vig). Nothing positive is distinguishable from zero, and every filter that looked good in explore reverted.

## Incremental value of each filter (what the evidence supports)
- Gap threshold: realised ROI tracks claimed EV across the full range (slope 1.006, CI 0.65-1.36, 13,177 lines). The gap IS informative about price quality relative to consensus. The 3% bar versus 1.5% (N3, near-miss) shows no separable ROI difference out of sample (-7.4% vs -5.8%, CIs overlap hugely).
- Pinnacle sign check: lines with gap >= 3% where Pinnacle disagrees (N5) did not do worse (+6.3%, n 64) than those with it (N1); the filter shows no evidence of adding value. Inconclusive (CI +-30%).
- Guard (model veto): vetoed bets did worse (-18.0%, n 35) than passed (-7.4%): direction supports the guard, difference 10.6pp with CI width ~60pp. Inconclusive.
- books_min 4: non-binding where it matters (89% of lines have >= 4 other books; of lines clearing the 3% gap only 2 in the explore window had 2-3 books).
- Line 1.5 is the weakest step-1 cell out of sample (84 bets, -23.9%, p 0.05, q 1.0; exploratory, one of 14). Treat as a hypothesis to test prospectively, not a finding.
- Dec 17-22 stretch the engine did not bet: 31 step-1 lines, 16W-15L, +2.84u.

## NBA (tbl_E, tbl_H)
- S1 pin_solo replay (ev_vs_pin >= 0): explore 304 / +6.0%; validate+holdout 186 / -10.7% (CI -28 to +6.6%), holdout (Dec 9+) 57 / -27.9%.
- S2 rejected (ev_vs_pin < 0): 776 / -8.1% (CI -14.6 to -1.5, p 0.022, q 1.0). The Pinnacle-EV gate does not separate winners from losers out of sample (-10.7% vs -8.1%).
- S3 near-miss ev -3% to 0: 357 / -6.8%. S4 ev >= 2%: 85 / -3.0%. S6 over 51 / -21%; S7 under 135 / -6.7%. All q 1.0.
- H2 dense slope of profit on ev_vs_pin (837 candidates, 29 nights): 0.06 (CI -1.8 to +1.9): no information detected (power low).
- H1 consensus gap in NBA (12,861 first reads B/C/D, >= 4 books): only 34 of 12,861 lines have gap > 0 (HR is priced at or worse than consensus almost everywhere). Slope 2.16 (CI 1.43-2.88, p vs 1 = 0.004): realised loss on worse-priced lines is larger than the proportional de-vig claims. A negative-gap result; the proportional de-vig likely overstates fair for the favourite side at asymmetric prices. Devig sensitivity (Shin/power) is a cycle-2 item.
- Implication: NBA has almost no consensus-gap universe to bet; its only edge candidate is Pinnacle movement, which this data shows no OOS lift on.

Not reconstructable: the engine's reasons for non-picks per read in NBA (reads rows hold `why` text but not outcomes joined to pulls); NHL `others` for the A read beyond what is in odds files; any bet never listed by Hard Rock.
