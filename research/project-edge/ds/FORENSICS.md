# Task 2: Downswing forensics

All cells: flat 1u at the posted Hard Rock price, W/L only, 95% interval = max(iid, night-cluster CR1). Full tables: tbl_A, tbl_F (63 cells), tbl_B, tbl_C, tbl_G, tbl_power, series_*_daily.csv.

## Where the units went
| Month | NHL bets / units | NBA bets / units |
|---|---|---|
| Oct | 35 / +11.03 (hit 68.6%) | 36 / +7.55 (63.9%) |
| Nov | 102 / +8.38 | 113 / +0.83 |
| Dec | 41 / -7.73 (hit 36.6%, BE 45.7%) | 66 / -10.47 (hit 43.9%, BE 51.4%) |
NHL peak +24.85u (Nov 27, bet 127), trough bet 174 (Dec 14): -16.4u. NBA peak +16.7u (Nov 20, bet 120), trough bet 205 (Dec 18): -20.6u.

## Decomposition (EXPLORATORY: 63 cells, none survives q<0.10)
- NHL read pull: B 133 bets +22.4u (+16.8%), C 45 bets -10.7u (-23.8%), p 0.14 each. NHL shots line 1.5: 82 bets -7.0u; 2.5: 51 +10.6u. Overs 51 bets +0.65u; unders 127 +11.0u. Gap 3-4%: 68 bets +17.8u (p 0.05); gap 4-6%: 76 bets -11.8u. A bigger claimed gap did not earn more: gap 6-10% +4.4u (29).
- NHL books: 7+ books 126 bets +9.7u; 6 books 38 bets -0.65u; 5 books 10 bets +0.1u.
- NHL odds band: -130..-110 27 bets -4.6u; +100..+119 55 +7.5u; +120 and up 79 +6.2u.
- NBA: pin_solo 181 bets +3.23u; np1 34 bets -5.32u. Markets: rebounds +5.7u (78), threes -1.8u (49), points -4.5u (58), assists -1.6u (30). Under 155 bets -9.0u, over 60 +6.9u. Claimed EV vs Pinnacle 2-5%: 42 bets 40.5% hit, -9.2u (the higher "edge" bucket did worse). Read B -2.2u, C -0.8u, D +3.8u, X-reads ~0.
- NBA price band: -130..-110 84 bets -7.4u; plus-money +100..+119 51 bets -6.65u; heavy favourite <= -131: 39 bets +5.1u.
Nothing coherent: signs flip between months and splits; every cell interval contains zero except the NHL first-month run (Oct +31%/bet, CI +1% to +62%, p 0.076).

## Was December unusual? (Monte Carlo, tbl_G)
20,000 simulations per row; outcomes drawn at the modelled probability with a shared game factor (within-game correlation 0, 0.15, 0.30) and a 0.02 night factor.
| | H_BE (zero edge at posted price) | H_claimed (rule's own p) |
|---|---|---|
| NHL P(maxDD >= 16.4u) | 0.48-0.53 | 0.27-0.34 |
| NHL P(Dec units <= -7.73, 41 bets) | 0.14-0.17 | 0.09-0.11 |
| NBA P(maxDD >= 20.6u) | 0.29-0.34 | 0.23-0.29 |
| NBA P(Dec units <= -10.47, 66 bets) | 0.11-0.12 | 0.09-0.10 |
| NHL / NBA P(total <= observed) | 0.78 / 0.44 | 0.54 / 0.37 |
Max drawdown over the whole record has no window selection: ordinary under either hypothesis. The "December" window was picked after seeing it, so its 0.09-0.17 is not a significance test. Conclusion: the evidence cannot distinguish "no edge" from "claimed edge" and December is consistent with both. Sim mean under claimed p: NHL +10.2u (realised +11.7u), NBA +2.7u (realised -2.1u): both inside the spread.

## Calibration and edge
- NHL claimed EV sum 9.95u vs realised 11.67u; Brier 0.2477 (p) vs 0.2492 (break-even) vs 0.25 (coin). NBA claimed +2.64u vs -2.10u; Brier 0.2456 vs 0.2462. Both tiny improvements over the price; neither testable at n 178/215.
- NBA claimed mean final EV +4.1% vs realised -1.0%: gap 5pp, SE 7pp.
- NBA `p` is the Pinnacle fair after the move (the market), not an independent model. NHL `p` is 0.8 consensus + 0.2 model.
- Reliability bins: tbl_B_reliability_*.csv (5 quintiles, n 36-43 each: too sparse to read).

## Did any rule ever have an edge?
- CLV (true close): NBA only, 102 bets, mean -1.14pp (CI -2.5 to +0.25, p 0.12), HR own-price move +1.2pp (it moved toward the bet). Coverage 47%: below the 70% my criteria require for CLV to count. NHL: none.
- ROI: NHL +6.6% (p 0.50), NBA -1.0% (p 0.88). Per scope see tbl_A: NHL shots +5.0%, points +11.3% (44 bets), NBA pin_solo +1.8%, np1 -15.7% (34).
- Discovery vs later: NHL +9.3%/bet then +3.7%; NBA pin_solo +7.6% then -12.0%; NBA np1 live -15.7%. Pattern: early strength fades. With 107 + 600 looks that is the expected winner's curse, and I cannot rule out a small real edge.

## Power (tbl_power.csv)
SD per bet 1.09 (NHL, design effect 1.42) / 0.97 (NBA, 1.00). To detect true ROI 5% (one-sided 5%, 80% power): NHL 4,124 bets (1,506 days), NBA 2,339 (620 days). At 3%: 11,456 / 6,497. With FDR-strict alpha (1/700): 14,391 / 8,161. A 40-bet or 300-bet gate cannot tell a +5% rule from a -5% rule.
