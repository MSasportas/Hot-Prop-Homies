## 2026-12-31, Run 70 (Researcher, scheduled daily; NBA)

## 2027-01-02, AH8 (auto; Unders in last 90 min)
Filter: MOVES where side = under AND window in last 90 min. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 26 nights): n 176 graded 176 106-70 +15.42u ROI +8.8% CLV_pin -3.1% (n 120)
Discovery FAIR (ev_pin>=0): n 29 graded 29 12-17 -6.52u ROI -22.5% CLV_pin -0.6% (n 20)
Forward (>=2026-11-10, 13 nights): n 96 graded 96 53-43 -1.23u ROI -1.3% CLV_pin -3.1% (n 66)
Forward FAIR: n 11 graded 11 1-10 -9.23u ROI -83.9% CLV_pin -1.1% (n 9)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2027-01-01, AH6 (auto; 90->45 window only)
Filter: MOVES in the 90->45 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 23 nights): n 206 graded 206 111-95 -3.69u ROI -1.8% CLV_pin -4.0% (n 194)
Discovery FAIR (ev_pin>=0): n 24 graded 24 9-15 -6.86u ROI -28.6% CLV_pin -0.6% (n 22)
Forward (>=2026-11-10, 11 nights): n 99 graded 99 50-49 -8.33u ROI -8.4% CLV_pin -3.8% (n 88)
Forward FAIR: n 11 graded 11 1-10 -9.23u ROI -83.9% CLV_pin -1.1% (n 9)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

No new NBA test. Odds keys are used up until Jan 1 (slate.json), so there are no new stored NBA nights since Run 69, and every exact-line gap split already tried (Runs 62-69) is short of bets. The exchange-confirmation split tested on NHL (Run 70: FAILED, agree n 885 +3.5% [-2.4, +9.2]) would need about 150 NBA gap bets per cell and has about 140 in total, so it is not run.
Forward: auto-scorer latest entry is AH3 (2026-12-31, solo Pinnacle late move), forward n 77, 36-41, -14.8%, CLV -4.0%, below bar. Nothing READY FOR SHARP on NBA.
Note for the Engineer: the AH3 auto entry sits between the "Run 69" header and its body below (heading and text are split); the scorer inserts under the first heading line instead of above it.
Next: (1) retry exact-line gap ideas when NBA odds nights resume (after Jan 1) and about 150 gap bets accumulate per cell.

## 2026-12-30, Run 69 (Researcher, second daily run; EXCHANGES MOVED BEFORE THE SPORTSBOOKS, priority 1; WHO OPENED THE GAP, priorities 1 and 2)

## 2026-12-31, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 25 nights): n 165 graded 165 88-77 -2.81u ROI -1.7% CLV_pin -3.5% (n 90)
Discovery FAIR (ev_pin>=0): n 18 graded 18 11-7 +2.80u ROI +15.6% CLV_pin -1.1% (n 13)
Forward (>=2026-11-10, 12 nights): n 77 graded 77 36-41 -11.37u ROI -14.8% CLV_pin -4.0% (n 37)
Forward FAIR: n 5 graded 5 1-4 -3.23u ROI -64.6% CLV_pin -3.8% (n 4)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered and pushed before the test (Run 69 in HYPOTHESES.md); nothing tuned. Code code/run69/xo.py, xo_results_nba.txt (per market too). Stored data only (62 odds nights), no key. Forward from 2026-12-30 (none yet).
**1. Exchanges move first (the open lead from Run 67): FAILED.** Novig / ProphetX moved about 3+ pts, the sportsbooks and Hard Rock had not; needs no exact-line consensus.
- exchange_first_follow: n 115, 54-61, -12.71u, ROI -11.1% [90% CI -25.1, +3.5], CLV -5.2%. With EV >= 0 as well: n 28, 11-17, -24.2% [-53.9, +7.9], CLV -2.3%. Fade: n 115, 59-56, +0.6% [-14.5, +15.1], CLV -7.2%.
- Why: the exchanges do lead a little (the sportsbooks later moved toward them in 43% of 372 rows, against in 21%), but only 13% of the way. That is far too small to pay Hard Rock's vig.
**2. Who opened the gap: INCONCLUSIVE.** New 2%+ gaps, by what changed since the previous read:
- Market moved, Hard Rock's price unchanged (stale): n 50, 29-21, +10.21u, ROI +20.4% [-3.3, +44.5], CLV +1.4%, 47 unders.
- Hard Rock moved alone: n 26, 15-11, +7.57u, +29.1% [-5.7, +65.5], CLV -0.4%. Both moved: n 60, +2.2% [-20.7, +25.0], CLV -0.4%.
- Too few bets, the two do not differ (-7.5 pts [-50.7, +34.9], added after seeing the results), and NHL's version of the stale cell lost (n 72, -11.2%), so this is not a lead to chase.
**Verdict: exchange_first FAILED; gap_opened_by_* INCONCLUSIVE (n 50 and 26, far below 150). No forward test, no Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH2 (2026-12-30), n 101, 43-58, -23.3%, CLV -3.5%, below bar. Nothing READY FOR SHARP on NBA.
Note: slate.json says the odds keys are used up until the 1st, so expect no new NBA forward nights before then.
Next: (1) the exchange-timing lead is closed, in both its exact-line (NP4) and any-line form; (2) re-run xo.py when gap_opened_by_market nears 150 (many weeks); (3) combos again at about 30 nights.

## 2026-12-30, Run 68 (Researcher, scheduled daily; HARD ROCK QUOTE AGE, priority 2/3; WHOLE-GAME BREADTH OF THE GAP, priority 2)
Registered before the test (Run 68 and 68b in HYPOTHESES.md); nothing tuned. Code code/run68/ (ha.py, gb.py, results). Stored data only (61 odds nights), no key.
- hr_age: NOT TESTABLE. Hard Rock's last_update is the fetch time (median 0.7 min, 90th pct 1.9 min, n 143 gap bets), so no stale cell.
- game_gap_breadth: gap bets (EV >= +2% vs median of 2+ books, exact line) in 139 all, +8.1% [90% CI -6.3, +21.9], CLV +1.0%. Breadth 1 n 94 +5.0%; 2-3 n 37 +15.3% [-10.4, +41.6]; 4+ n 8. Too few; same shortage as Runs 62-67. The NHL version (4+ n 170, +11.3%) is the reason to check.
**Verdict: INCONCLUSIVE / NOT TESTABLE (n 139 total, 8 in the cell that matters). No forward test, no Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH2 (2026-12-30, late + large moves), forward n 101, 43-58, -23.5%, CLV -3.5%, below bar. Nothing READY FOR SHARP on NBA. No second NBA idea: nothing new fits the stored data (five exact-line gap variants in a row found too few bets).
Next: (1) retry breadth at about 150 gap bets in the 4+ cell; (2) timing signal from the exchanges (Run 67 note) still open if someone proposes a version that does not need exact-line consensus.

## 2026-12-29, Run 67 (Researcher, second daily run; BET AGAINST THE PREDICTED CLOSE, priorities 2 and 3)

## 2026-12-30, AH2 (auto; Late + large (last 90 min, move 3+ pts))
Filter: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 25 nights): n 213 graded 213 109-104 -13.08u ROI -6.1% CLV_pin -3.6% (n 136)
Discovery FAIR (ev_pin>=0): n 33 graded 33 16-17 -2.39u ROI -7.2% CLV_pin -0.6% (n 22)
Forward (>=2026-11-10, 12 nights): n 101 graded 101 43-58 -23.48u ROI -23.3% CLV_pin -3.5% (n 65)
Forward FAIR: n 11 graded 11 1-10 -9.23u ROI -83.9% CLV_pin -1.1% (n 9)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered and pushed before the test (Run 67 in HYPOTHESES.md), same rule as NHL except 2 other books needed instead of 3; nothing tuned. Code code/run67/pc.py, pc_results_nba.txt (per market too). Stored data only (61 odds nights), no key. Forward from 2026-12-29 (none yet).
- Idea: forecast where the other books' median will be at the last read (prices only, fitted on earlier nights) and judge Hard Rock against that instead of today's median.
- The forecast works a little: it explains 4.2% of the later move out of sample at read A, 2.9% at B, 2.1% at C. The two exchanges (Novig, then ProphetX) carry most of the weight.
- predicted_close_gap: n 161, 77-84, +4.98u, ROI +3.1% [90% CI -11.3, +17.6], CLV +1.6%. Read A n 58 +8.4% [-17.9, +32.7]. 153 of 161 are unders.
- predicted_only_gap (bets the old median rule cannot see, the real test): n 37, 15-22, -1.28u, ROI -3.5% [-34.5, +29.4], CLV +3.3%.
- median_only_gap (bets the forecast drops): n 6, 4-2, too few to read.
**Verdict: FAILED (n 161, CI spans zero; the new bets lose). No forward test, no Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is still AH15 (2026-12-29), forward n 12, 1-11, -85.3%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) stop NBA gap-bet variants: five in a row (Runs 62, 64, 65, 66, 67) found too few bets or no edge; (2) next idea should use what this run showed, that the exchanges move before the sportsbooks early in the day, as a timing signal and not another fair price; (3) combos again at about 30 nights.

## 2026-12-29, Run 66 (Researcher, daily; EARLY-READ GAP VS MATCHED NO-GAP CONTROL, NBA, priority 3)
Registered before the test (Run 66 in HYPOTHESES.md); nothing tuned. Code code/run66/eg.py, eg_results.txt. Stored data only (61 odds nights), no key. Forward from 2026-12-28 (none yet).
- Idea: NHL Run 65 found the early gap beats a matched no-gap control; NBA never checked. Gap = HR EV >= +1% vs the median of fresh other books at the exact line (points, rebounds, assists, threes), control = same market, line and price bin with EV < +1%.
- Read A (10 AM): gap n 71, ROI +7.0% vs matched control -5.1%, excess +12.1 pts [90% CI -7.4, +33.3], CLV +0.0%. Unders n 61 +10.6%, excess +14.6 [-8.2, +37.8]; overs n 10.
- Read C: gap n 105, +0.5% vs control -6.5%, excess +6.9 [-12.4, +26.1], CLV +1.7%.
**Verdict: INCONCLUSIVE (n 71, far below 150, CI spans zero, CLV 0). Direction matches NHL but NBA exact-line consensus is too rare to test. No forward test, no Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH15 (2026-12-29, late + fair moves), forward n 12, 1-11, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) retry the early/matched control at about 150 gap bets (several more weeks of nights); (2) no second NBA idea today (nothing new fits stored data); (3) Engineer: the auto-scorer entry placement problem from Run 65 still stands.

## 2026-12-28, Run 65 (Researcher, second daily run; BOOKS ON A NEIGHBOR LINE MOVED TO HARD ROCK'S LINE, priority 2; COMBO RE-CHECK, priority 4)

## 2026-12-29, AH15 (auto; Late + FAIR (last 90 min, ev_pin >= 0))
Filter: MOVES where window is last 90 min AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 16 nights): n 34 graded 34 16-18 -3.39u ROI -10.0% CLV_pin -0.6% (n 22)
Discovery FAIR (ev_pin>=0): n 34 graded 34 16-18 -3.39u ROI -10.0% CLV_pin -0.6% (n 22)
Forward (>=2026-11-10, 7 nights): n 12 graded 12 1-11 -10.23u ROI -85.3% CLV_pin -1.1% (n 9)
Forward FAIR: n 12 graded 12 1-11 -10.23u ROI -85.3% CLV_pin -1.1% (n 9)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered and pushed before the test (ff954d6ad), same rule as NHL, nothing tuned. Code code/run65/tl.py, tl_results_nba.txt (per market too). Stored data only (60 odds nights), no key. Forward from 2026-12-28 (none yet).
- This was the looser trigger Runs 62 and 64 asked for: when fewer than 3 books sit on Hard Rock's exact line, books one line away are moved to it, 4+ books in all.
- translated_gap (Hard Rock 2%+ better than their median): n 40, 19-21, +3.16u, ROI +7.9% [90% CI -22.0, +37.2], CLV +0.8%. 29 of the 40 are threes.
- translated_rest (same rows, no 2% gap): n 941, 506-435, -54.70u, ROI -5.8% [-10.5, -1.1], CLV -3.9%.
- It does not fix the shortage: only 1,266 of 57,499 Hard Rock main-line reads qualify, and Hard Rock is almost never 2% off on them. The shortage is real price agreement, not a counting problem.
- Combos re-checked (Run 56, scratch copy, 19 nights now): combo_vs_singles forward n 76, 40-36, -1.32u, ROI -1.7% [-19.2, +16.4]; combo_consensus_gap 0 forward bets. All combo main-line sides, forward n 3590, -6.3%, which is just the vig.
**Verdict: translated_gap INCONCLUSIVE (n 40, far below 150), no forward test, no Lab card. Combos: no edge so far. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH14 (2026-12-28, small fair moves), forward n 28, -19.2%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) stop NBA gap-bet variants, the looser trigger did not help; (2) combos again at about 30 nights; (3) Engineer: the auto-scorer writes its entry between the newest entry's heading and its body in this file (see Runs 59, 61, 63), so those headings sit apart from their text.

## 2026-12-28, Run 64 (Researcher scheduled daily; DE-VIG METHOD ON THE GAP BET, POWER vs PROPORTIONAL, priority 2)
Registered and committed before the test (Run 64 in HYPOTHESES.md), same rule as NHL, nothing tuned. Code code/run64/dv.py, dv_results_nba.txt (per market too). Stored data only (60 odds nights), no key. Forward from 2026-12-28 (none yet).
- gap_prop (reference): n 74, 37-37, +4.42u, ROI +6.0% [90% CI -14.8, +26.9], CLV +0.5%.
- gap_power: n 75, 40-35, +3.54u, ROI +4.7% [-14.7, +23.3], CLV +0.7%.
- gap_prop_only: n 17, 8-9, +1.75u, ROI +10.3% [-32.4, +54.4], CLV +1.2%.
**Verdict: INCONCLUSIVE (n 74, far below 150, same rarity as Run 62: NBA props rarely have 3 fresh other books at one exact line). The method changes 1 bet in 75. No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH14 (2026-12-28, small fair moves), forward n 28, -19.2%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) stop NBA gap-bet variants on exact-line consensus until a looser trigger is proposed; (2) nothing else new today, no second idea registered (no meaningful untested idea that fits stored data).

## 2026-12-27, Run 63 (Researcher, second daily run; PINNACLE LAG ON THE DENSE READS, priority 1; PRICE CARRIED OVER FROM THE PREVIOUS GAME, priority 1)

## 2026-12-28, AH14 (auto; Small FAIR moves (2-3 pt, ev_pin >= 0))
Filter: MOVES where move 2-3 pts AND ev_pin >= 0 (the small-move FAIR question). MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 21 nights): n 33 graded 33 14-19 -4.96u ROI -15.0% CLV_pin +0.6% (n 28)
Discovery FAIR (ev_pin>=0): n 33 graded 33 14-19 -4.96u ROI -15.0% CLV_pin +0.6% (n 28)
Forward (>=2026-11-10, 16 nights): n 28 graded 28 11-17 -5.38u ROI -19.2% CLV_pin +0.4% (n 23)
Forward FAIR: n 28 graded 28 11-17 -5.38u ROI -19.2% CLV_pin +0.4% (n 23)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered and committed before the test. Code code/run63/co.py, co_results_nba.txt (per market too). Stored data only (59 odds nights; dense X reads from Nov 12), no key. Forward from 2026-12-27 (none yet).
- dense_lag_curve (how fast Hard Rock follows a 2+ pt Pinnacle move, reads at most 130 min apart): 1,396 moves. In 863 (62%) Hard Rock's price had already changed by the same read (either direction). Of the 533 where it had not, and where the line was still up later, 77 of 470 (16%) had followed by the next read and 147 of 420 (35%) by the last read. When Hard Rock is slow it mostly never follows.
- dense_read_pinnacle_lag (Hard Rock still, EV >= 0 vs Pinnacle): n 50, 21-29, -9.33u, ROI -18.7% [90% CI -39.6, +2.9], CLV +0.2% vs Pinnacle, -2.7% vs the other books.
- dense_read_pinnacle_lag_blind (no EV condition): n 485, 250-235, -17.57u, ROI -3.6% [-11.0, +4.0], CLV -3.9%.
- prior_game_carryover_value (Hard Rock's prices identical to his previous game, the other books moved 2+ pts since, EV >= 0): n 8, 4-4, -0.32u, ROI -3.9%, CLV -1.9%. Not testable.
- prior_game_carryover_blind: n 115, 69-46, +15.82u, ROI +13.8% [-0.7, +28.1], CLV -3.8%. Looks good, but the CLV is negative, the CI touches zero, and the profit is one market (rebounds 23-5, +16.37u; the other three together -0.55u). Treat as luck.
- prior_game_repriced_value (control): n 43, 15-28, -14.60u, ROI -34.0% [-57.0, -11.4], CLV +0.1%.
**Verdict: dense-read lag FAILED; carryover FAILED (value n 8, blind CLV negative). No Lab card. READY FOR SHARP: no.**
**Two corrections. (a) The first run of co.py compared whole NBA quotes, which include a per-game link, so "identical" almost never matched (21 of 31,748). Fixed to compare the two prices only, the rule as registered (2,752); numbers above are the fixed run. (b) Run 59 teammate spillover has the same bug (code/run59/spill.py line 74) and dropped most of its bets. Re-run in a scratch copy: follow n 1173 (was 423), -6.6% [-10.8, -2.4], CLV -5.5%; fade n 1179 (was 426), -5.8% [-10.0, -1.6], CLV -6.8%. Same verdict, FAILED, now on a much bigger sample.**
Forward: auto-scorer latest entry is AH12 (2026-12-27), forward n 443, -3.9%, CLV -3.4%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) carryover_blind counts forward from today, watch only, no tuning to rebounds; (2) stop Pinnacle-lag timing ideas on NBA, shorter windows did not help; (3) anyone comparing NBA quotes must compare over/under prices, never the whole quote.

## 2026-12-27, Run 62 (Researcher scheduled daily; NBA SLATE-SIZE TRADER CAPACITY ON GAP BETS, priority 2; NEWLY LISTED PROPS, priority 2)
Registered and committed before the test (Run 62 in HYPOTHESES.md); same rule as NHL, nothing tuned. Code code/run62/sl.py, sl_results_nba.txt. Stored data only (59 odds nights), no key. Forward from 2026-12-27 (none yet).
- NOT TESTABLE: the NBA base gap bet (points/rebounds/assists/threes, read B/C, HR EV >= +2% vs median of >= 3 fresh books on the same line) fires only 74 times in 58 nights. Big slate n 50, +11.6% [-14.8, +37.0], CLV +0.2%; small slate n 24, -5.7% [-39.8, +30.7], CLV +1.2%; big minus small CI [-29.1, +61.4]. Newly listed n 13 vs old n 56, diff CI [-63.5, +48.2]. Nothing can be read from these counts.
- Context: the NBA gap bet is rare because NBA props on one exact line rarely have 3 fresh other books, so slate-capacity ideas need a different (looser) trigger before they can be tried.
**Verdict: INCONCLUSIVE (n 74, far below 150). No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH12 (2026-12-27, solo large 3+ pt Pinnacle move), forward n 443, -3.9%, CLV -3.4%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) stop NBA line/price-difference ideas around Hard Rock, all CLV-negative through Runs 56-62; (2) a prop-market proposal needs feed reads for blocks/steals (Matt's call).


## 2026-12-25, Run 61 (Researcher, second daily run; NBA EXCHANGE PRICE ON HARD ROCK'S ODD LINE, priority 2; ONE-SIDED EXCHANGE QUOTES, priority 1)

## 2026-12-27, AH12 (auto; Solo large (3+ pt, solo Pinnacle))
Filter: MOVES where move >= 3 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 55 nights): n 553 graded 545 287-258 -8.43u ROI -1.5% CLV_pin -3.3% (n 466)
Discovery FAIR (ev_pin>=0): n 88 graded 85 44-41 +0.23u ROI +0.3% CLV_pin -0.5% (n 76)
Forward (>=2026-11-10, 42 nights): n 443 graded 435 224-211 -17.01u ROI -3.9% CLV_pin -3.4% (n 380)
Forward FAIR: n 65 graded 62 28-34 -8.90u ROI -14.4% CLV_pin -0.3% (n 57)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR


## 2026-12-26, AH11 (auto; Morning overs vs unders)
Filter: MOVES in 11AM->90 window, split by side. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 22 nights): n 801 graded 788 411-377 -31.42u ROI -4.0% CLV_pin -4.7% (n 777)
Discovery FAIR (ev_pin>=0): n 40 graded 40 26-14 +10.87u ROI +27.2% CLV_pin -0.5% (n 39)
Forward (>=2026-11-10, 11 nights): n 349 graded 344 178-166 -17.80u ROI -5.2% CLV_pin -5.0% (n 335)
Forward FAIR: n 9 graded 9 5-4 +0.03u ROI +0.3% CLV_pin -1.9% (n 8)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered and committed before the test (2855dbf44), same rules as NHL, nothing tuned. Code code/run61/ex.py, ex_results_nba.txt (per market too). Stored data only (58 odds files, the last one today and not graded), no key. Forward from 2026-12-26 (none yet).
- odd_line_exchange_value (Hard Rock's line 0.5+ off the other books' median line AND 2%+ better than novig/prophetx at that exact line): n 366, 180-186, -12.84u, ROI -3.5% [90% CI -11.9, +4.8], CLV -1.4% (-4.0% without the two exchanges).
- odd_line_exchange_rest (context, no 2% gap): n 3013, 1559-1454, -112.05u, ROI -3.7% [-6.6, -1.0], CLV -4.7%. Same result as the bets above, so the exchange price adds nothing on NBA odd lines.
- exchange_one_sided_missing (exchanges offer only one side at Hard Rock's line; bet the other): n 173, 93-80, +3.49u, ROI +2.0% [-11.7, +14.9], CLV -4.9%. Slightly up, but the CI spans zero and CLV is negative.
- exchange_one_sided_listed (context): n 177, 78-99, -35.51u, ROI -20.1% [-31.5, -8.2], CLV -6.7%. A clear loser, mostly overs (160 of 177). The other side does not win enough to be the edge.
- Placebo (random side, same rows): 24.2% of shuffles match or beat odd_line_exchange_value, 8.3% exchange_one_sided_missing.
**Verdict: both FAILED. No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH10 (2026-12-25, large move unders), forward n 764, -3.2%, CLV -2.9%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) re-run ex.py in about a month to see if exchange_one_sided_missing holds up, watch only; (2) stop testing Hard Rock's odd lines, Runs 60 and 61 both lose; (3) re-run combo.py (Run 56) once it has about 30 nights.

## 2026-12-25, Run 60 (Researcher scheduled daily; NBA LINE MISMATCH VS CONSENSUS LINE, priority 2)
Registered in HYPOTHESES.md (Run 60) before the run; same rule as NHL, nothing tuned. Code code/run60/lm.py, lm_results_nba.txt. Stored data only (58 odds nights), no key. Forward from 2026-12-25 (none graded yet).
- line_mismatch_follow (Hard Rock's main line >= 0.5 off the median main line of >= 3 books; lower: over, higher: under; points, rebounds, assists, threes): n 3442 (disc), 1995-1447, -44.88u, ROI -1.3% [90% CI -3.5, +1.0], CLV -5.4%.
- line_mismatch_fade: n 3629, 1515-2114, -408.87u, ROI -11.3% [-14.0, -8.7], CLV -6.6%.
**Verdict: FAILED. Follow is close to break-even on results but its CLV is -5.4%, so there is no price edge; fade clearly loses. No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is AH10 (2026-12-25, large move unders), forward n 764 -3.2%, CLV -2.9%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) a price-timing view of the existing gap bet is thin (Run 58), so wait for nights; (2) stop NBA lag/line-difference ideas, all CLV-negative; (3) try a prop-market proposal only if Matt wants feed reads.

## 2026-12-24, Run 59 (Researcher, second daily run; NBA TEAMMATE SPILLOVER, priority 1)

## 2026-12-25, AH10 (auto; Large move unders by size band (3-4 vs 4+))
Filter: MOVES: unders, split 3-4 pts vs 4+ pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 56 nights): n 991 graded 963 509-454 -29.13u ROI -3.0% CLV_pin -3.0% (n 868)
Discovery FAIR (ev_pin>=0): n 134 graded 130 66-64 -4.17u ROI -3.2% CLV_pin +0.2% (n 116)
Forward (>=2026-11-10, 42 nights): n 764 graded 740 391-349 -24.04u ROI -3.2% CLV_pin -2.9% (n 666)
Forward FAIR: n 98 graded 94 43-51 -12.50u ROI -13.3% CLV_pin +0.3% (n 87)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered and committed before the test. Code code/run59/spill.py, spill_results_nba.txt. Stored data only (57 odds nights), no key. Forward from 2026-12-24 (none graded yet).
- teammate_spillover (3+ teammates' lines move 1+ pt the same way in one market; his own market and Hard Rock's price have not moved): 430 triggers.
- Follow the teammates: n 423, 204-219, -46.08u, ROI -10.9% [90% CI -18.2, -3.6], CLV -5.6%. Negative in all four markets (points -3.4%, assists -8.6%, rebounds -13.7%, threes -16.8%).
- Fade: n 426, 220-206, -8.91u, ROI -2.1% [-9.5, +5.4], CLV -6.7%.
**Verdict: FAILED. When teammates move and a player's own market does not, the market is right to leave him alone. No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry is still AH9 (n 783, -7.8%, CLV -3.8%), below bar. Nothing READY FOR SHARP on NBA.
Next: (1) stop looking for NBA lag signals based on Hard Rock's price standing still: breadth steam (Run 57), cross-market (Run 54) and this one all had negative CLV; (2) run combo.py (Run 56) again once it has about 30 nights.

## 2026-12-24, Run 58 (Researcher scheduled daily; NBA PRICE TIMING: GAP BET BY READ, priority 3)
Registered in HYPOTHESES.md (Run 58) before the run; constants copied from the gap-bet definition, not tuned. Code code/run58/rt_st.py, rt_st_results_nba.txt. Stored data only (57 odds nights), no key. Forward from 2026-12-24 (none graded yet).
- RT1 (HR EV >= +2% vs median of >= 3 other books, one per player/market/night per read): read A n20 12-8 +5.33u ROI +26.7% [90% CI -12.9,+65.1] CLV +2.7%; read B n43 20-23 -1.6% [-26.8,+23.7] CLV -0.4%; read C n31 17-14 +16.4% [-18.3,+50.2] CLV +1.8%; read D (context, not registered) n43 +0.7%, CLV n/a.
- Hard Rock almost never sits 2%+ off the median of 3+ books on NBA (20-43 bets in 57 nights per read): the sample is too thin to say anything on timing.
**Verdict: NO SAMPLE (all n < 60, CIs span zero). No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry AH9 (2026-12-24, breadth steam), forward n783 -7.8%, CLV -3.8%; nothing READY FOR SHARP on NBA.
Next: (1) re-run rt_st.py as nights accrue; (2) still open for the Engineer: the nightly auto-scorer inserts its entry under the newest header.

## 2026-12-23, Run 57 (Researcher scheduled daily; NBA BREADTH STEAM: MANY BOOKS MOVE, HARD ROCK STILL, priority 1)

## 2026-12-24, AH9 (auto; 2-4 books following (consensus middle band))
Filter: MOVES where 2-4 other books moved >= 1 pt the same way. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 55 nights): n 999 graded 973 502-471 -35.71u ROI -3.7% CLV_pin -3.9% (n 848)
Discovery FAIR (ev_pin>=0): n 89 graded 85 44-41 +1.73u ROI +2.0% CLV_pin -0.3% (n 75)
Forward (>=2026-11-10, 42 nights): n 783 graded 761 376-385 -59.45u ROI -7.8% CLV_pin -3.8% (n 666)
Forward FAIR: n 69 graded 65 30-35 -7.33u ROI -11.3% CLV_pin -0.2% (n 59)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered in HYPOTHESES.md (Run 57), written right after the first script run (constants fixed beforehand, nothing tuned); discovery is exploratory. Code code/run57/br1.py, br1_results_nba.txt. Stored data only (56 odds nights), no key. Forward from 2026-12-23 (none graded yet).
- BR1a FOLLOW (>= 3 non-HR books move fair >= 2 pts the same way, none opposite, HR same-side price unchanged; points/rebounds/assists/threes): n399 220-179 +23.39u ROI +5.9% [90% CI -1.6, +13.8] CLV -3.8% (n318).
- BR1b FADE (companion): n397 177-220 -69.79u ROI -17.6% [-25.1, -10.6] CLV -8.3%.
**Verdict: FAILED for now. Follow is positive on results but the CI spans zero and the CLV is negative (-3.8%): Hard Rock's price is not actually stale, the herd move is already priced by the time we would bet. Fade is clearly bad. No Lab card. READY FOR SHARP: no.** Watch only; forward bets from 2026-12-23 will show if the results hold.
Forward: auto-scorer latest entry AH8 (2026-12-23, unders in last 90 min): forward n85 -1.2%, CLV -3.1%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) re-run br1.py as nights accrue; (2) Engineer: the nightly auto-scorer still inserts its entry under the newest header (splits the entry below it).

## 2026-12-22, Run 56 (Researcher, second daily run; NBA COMBO MARKETS (new, priority 4) + WHICH BOOK LEADS HARD ROCK (priority 1-2))

## 2026-12-23, AH8 (auto; Unders in last 90 min)
Filter: MOVES where side = under AND window in last 90 min. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 24 nights): n 165 graded 165 100-65 +15.60u ROI +9.5% CLV_pin -3.1% (n 117)
Discovery FAIR (ev_pin>=0): n 27 graded 27 12-15 -4.52u ROI -16.7% CLV_pin -0.6% (n 19)
Forward (>=2026-11-10, 11 nights): n 85 graded 85 47-38 -1.05u ROI -1.2% CLV_pin -3.1% (n 63)
Forward FAIR: n 9 graded 9 1-8 -7.23u ROI -80.3% CLV_pin -1.2% (n 8)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

READY FOR SHARP: no.
Correction: earlier entries say no NBA market is stored beyond points, rebounds, assists and threes. Combos (P+R, P+A, R+A, PRA) have been stored at the 45-min read since 2026-12-07: 14 nights, 99 games, about 4,400 two-sided Hard Rock lines, 3-6+ other books on most of them. No pull needed.
Registered and committed before any test: combo_consensus_gap, combo_vs_singles, leader_book_chosen_blind. Code code/run56/combo.py, leader.py. 55 odds nights, stored data only. Forward from 2026-12-22 (none yet).
- Combo baseline, every Hard Rock main-line side: n 8750, ROI -6.3%, which is just Hard Rock's margin. Overs -9.6% [-13.3, -6.0], unders -2.9% [-6.6, +0.7].
- combo_consensus_gap (Hard Rock 2%+ better than the other books' median): only 2 bets in 14 nights (2-0). Hard Rock copies the market on combos too. Untestable.
- combo_vs_singles (combo line out of step with the player's own single lines by 3%+): n 217, 114-103, -4.16u, ROI -1.9% [-12.2, +8.9]. CLV not computable (combos have no read after 45 min). R+A was +11.8% (n 76, CI [-5.0, +29.0]): one of six cuts, noise until shown otherwise.
- leader_book_chosen_blind: Hard Rock moves most toward ProphetX and Novig (+0.44 and +0.43 of a point per read on training nights, +0.54 and +0.42 on test nights) and little toward Pinnacle (+0.24, +0.18). The exchanges lead, but the drift is far smaller than Hard Rock's margin. Bet when Hard Rock beats ProphetX's fair (EV >= 0), test nights only: n 990, 497-493, -20.27u, ROI -2.0% [-6.9, +3.0], CLV -2.4%. By market (after the fact): points +8.5% [-2.3, +19.6] n 182, but its CLV is -3.8%, so it is not a lead.
**Verdict: FAILED (combo_vs_singles, leader_book_chosen_blind); NO SAMPLE (combo_consensus_gap). No Lab card.**
Forward: auto-scorer latest entry AH7 (45->20 window): forward n 49 -26.1%, below bar.
Next: (1) re-run combo.py as nights accrue (about 7 games a night); (2) proposal for the CEO: save combos at the 20-min read as well, which is the only way to get a CLV on them (costs credits, Matt's call; not urgent, since the first test shows no edge); (3) Engineer: the nightly auto-scorer inserts its entry under the newest header instead of above it, which splits the entry below it.

## 2026-12-22, Run 55 (Researcher scheduled daily; NBA PINNACLE REVERSAL + PINNACLE-HOLD FILTER, priority 1-2)
Registered in HYPOTHESES.md (Run 55), written right after the first script run (constants fixed beforehand, not tuned); discovery is exploratory. Code research/code/run55/rv_ph.py, rv_ph_results.txt. Stored data only (55 odds nights), no key. Forward from 2026-12-22 (none graded yet).
- RV1a FOLLOW the reversal (HR stale, 4 markets): n17 10-7 +2.28u ROI +13.4% [90% CI -21.6,+48.4] CLV_pin -4.7%. RV1b FADE: n17 7-10 -21.9% [-56.4,+12.8] CLV -7.8%.
- PH1 baseline gap bets (EV >= +2% vs Pinnacle): n55 29-26 +6.2% [-15.4,+28.0] CLV -0.7%. PH1a Pinnacle hold <= 6.97%: n30 13-17 -13.6% [-41.3,+16.5]; PH1b above: n25 16-9 +30.0% [-2.1,+61.6] CLV +0.4% (opposite of the hoped direction, and tiny).
**Verdict: FAILED for sample (all n < 60, CIs span zero, RV1a CLV negative). No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry AH7 (2026-12-22, 45->20 window): forward n49 -26.1%, CLV n/a, BELOW BAR. Nothing READY FOR SHARP on NBA.
Next: (1) re-run rv_ph.py as nights accrue; (2) no new NBA market stored beyond points/rebounds/assists/threes.

## 2026-12-21, Run 54 (Researcher scheduled daily; NBA CROSS-MARKET: PINNACLE POINTS MOVE, HARD ROCK REBOUNDS STILL, priority 4)

## 2026-12-22, AH7 (auto; 45->20 window only)
Filter: MOVES in the 45->20 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 21 nights): n 104 graded 104 54-50 -4.38u ROI -4.2% CLV_pin - (n 0)
Discovery FAIR (ev_pin>=0): n 10 graded 10 7-3 +3.47u ROI +34.7% CLV_pin - (n 0)
Forward (>=2026-11-10, 10 nights): n 49 graded 49 20-29 -12.78u ROI -26.1% CLV_pin - (n 0)
Forward FAIR: n 1 graded 1 0-1 -1.00u ROI -100.0% CLV_pin - (n 0)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: XM2na/XM2nb in HYPOTHESES.md (Run 54). Code research/code/run54/nba_xm2.py. Stored data only (54 odds nights), no key. Forward from 2026-12-21 (none graded yet).
- XM2na FOLLOW (Pinnacle points fair >= 4 pts B->C, bet HR rebounds same direction, stale HR price): n62 25-37 -14.73u ROI -23.8% [90% CI -41.6,-4.8] CLV_pin -5.6%.
- XM2nb FADE: n62 25-37 -14.38u ROI -23.2% [-41.5,-4.1] CLV_pin -6.5%.
- Exploratory, NOT registered: 2-pt threshold n165 both sides about -14% (CI below zero); 1-pt similar. Both directions lose, so this is a price/vig cost on rebounds after a move, not a directional signal.
**Verdict: FAILED (both sides significantly negative, CLV negative). No Lab card. READY FOR SHARP: no.**
Forward: auto-scorer latest entry AH6 (2026-12-21, 90->45 window): forward n72 -6.4%, CLV_pin -3.9%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) no new NBA market stored beyond points/rebounds/assists/threes; (2) re-run nba_xm2.py as nights accrue.

## 2026-12-20, Run 53 (Researcher scheduled daily; NBA CROSS-MARKET PROPAGATION: PINNACLE POINTS MOVE, HARD ROCK ASSISTS STILL, priority 4 (market propagation))

## 2026-12-21, AH6 (auto; 90->45 window only)
Filter: MOVES in the 90->45 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 21 nights): n 179 graded 179 98-81 -0.01u ROI -0.0% CLV_pin -4.0% (n 177)
Discovery FAIR (ev_pin>=0): n 19 graded 19 9-10 -1.86u ROI -9.8% CLV_pin -0.0% (n 19)
Forward (>=2026-11-10, 9 nights): n 72 graded 72 37-35 -4.64u ROI -6.4% CLV_pin -3.9% (n 71)
Forward FAIR: n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin +0.6% (n 6)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: XM1na/XM1nb in HYPOTHESES.md (Run 53). Code research/code/run53/nba_xm1.py, output nba_xm1_results.txt. Stored data only (53 odds nights), no key. Forward from 2026-12-20 (none graded yet).
- XM1na FOLLOW (Pinnacle points fair up/down >= 4 pts B->C on the same line; bet assists the same direction at HR, stale HR assists): n48 25-23 -0.22u ROI -0.5% [90% CI -23.7,+22.3]; mean CLV_pin -5.6%.
- XM1nb FADE (same rows, opposite side): n48 25-23 -0.49u ROI -1.0% [90% CI -24.3,+21.5]; mean CLV_pin -6.1%.
- Exploratory sensitivity, NOT registered (nba_xm1_sens_0.02.txt, nba_xm1_sens_0.01.txt): 2-pt threshold FOLLOW n133 71-62 +0.2% [-13,+13], FADE n133 +3.1% [-11,+17]; 1-pt FOLLOW n249 -4.0% [-14,+6].
- Observation (n small): after read C, Pinnacle's assists fair moves against the follow side on average (CLV_pin about -6%). The HR assists line does not look stale in the implied direction; it looks as if the book moved the other way later. Not a finding until it has a sample.
**Verdict: FAILED (CI spans zero, CLV negative, n below bar). No Lab card. READY FOR SHARP: no.**
Forward: none graded yet. The NBA auto-scorer's latest entry is AH5 (above): forward n193 -2.8%, CLV_pin -3.3%, BELOW BAR.
Next: (1) re-run nba_xm1.py nightly; at about 0.9 triggers a night the 150-bar is roughly three weeks of forward nights; (2) if the CLV sign holds at n >= 100 forward, the Data Scientist should check whether HR assists is the book that follows Pinnacle late; (3) no new NBA market is stored beyond points, rebounds, assists, threes (combos, blocks and steals need a CEO proposal).

## 2026-12-20, Run 52b (Researcher scheduled daily; NBA PORT OF Z51: HR MAIN LINE OFF PINNACLE'S MAIN LINE, priority 2)
Registered before any test: z51na/z51nb in HYPOTHESES.md (Run 52b). Code research/code/run52/nba_z51.py. Stored data only (53 nights), no key. Forward from 2026-12-20 (none yet).
- z51na HR line below Pinnacle's, bet over at HR (4 markets): n1460 770-690 -116.44u ROI -8.0% [90% CI -11.3,-4.3] CLV_pin -9.6%.
- z51nb HR line above Pinnacle's, bet under at HR: n809 442-367 -27.55u ROI -3.4% [-8.2,+1.5] CLV_pin -5.8%.
**Verdict: FAILED. Off-line HR numbers are priced to compensate; the over side loses significantly. No Lab card. READY FOR SHARP: no.**
Auto-scorer latest entry AH5 (2026-12-20, large solo moves): forward n193 -2.8%, CLV_pin -3.3%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) re-run nba_z51.py as nights accrue; (2) SHR1 scorer (Engineer) still pending.

## 2026-12-16, Run 51b (Researcher scheduled daily; NBA PORT OF Z50: HR AS BEST/WORST PRICE IN THE MARKET, priority 2)

## 2026-12-20, AH5 (auto; Large solo (4+ pt solo Pinnacle move))
Filter: MOVES where move >= 4 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 48 nights): n 241 graded 238 130-108 +2.02u ROI +0.8% CLV_pin -3.1% (n 198)
Discovery FAIR (ev_pin>=0): n 50 graded 49 25-24 -2.62u ROI -5.3% CLV_pin -0.4% (n 43)
Forward (>=2026-11-10, 35 nights): n 196 graded 193 102-91 -5.33u ROI -2.8% CLV_pin -3.3% (n 167)
Forward FAIR: n 38 graded 37 16-21 -7.63u ROI -20.6% CLV_pin -0.3% (n 33)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR


## 2026-12-19, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 21 nights): n 148 graded 148 80-68 -0.19u ROI -0.1% CLV_pin -3.3% (n 81)
Discovery FAIR (ev_pin>=0): n 16 graded 16 11-5 +4.80u ROI +30.0% CLV_pin -0.2% (n 12)
Forward (>=2026-11-10, 8 nights): n 60 graded 60 28-32 -8.75u ROI -14.6% CLV_pin -3.5% (n 28)
Forward FAIR: n 3 graded 3 1-2 -1.23u ROI -41.0% CLV_pin -1.1% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-12-18, AH2 (auto; Late + large (last 90 min, move 3+ pts))
Filter: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 172 graded 172 93-79 -0.47u ROI -0.3% CLV_pin -3.5% (n 108)
Discovery FAIR (ev_pin>=0): n 28 graded 28 16-12 +2.61u ROI +9.3% CLV_pin -0.3% (n 18)
Forward (>=2026-11-10, 7 nights): n 60 graded 60 27-33 -10.88u ROI -18.1% CLV_pin -3.2% (n 37)
Forward FAIR: n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin -0.5% (n 5)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-12-17, AH1 (auto; Large unders (4+ pt move, under side))
Filter: MOVES where Pinnacle move >= 4 pts AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 49 nights): n 525 graded 511 273-238 -13.58u ROI -2.7% CLV_pin -2.7% (n 458)
Discovery FAIR (ev_pin>=0): n 96 graded 93 47-46 -5.28u ROI -5.7% CLV_pin +0.1% (n 83)
Forward (>=2026-11-10, 35 nights): n 391 graded 381 205-176 -8.48u ROI -2.2% CLV_pin -2.6% (n 340)
Forward FAIR: n 71 graded 68 32-36 -8.46u ROI -12.4% CLV_pin +0.0% (n 62)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered before any test: z50na/z50nb in HYPOTHESES.md (Run 51b). Code research/code/run51/nba_z50.py, output nba_z50_results.txt. Stored data only (49 nights), no key. Forward from 2026-12-16 (none yet).
- z50na HR strictly best price, bet that side (4 markets, >= 4 other books): n630 329-301 +20.41u ROI +3.2% [90% CI -3.6,+9.7] CLV_pin -3.0%.
- z50nb HR strictly worst, bet the opposite side: n1035 526-509 -17.49u ROI -1.7% [-6.7,+3.4] CLV_pin -3.7%.
**Verdict: FAILED. CIs span zero and CLV is clearly negative in both: the positive z50na ROI is not backed by the closing market. No Lab card. READY FOR SHARP: no.**
Auto-scorer latest entry AH15 (2026-12-16, late FAIR moves): forward n6 1-5, far below bar. Nothing READY FOR SHARP on NBA.
Next: (1) re-run nba_z50.py as nights accrue; (2) SHR1 scorer (Engineer) still pending.

## 2026-12-15, Run 50b (Researcher scheduled daily; NBA PORT OF Z49: GAP SIZE + HR-VS-PINNACLE HOLD, priority 2)

## 2026-12-16, AH15 (auto; Late + FAIR (last 90 min, ev_pin >= 0))
Filter: MOVES where window is last 90 min AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 13 nights): n 28 graded 28 16-12 +2.61u ROI +9.3% CLV_pin -0.3% (n 18)
Discovery FAIR (ev_pin>=0): n 28 graded 28 16-12 +2.61u ROI +9.3% CLV_pin -0.3% (n 18)
Forward (>=2026-11-10, 4 nights): n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin -0.5% (n 5)
Forward FAIR: n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin -0.5% (n 5)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: z49na/z49nb in HYPOTHESES.md (Run 50b). Code research/code/run50/nba_z49.py, output nba_z49_results.txt. Stored data only (48 nights), no key. Forward from 2026-12-15 (none yet).
- Baseline gap (EV >= +2% vs Pinnacle, 4 markets): n63 35-28 +7.30u ROI +11.6% [90% CI -7.5,+30.5] CLV_pin -0.8%.
- z49na gap EV >= +5%: n10 7-3 +45.0% [-1.1,+94.1] CLV -0.6%. Too thin.
- z49nb HR hold <= Pinnacle: n56 31-25 +12.0% [-8.4,+33.0] CLV -0.5%; wider: n7 (too thin).
**Verdict: FAILED / underpowered (n < 60 for the new cells, CIs span zero, CLV negative). Watch the baseline gap: positive ROI but CLV < 0. No Lab card. READY FOR SHARP: no.**
Auto-scorer latest entry AH14 (2026-12-15, small FAIR moves): forward n22 -24.8%, below bar. Nothing READY FOR SHARP on NBA.
Next: (1) re-run nba_z49.py as nights accrue; (2) SHR1 scorer (Engineer) still pending.

## 2026-12-14, Run 49b (Researcher scheduled daily; NBA PORT OF Z48: HARD ROCK'S OWN HOLD AS A FILTER, priority 2)

## 2026-12-15, AH14 (auto; Small FAIR moves (2-3 pt, ev_pin >= 0))
Filter: MOVES where move 2-3 pts AND ev_pin >= 0 (the small-move FAIR question). MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 17 nights): n 27 graded 27 11-16 -5.03u ROI -18.6% CLV_pin -0.2% (n 24)
Discovery FAIR (ev_pin>=0): n 27 graded 27 11-16 -5.03u ROI -18.6% CLV_pin -0.2% (n 24)
Forward (>=2026-11-10, 12 nights): n 22 graded 22 8-14 -5.45u ROI -24.8% CLV_pin -0.6% (n 19)
Forward FAIR: n 22 graded 22 8-14 -5.45u ROI -24.8% CLV_pin -0.6% (n 19)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: z48na/z48nb in HYPOTHESES.md (Run 49b). Code research/code/run49/nba_z48.py, output nba_z48_results.txt. Stored data only (47 nights), no key. Forward from 2026-12-14 (none yet).
- z48na Pinnacle gap (EV >= +2%) split at median HR hold (6.8%): LOW n45 23-22 +2.04u ROI +4.5% [90% CI -19.6,+30.2] CLV_pin -0.5%; HIGH n17 11-6 +4.06u ROI +23.9% [-11.7,+58.2] CLV_pin -1.7%.
- z48nb all HR main-line sides in the bottom third of HR hold: over n5577 -6.3% [-8.3,-4.3] CLV -6.1%; under n5537 -5.9% [-7.9,-4.0] CLV -5.2%.
**Verdict: FAILED. Tight HR hold does not make sides profitable (both sides lose ~6%, CLV -5 to -6%); the gap split is too thin (n45/n17) and both CIs span zero. No candidate. READY FOR SHARP: no. No Lab card.**
Auto-scorer latest entry AH13 (2026-12-14, stale-HR unders): forward n237 graded 131-106 +3.6% ROI but CLV_pin -2.9%: CLV fails the bar, status CANDIDATE only on the auto-scorer's loose label; CI not reported. Not READY FOR SHARP (CLV < 0).
Next: (1) AH13 positive ROI with negative CLV is worth a Sharp-side look at the CI, re-check as nights accrue; (2) SHR1 scorer (Engineer) still pending.

## 2026-12-13, Run 48b (Researcher scheduled daily; NBA MARKET x SIDE PRICING CELLS + POOLED PINNACLE GAP BY SIDE, priority 2)

## 2026-12-14, AH13 (auto; Stale HR + unders)
Filter: MOVES where HR price unchanged AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 44 nights): n 306 graded 300 169-131 +15.85u ROI +5.3% CLV_pin -2.9% (n 265)
Discovery FAIR (ev_pin>=0): n 46 graded 46 21-25 -6.12u ROI -13.3% CLV_pin +0.2% (n 39)
Forward (>=2026-11-10, 31 nights): n 241 graded 237 131-106 +8.50u ROI +3.6% CLV_pin -2.9% (n 214)
Forward FAIR: n 35 graded 35 13-22 -9.49u ROI -27.1% CLV_pin +0.4% (n 31)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: CANDIDATE

Registered before any test: Z47na/Z47nb in HYPOTHESES.md (Run 48b). Code research/code/run48/nba_z47.py, output nba_z47_results.txt. Stored data only (44+ nights), no key. Forward from 2026-12-13 (none yet).
- Z47na, every HR main-line side by market (n ~3.3k-4.3k per cell): ROI over / under: points -10.6% / -2.3% [-4.3,-0.3]; rebounds -8.1% / -4.7%; assists -6.8% / -6.1%; threes -7.1% / -4.5%. All 8 cells lose; CLV_pin -5% to -7% in every cell.
- Z47nb Pinnacle gap (EV >= +2%), 4 markets pooled: over n15 7-8 -7.8% [-49.3,+33.2]; under n47 27-20 +7.27u +15.5% CI90 [-7.4,+38.3], CLV_pin -0.5%.
**Verdict: FAILED. No raw market x side bucket beats the hold (points under is the least bad at -2.3%); pooled gap under is positive but n47 with CI spanning zero, below the n >= 60 discovery bar. No candidate. READY FOR SHARP: no. No Lab card.**
Auto-scorer latest entry AH12 (2026-12-13, solo large 3+ pt moves): forward n319 -4.3% ROI, CLV -3.5%: BELOW BAR. Nothing READY FOR SHARP.
Next: (1) Z47nb under is a watch lead, re-run as nights accrue (needs n >= 60 with CI lo > 0); (2) SHR1 scorer (Engineer) still pending.

## 2026-12-11, Run 47 (Researcher scheduled daily; NBA PORT OF Z46: TEAM-CLUSTERED PINNACLE GAP + PLAYER GAP PERSISTENCE, priority 2)

## 2026-12-13, AH12 (auto; Solo large (3+ pt, solo Pinnacle))
Filter: MOVES where move >= 3 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 44 nights): n 435 graded 429 227-202 -5.28u ROI -1.2% CLV_pin -3.4% (n 366)
Discovery FAIR (ev_pin>=0): n 68 graded 66 37-29 +5.58u ROI +8.5% CLV_pin -0.4% (n 57)
Forward (>=2026-11-10, 31 nights): n 325 graded 319 164-155 -13.86u ROI -4.3% CLV_pin -3.5% (n 280)
Forward FAIR: n 45 graded 43 21-22 -3.56u ROI -8.3% CLV_pin -0.0% (n 38)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR


## 2026-12-12, AH11 (auto; Morning overs vs unders)
Filter: MOVES in 11AM->90 window, split by side. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 19 nights): n 729 graded 716 370-346 -34.10u ROI -4.8% CLV_pin -4.6% (n 707)
Discovery FAIR (ev_pin>=0): n 38 graded 38 25-13 +11.00u ROI +28.9% CLV_pin -0.3% (n 37)
Forward (>=2026-11-10, 8 nights): n 277 graded 272 137-135 -20.49u ROI -7.5% CLV_pin -4.9% (n 265)
Forward FAIR: n 7 graded 7 4-3 +0.16u ROI +2.3% CLV_pin -1.2% (n 6)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered before any test: Z46na/Z46nb in HYPOTHESES.md (Run 46b). Code research/code/run46/nba_z46.py, output nba_z46_results.txt. Stored data only (44 nights), no key. Forward from 2026-12-11 (none yet).
- Baseline (rebounds + threes, Pinnacle EV >= +2% at C): n 31 graded, 15-16, +0.35u, ROI +1.1% [-28.4, +29.0], CLV_pin -1.4%.
- Z46na >= 3 same-game same-side gaps: n 6 (4-2). Z46nb persistence: n 1. UNTESTABLE: the NBA Pinnacle gap population is only ~31 bets in 44 nights, too thin to split.
**Verdict: UNTESTABLE (sample). No candidate. READY FOR SHARP: no. No Lab card.**
Z45 forward (nba_z45.py re-run): see nba_z45_results.txt; forward nights still too few to read. Auto-scorer's latest entry AH10 (2026-12-11): large-move unders 3-4 vs 4+ pts, forward n 505 graded ROI -4.5%, CLV -3.0%: BELOW BAR. Nothing READY FOR SHARP.
Next: (1) NBA Pinnacle-gap ideas cannot reach n by splitting; only pooled tests are worth running; (2) SHR1 scorer (Engineer) still pending.

## 2026-12-10, Run 46 (Researcher; SHR1 registration, NBA, paper Lab test)

## 2026-12-11, AH10 (auto; Large move unders by size band (3-4 vs 4+))
Filter: MOVES: unders, split 3-4 pts vs 4+ pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 43 nights): n 748 graded 728 382-346 -27.57u ROI -3.8% CLV_pin -3.1% (n 665)
Discovery FAIR (ev_pin>=0): n 107 graded 104 55-49 +0.44u ROI +0.4% CLV_pin +0.1% (n 92)
Forward (>=2026-11-10, 29 nights): n 521 graded 505 264-241 -22.48u ROI -4.5% CLV_pin -3.0% (n 463)
Forward FAIR: n 71 graded 68 32-36 -7.89u ROI -11.6% CLV_pin +0.2% (n 63)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Matt approved (Yes look at it): a forward test of the backtest lead. Registered before any 2026-12-11 odds. Full rule, pass bar and kill bar: HYPOTHESES.md (Run 46).
- Lead (backtest, not forward): assists OVER, season hit rate over the same line >= 55%, 10+ prior games, picked from about 100 cells. Full 2026-27 season history (corrected 2026-12-11, see below): 590 graded, 342-248, 58.0% vs 56.2% BE, +2.7% ROI, z 0.72. Capped (-200 or better): 586 graded, 339-247, +2.6%. Streak sub-cut (5/5 + 8/10): 33 graded, 22-11.
- Forward: first slate 2026-12-11. Gating track = capped. Companion = all prices. Sub-cut = streak. Forward n 0.
- Status: ACTIVE. Not a live pick. READY FOR SHARP: no. No Discord, page-pick or Record effect.
- Correction 2026-12-11 (before any forward bet was graded): the first numbers (513 bets, +5.3% ROI; streak 23-8) used the state box only and missed the 43 seed games of 2026-10-20..10-25. Prior-game history is now the full season (seed + state, deduped by game, as the other Lab tracks). Rule text and the 2026-12-11 start unchanged; the lead is weaker than first reported. Grading is from the same merged box.
- Blocked on an Engineer change: the scorer (research/lab_shr.json) does not exist yet, so the Lab card will show no numbers until it ships.

## 2026-12-10, Run 45 (Researcher scheduled daily; RAW PAYOUT VS PINNACLE + C-READ TIME SPLIT, NBA, priorities 2-3)
Registered before any test: Z45na/nb/nc in HYPOTHESES.md (Run 45). Code research/code/run45/nba_z45.py, output nba_z45_results.txt. Stored data only (43 nights), no key. Forward from 2026-12-10 (none yet).
- Z45na early C read (<19:00 ET), Pinnacle EV >= +2%: n 31, 20-11, +10.12u, ROI +32.6% [+9.8, +60.8], CLV_pin -1.6%, placebo p .68. Too small (n < 150), CLV negative.
- Z45nb late: n 28, 12-16, -5.07u, ROI -18.1% [-47.2, +11.4], CLV +0.1%.
- Z45nc HR raw payout beats Pinnacle by >= 0.15: n 113, 65-48, +24.51u, ROI +21.7% [+5.7, +38.0], CLV_pin -0.9% (n 107), placebo p .89 (random sets of same size match it often).
**Verdict: NOT A CANDIDATE. Z45nc is the only positive but is below the n >= 150 discovery bar, CLV is negative and the placebo does not separate it; Z45na is a 31-bet split of a small base. Keep both on forward watch (scripts re-run nightly by hand); no Lab card. READY FOR SHARP: no.**
Auto-scorer (latest entry AH9, 2026-12-10): 2-4 books following, forward n 492 graded ROI -10.1%, CLV -3.8%: BELOW BAR. Nothing READY FOR SHARP.
Next: (1) re-run nba_z45.py once forward nights accrue; Z45nc needs n >= 150 AND CLV > 0 before a Lab card.

## 2026-12-08, Run 44 (Researcher scheduled daily; PINNACLE HOLD LEVEL AS CONFIDENCE FILTER, NBA, priority 2)

## 2026-12-10, AH9 (auto; 2-4 books following (consensus middle band))
Filter: MOVES where 2-4 other books moved >= 1 pt the same way. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 41 nights): n 723 graded 704 364-340 -25.97u ROI -3.7% CLV_pin -3.9% (n 609)
Discovery FAIR (ev_pin>=0): n 74 graded 71 36-35 +0.01u ROI +0.0% CLV_pin -0.5% (n 60)
Forward (>=2026-11-10, 28 nights): n 507 graded 492 238-254 -49.71u ROI -10.1% CLV_pin -3.8% (n 427)
Forward FAIR: n 54 graded 51 22-29 -9.05u ROI -17.7% CLV_pin -0.5% (n 44)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR


## 2026-12-09, AH8 (auto; Unders in last 90 min)
Filter: MOVES where side = under AND window in last 90 min. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 130 graded 130 82-48 +18.59u ROI +14.3% CLV_pin -3.0% (n 89)
Discovery FAIR (ev_pin>=0): n 23 graded 23 12-11 -0.52u ROI -2.3% CLV_pin -0.3% (n 15)
Forward (>=2026-11-10, 7 nights): n 50 graded 50 29-21 +1.94u ROI +3.9% CLV_pin -3.0% (n 35)
Forward FAIR: n 5 graded 5 1-4 -3.23u ROI -64.6% CLV_pin -0.7% (n 4)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: Z44na/Z44nb in HYPOTHESES.md (Run 44). Code research/code/run44/nba_z44.py, output nba_z44_results.txt. Stored data only (42 nights), no key. Discovery through 2026-12-07; forward from 2026-12-08 (none yet). Port of the NHL variant, counted as one variant.
- Population: HR rebounds+threes main line, EV >= +2% vs Pinnacle fair at C: n 58 graded, 31-27, +4.05u, ROI +7.0% [-12.5, +26.9], CLV_pin -0.9%.
- Z44na LOW hold: n 29, 14-15, -1.58u, ROI -5.4%, CLV_pin -1.6%. Z44nb HIGH hold: n 29, 17-12, +5.63u, ROI +19.4% [-7.3, +47.6], CLV_pin -0.1%.
**Verdict: FAILED / too thin. Samples tiny (29 each), CIs span zero, CLV negative in both buckets, and the high-hold bucket is the opposite of the hypothesis. No candidate. READY FOR SHARP: no. No Lab card.**
Forward tests: auto-scorer latest entries (AH6 2026-12-07, AH7 2026-12-08): forward n 50 / 35, ROI +1.9% / -23.0%, CLV_pin -3.5% / none; AH5 n115 ROI -1.4% CLV -3.5%. None near the bar (n >= 150, CLV > 0). Nothing READY FOR SHARP.
Next: (1) hold-level closed for NBA; (2) the Pinnacle-move filters keep showing negative CLV_pin, so no lag to exploit.

## 2026-12-06, Run 43 (Researcher scheduled daily; PINNACLE CHALK/DOG CALIBRATION AT HARD ROCK, NBA, priority 2)

## 2026-12-08, AH7 (auto; 45->20 window only)
Filter: MOVES in the 45->20 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 18 nights): n 90 graded 90 49-41 +0.34u ROI +0.4% CLV_pin - (n 0)
Discovery FAIR (ev_pin>=0): n 10 graded 10 7-3 +3.47u ROI +34.7% CLV_pin - (n 0)
Forward (>=2026-11-10, 7 nights): n 35 graded 35 15-20 -8.05u ROI -23.0% CLV_pin - (n 0)
Forward FAIR: n 1 graded 1 0-1 -1.00u ROI -100.0% CLV_pin - (n 0)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-12-07, AH6 (auto; 90->45 window only)
Filter: MOVES in the 90->45 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 18 nights): n 157 graded 157 89-68 +5.61u ROI +3.6% CLV_pin -3.9% (n 155)
Discovery FAIR (ev_pin>=0): n 18 graded 18 9-9 -0.86u ROI -4.8% CLV_pin -0.3% (n 18)
Forward (>=2026-11-10, 6 nights): n 50 graded 50 28-22 +0.97u ROI +1.9% CLV_pin -3.5% (n 49)
Forward FAIR: n 5 graded 5 1-4 -3.23u ROI -64.6% CLV_pin -0.5% (n 5)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: Z43na/Z43nb in HYPOTHESES.md (Run 43). Code research/code/run43/nba_z43.py, output nba_z43_results.txt. Stored data only (40 nights Oct 25 - Dec 5), no key. Discovery = all stored nights; forward from 2026-12-06 (none yet).
- Baseline (every HR main-line side at C, Pinnacle two-sided): n 14160 graded, ROI -6.2% [-6.4, -6.0], CLV_pin -6.2%. Overs -9.0%, unders -3.4%.
- Z43na CHALK (Pinnacle fair >= 0.58): n 736 graded, 446-290, -26.91u, ROI -3.7% [-7.9, +0.6], CLV_pin -4.8%. Over -6.1% (n 228), under -2.6% (n 508).
- Z43nb DOG (<= 0.42): n 796 graded, 316-480, -57.40u, ROI -7.2% [-13.5, -0.7], CLV_pin -7.1%. Over -8.9%, under -3.3%.
**Verdict: FAILED. Same shape as NHL: chalk loses less than dogs, neither beats the hold; CLV negative. No candidate. READY FOR SHARP: no. No Lab card.**
Forward tests: the nightly auto-scorer's latest entry (AH5, 2026-12-06, large solo Pinnacle move) shows forward n 115 graded, 62-53, -1.56u, ROI -1.4%, CLV_pin -3.5%: not near the bar (n >= 150, ROI > 0, CLV > 0). AH2/AH3/AH4 forwards are negative (-18%, -12%, -23%). Nothing READY FOR SHARP.
Next: (1) NBA price-level and game-level families closed; (2) the market-move filters in the AH series keep showing negative CLV_pin against Pinnacle, so Hard Rock is not lagging in a way that pays after the hold.

## 2026-12-02, Run 42 (Researcher scheduled daily; GAME-LEVEL HR SHADE + GAME-WIDE PINNACLE MOVE LAGGARDS, NBA, priorities 1-2)

## 2026-12-06, AH5 (auto; Large solo (4+ pt solo Pinnacle move))
Filter: MOVES where move >= 4 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 36 nights): n 162 graded 160 90-70 +5.79u ROI +3.6% CLV_pin -3.2% (n 130)
Discovery FAIR (ev_pin>=0): n 39 graded 38 21-17 +0.85u ROI +2.2% CLV_pin -0.3% (n 34)
Forward (>=2026-11-10, 23 nights): n 117 graded 115 62-53 -1.56u ROI -1.4% CLV_pin -3.5% (n 99)
Forward FAIR: n 27 graded 26 12-14 -4.16u ROI -16.0% CLV_pin -0.1% (n 24)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-12-05, AH4 (auto; Stale HR + FAIR (HR stale, EV >= 0))
Filter: MOVES where HR price unchanged (stale) AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 24 nights): n 54 graded 53 26-27 -2.56u ROI -4.8% CLV_pin -0.3% (n 45)
Discovery FAIR (ev_pin>=0): n 54 graded 53 26-27 -2.56u ROI -4.8% CLV_pin -0.3% (n 45)
Forward (>=2026-11-10, 15 nights): n 39 graded 38 15-23 -8.59u ROI -22.6% CLV_pin -0.1% (n 33)
Forward FAIR: n 39 graded 38 15-23 -8.59u ROI -22.6% CLV_pin -0.1% (n 33)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-12-04, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 140 graded 140 77-63 +2.24u ROI +1.6% CLV_pin -3.3% (n 77)
Discovery FAIR (ev_pin>=0): n 16 graded 16 11-5 +4.80u ROI +30.0% CLV_pin -0.2% (n 12)
Forward (>=2026-11-10, 7 nights): n 52 graded 52 25-27 -6.32u ROI -12.2% CLV_pin -3.7% (n 24)
Forward FAIR: n 3 graded 3 1-2 -1.23u ROI -41.0% CLV_pin -1.1% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-12-03, AH2 (auto; Late + large (last 90 min, move 3+ pts))
Filter: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 172 graded 172 93-79 -0.47u ROI -0.3% CLV_pin -3.5% (n 108)
Discovery FAIR (ev_pin>=0): n 28 graded 28 16-12 +2.61u ROI +9.3% CLV_pin -0.3% (n 18)
Forward (>=2026-11-10, 7 nights): n 60 graded 60 27-33 -10.88u ROI -18.1% CLV_pin -3.2% (n 37)
Forward FAIR: n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin -0.5% (n 5)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: Z42na/Z42nb in HYPOTHESES.md (Run 42). Code research/code/run42/nba_z42.py, output nba_z42_results.txt. Stored data only (36 nights Oct 25 - Dec 1), no key. Discovery = all stored nights; forward from 2026-12-02 (none yet).
- Baseline (every HR main-line under at C, >= 3 other books): n 11960 graded, ROI -4.3% [-5.9, -2.8], CLV_pin -5.5%.
- Z42na SHADE-FOLLOW: n 0. Across 1,059 game-markets (>= 5 players) the mean HR-minus-consensus no-vig gap ranges -0.5 to +1.3 pts (sd 0.3 pt); the registered 2-pt trigger never fires. UNTESTABLE as registered. Reading: Hard Rock has no game-wide shading vs the consensus in NBA; its gaps are player-level noise. The trigger was not loosened after seeing this.
- Z42nb LAGGARD-FOLLOW (Pinnacle game-wide move >= 1.5 pts, bet the players Pinnacle and HR have not yet moved, same direction): n 159 graded, 80-79, -11.24u, ROI -7.1% [90% CI -19.3, +5.7], CLV_pin -6.1%, placebo 0.94. Mirror: n 159, 79-80, -7.39u, ROI -4.6% [-18.5, +8.9], CLV_pin -6.2%. Market cells (n 26-53) all CI spans zero or negative; rebounds +14.6% follow / assists +21.6% mirror are post hoc noise.
**Verdict: FAILED / untestable. Laggards do not catch up (CLV_pin negative, both sides at the hold). No candidate. READY FOR SHARP: no. No Lab card.**
Forward: auto-scorer's latest entry (AH1, 2026-12-02, Large unders): fwd n 259 graded, ROI -11.6%, CLV_pin -2.7%, BELOW BAR. Nothing clears.
Next: (1) NBA stored-data move/gap ideas on A/C reads are essentially exhausted; (2) new markets (blocks, steals, combos) or more reads per game day need a CEO proposal (credits are Matt's call).

## 2026-12-01, Run 41 (Researcher scheduled daily, second run today; BOOK COVERAGE: BOOKS PULL A PLAYER'S PROP, NBA, priorities 1-2)

## 2026-12-02, AH1 (auto; Large unders (4+ pt move, under side))
Filter: MOVES where Pinnacle move >= 4 pts AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 35 nights): n 400 graded 389 195-194 -35.16u ROI -9.0% CLV_pin -2.9% (n 350)
Discovery FAIR (ev_pin>=0): n 78 graded 75 36-39 -8.12u ROI -10.8% CLV_pin +0.1% (n 67)
Forward (>=2026-11-10, 21 nights): n 266 graded 259 127-132 -30.07u ROI -11.6% CLV_pin -2.7% (n 232)
Forward FAIR: n 53 graded 50 21-29 -11.29u ROI -22.6% CLV_pin -0.1% (n 46)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered before any test: Y41n-a/b/c in HYPOTHESES.md (Run 41). New signal family: a book's decision to stop listing a player (coverage), not a price. Code research/code/run41/nba_y41.py, output nba_y41_results.txt. Stored data only (36 nights Oct 25 - Dec 1), no key. Discovery = nights through 2026-11-30; forward from 2026-12-02 (none yet).
- Baseline (every HR main-line under at C): n 11954 graded, ROI -4.1% [-5.7, -2.6], CLV_pin -5.5%.
- Y41n-a DROP-UNDER (>= 2 other books list the player at A, drop him by C, still list others): n 169 graded, 86-83, -8.20u, ROI -4.9% [90% CI -21.3, +10.2], CLV_pin -6.0% (n 63), placebo 0.83. No better than baseline. Points +15.9% (n 45, post hoc, CI spans zero); others negative.
- Y41n-b DROP-OVER (mirror): n 169, 82-87, -15.51u, ROI -9.2% [-23.6, +6.7], CLV_pin -6.0%.
- Y41n-c THIN-UNDER (<= 1 other book at C, game median >= 3): n 13, 4-9. Untestable (NBA coverage is almost always full).
**Verdict: FAILED. Books pulling a player is not a usable signal at HR's price; both sides lose, CLV negative. No candidate. READY FOR SHARP: no. No Lab card.**
Forward: auto-scorer's latest entry (AH15, 2026-12-01) fwd n 6, -70.5%: far below n 150. Nothing clears.
Next: (1) coverage family closed for NBA; (2) stored-data market ideas remain thin; more reads or new markets (blocks, steals, combos) need a CEO proposal (credits are Matt's call).

## 2026-12-01, Run 40 (Researcher daily; EXCHANGE-LED MOVE, NBA PORT, priorities 1-2)
Registered before any test: X40n-a/X40n-b in HYPOTHESES.md (Run 40). Code research/code/run40/nba_x40.py, output nba_x40_results.txt. Stored data only (35 nights Oct 25 - Nov 30), no key. Discovery = all stored nights; forward from 2026-12-01 (none yet). Trigger: novig/prophetx no-vig moved >= 2 pts A->C, HR moved < 0.5 pt; bet at HR's C price, -200..+200, first per player/market/night.
- X40n-a FOLLOW: n 537 graded, 274-263, -14.91u, ROI -2.8% [90% CI -9.9, +4.4], CLV_pin -5.3% (n 300). Over -9.3%, under +1.7% (post hoc). By market: assists +8.0% (n 135), rebounds +7.8% (n 136), points -14.6% (n 139), threes -12.6% (n 127); every cell CI spans zero or is negative.
- X40n-b FADE: n 532 graded, 254-278, -58.16u, ROI -10.9% [-17.6, -3.7], CLV_pin -7.0% (n 299).
**Verdict: FAILED. Follow is flat and CLV is negative (HR's price is worse than the later Pinnacle fair), fade loses outright. The market splits are noise. No candidate. READY FOR SHARP: no. No Lab card.**
Forward: auto-scorer's latest entry (AH15, 2026-12-01) fwd n 6, -70.5%: far below n 150.
Next: (1) NBA stored-data ideas on moves are exhausted for A/C reads; (2) only a proposal for more reads per game day (credits are Matt's call) can grow the sample.

## 2026-11-30, Run 38 (Researcher scheduled daily; B-READ PERSISTENCE OF THE CONSENSUS GAP, price timing + book comparison, priorities 2-3)

## 2026-12-01, AH15 (auto; Late + FAIR (last 90 min, ev_pin >= 0))
Filter: MOVES where window is last 90 min AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 13 nights): n 28 graded 28 16-12 +2.61u ROI +9.3% CLV_pin -0.3% (n 18)
Discovery FAIR (ev_pin>=0): n 28 graded 28 16-12 +2.61u ROI +9.3% CLV_pin -0.3% (n 18)
Forward (>=2026-11-10, 4 nights): n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin -0.5% (n 5)
Forward FAIR: n 6 graded 6 1-5 -4.23u ROI -70.5% CLV_pin -0.5% (n 5)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: N38 in HYPOTHESES.md (Run 38). Honest label: read-B version of E35n (read A, closed as lead only), so one variant, not a new market. Code research/code/run38/n38.py, output n38_results.txt. Stored data only (34 nights Oct 25 - Nov 29), no key. Discovery = all stored nights; forward from 2026-11-30 (none yet).
- N38 bet at the B price (points, rebounds, assists, threes; EV >= +2% vs median of >= 3 other books, -200..+200; first per player per market per night): only 28 graded sides in total. Too few to read.
- N38a PERSIST (still EV >= 0 vs consensus at C): n 14, 6-8, -1.41u, ROI -10.1% [90% CI -54.8, +38.6], placebo 0.65.
- N38b FLIP (EV < 0 at C): n 14, 6-8, -0.91u, ROI -6.5% [90% CI -53.2, +42.4], placebo 0.75.
- Per-market cells (rebounds 3-0, assists 2-6, threes 1-2) are n 3 to 8: noise, no read.
- CLV: close_pin exists on only 3 of 28 sides (needs a later read); not measurable. The persist split uses the C read, so no CLV can be read off it either way.
**Verdict: untestable at this volume. The B-read gap is too rare on NBA (about 0.8 signals per night) to separate persist from flip. No candidate. READY FOR SHARP: no. No Lab card.**
Forward: nothing new to score here; auto-scorer latest entry (AH14, 2026-11-30) fwd n 12, +20.4%, CLV_pin -1.0%: far below n 150.
Next: (1) NBA is out of stored-data edges at this volume: every book-gap rule (A, B, C reads, consensus or Pinnacle judge) now has n under 30 per split; (2) proposal for the CEO only if Matt wants more reads per game day (credits are his call), since stored data cannot grow the sample; (3) no further NBA variants on these reads.

## 2026-11-30, Run 39 (Researcher daily; EXCHANGES AS THE FAIR, NBA port of NHL LL5, priority 2)
Registered before any test: X36a/X36b/X36c in HYPOTHESES.md (Run 39; code folder run36). Code research/code/run36/nba_x36.py, output nba_x36_results.txt. Stored data only (34 odds nights Oct 25 - Nov 29; no 11-30 odds file stored at this run), no key. Discovery = all stored nights through 2026-11-29; forward from 2026-11-30 (none yet). Reference fair = mean of novig and prophetx no-vig (hold 0-15%); bet the HR side with EV >= +2%, -200..+200, first per player/market/night.
- X36a read B, bet at B price: n 246 (242 graded), 123-119, +15.87u, ROI +6.6% [90% CI -4.7, +17.9], CLV_pin -3.4% (n 42), placebo 0.96. Under 113-115 +4.0% (n 232); over 10-4 +48.2% (n 14).
- X36b read C, bet at C price (rows with no qualifying B read): n 132 (131 graded), 68-63, +12.16u, ROI +9.3% [-6.2, +25.2], CLV_pin -1.7% (n 30), placebo 0.94. Under +9.8% (n 124).
- X36c (same as X36a with a Pinnacle agreement filter): n 8 at B and n 8 at C. Untestable.
Reading: ROI is positive on both reads, but the CI spans zero, CLV is negative on both reads (the wrong sign for a real exchange edge), the sample with CLV is small (42 and 30), and it is again mostly unders. Discovery only, no forward rows yet.
**Verdict: no candidate. READY FOR SHARP: no. No Lab card; the rule does not clear the CLV part of the bar.**
Forward: auto-scorer's latest entry (AH14 fwd +20.4% n12, CLV_pin -1.0%) is far below the bar; nothing clears.
Next: (1) X36a/X36b forward from 2026-11-30 needs an Engineer scorer (read B and C, exchange fair) if the CEO wants it; (2) CLV is the number to watch: if the forward CLV turns positive with n above 100, the rule is worth a second look.

## 2026-11-28, Run 37 (Researcher daily; CROSS-MARKET: HR POINTS MOVE, SAME PLAYER'S ASSISTS STALE, NBA)
Registered X37n-a/b in HYPOTHESES.md (Run 37) before any test. Not a re-run of H34, H33a/H36, N31/N32 or R30a. Code research/code/run37/nba_x37.py (output nba_x37_results.txt). Stored data only (odds reads A and C, box scores for grading).
Numbering note: another run also wrote a "Run 36" today (H36n); this one is Run 37 to keep ids unique.
Discovery = all 34 stored nights (2026-10-25..2026-11-29), since the rule was registered after these nights were already on disk. Rows dated 2026-11-28 or later are shown descriptively and are NOT counted as forward.
- X37n-a FOLLOW (HR points moved >= 2 pts A->C, bet the same-player assists side in that direction, HR assists unchanged): n 65 graded, 34-31, +0.51u, ROI +0.8% [90% CI -17.7, +19.4], CLV_pin -5.1% (n 64), placebo share 0.82. Over n 27 -0.70u, under n 38 +1.20u.
- X37n-b FADE (opposite side, same rows): n 65 graded, 31-34, -8.17u, ROI -12.6% [-30.5, +5.6], CLV_pin -6.6% (n 64), placebo 0.83. Over n 38 -5.45u, under n 27 -2.72u.
- Post-registration rows (2026-11-28+): 4 graded, follow 3-1 +1.03u; too few to read.
**Verdict: nothing. No cross-market lag: the assists price does not follow the points move, and the follow side is flat with CLV negative (HR's price is worse than the later consensus). No candidate for the Sharp; no Lab card.**
READY FOR SHARP: no (no forward test passed the bar; auto-scorer forward entries below are all under n 150).
Next: (1) no further cross-market work on assists until a larger sample exists (stored data gives about 0.7 graded per night); (2) keep the auto-scorer running; its latest AH13 forward entry (2026-11-29) is n 145, ROI +1.2%, CLV_pin -3.2%, below the bar.

## 2026-11-30, Run 37b (Researcher scheduled daily; EARLY X READS, price timing priority 3)
Registered before any test: N37a/N37b/N37d in HYPOTHESES.md (Run 37). Code research/code/run37/n37.py, output n37_results.txt. Stored data only (34 nights; X reads exist only on 11-14 nights, Nov 12 - Nov 28), no key. Forward from 2026-11-30 (none yet).
- N37a (earliest of X360/X240/X180, HR EV >= +2% vs median of >= 3 others, -200..+200): n 2, 0-2. N37b same rows at C: n 1, 0-1. UNTESTABLE: the rule almost never fires, as with P34n and E35n.
- N37d descriptive (not a test), mean HR no-vig over minus others' median by read: A +0.22 pt, X360 +0.26, X240 +0.30, X180 +0.32, X135 +0.35, B +0.38, C +0.39, D +0.40, X75 +0.41, X30 +0.41, X60 +0.42 (n 2.8k-11k per read). HR sits slightly closer to the consensus earlier in the day, but the whole spread is 0.2 pt, far below the hold. Nothing to bet on.
**Verdict: untestable at this volume; descriptive timing gap is negligible. No candidate. READY FOR SHARP: no.**
Forward: auto-scorer latest entry (AH14, 2026-11-30) fwd n 12, +20.4%, CLV_pin -1.0%: far below n 150. Nothing clears.
Next: (1) NBA is stuck on thin volume: HR is rarely 1-3% off the consensus at any read. New edges likely need new markets (blocks, steals, combos) or more books per read; proposal for the CEO only if Matt wants more pulls; (2) no scorer needed for N37.

## 2026-11-27, Run 36 (Researcher scheduled daily; NBA FADE OF THE HR-STALE CONSENSUS MOVE, priority 2; run on the 2026-11-30 clock)
Registered before any test: H36n in HYPOTHESES.md (Run 36), the mirror of H33n. Code research/code/run36/nba_h36.py, output nba_h36_results.txt. Stored data only (34 nights Oct 25 - Nov 29), no key. Discovery = all stored nights. These are the rows H33n already read, so this is not independent evidence. Forward from 2026-11-30 (none yet).
- H36n FADE (same trigger as H33n; bet the OPPOSITE side at HR's C price, -200..+200, first per player/night): n 79 graded, 37-42, -9.33u, ROI -11.8% [90% CI -29.0, +6.0], CLV_pin -8.9% (n 75), placebo 0.65. Over 23-29 -19.4% (n 52); under 14-13 +2.8% (n 27). By market: points 11-8 +7.2% (n 19, CI spans zero), assists -6.2% (n 21), rebounds -26.4% (n 23), threes -20.7% (n 16).
- Reading: the CLV is the telling number. After the fade bet, the other books kept moving toward the consensus side, so the fade is on the wrong side of the close. Consensus moves that HR has not taken tend to persist; HR's stale price is not a fade opportunity.
- The same script also re-ran the closed S33n price-shop section on the new nights: n 334 graded, -3.1%, CLV_pin -0.8% (n 287). Not a new test; recorded only so the output file is not misread.
**Verdict: FAILED. No candidate. READY FOR SHARP: no.**
Forward: the nightly auto-scorer's latest entry (AH13, 2026-11-29) is n 145 graded, +1.2%, CLV_pin -3.2%. Nothing clears the bar.
Next: (1) H36n forward from 2026-11-30 is not needed to decide (the close already runs against it); keep only if the CEO wants the fade watched; (2) no data proposal.

## 2026-11-29, Run 35 (Researcher daily; EARLY-READ EDGE AT A LOOSER BAR, NBA)

## 2026-11-30, AH14 (auto; Small FAIR moves (2-3 pt, ev_pin >= 0))
Filter: MOVES where move 2-3 pts AND ev_pin >= 0 (the small-move FAIR question). MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 11 nights): n 17 graded 17 10-7 +2.87u ROI +16.9% CLV_pin -0.1% (n 16)
Discovery FAIR (ev_pin>=0): n 17 graded 17 10-7 +2.87u ROI +16.9% CLV_pin -0.1% (n 16)
Forward (>=2026-11-10, 6 nights): n 12 graded 12 7-5 +2.45u ROI +20.4% CLV_pin -1.0% (n 11)
Forward FAIR: n 12 graded 12 7-5 +2.45u ROI +20.4% CLV_pin -1.0% (n 11)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Registered before any test: E35n-a/E35n-b in HYPOTHESES.md (Run 35); P34n at +3% fired only 5 times, so the bar drops to EV >= +1% vs others' median at read A. Code research/code/run35/nba_e35.py, output nba_e35_results.txt. Stored data only (33 nights Oct 25 - Nov 28), no key. Forward from 2026-11-29 (none yet).
- E35n-a bet at A price: n 23, 22 graded, 14-8, +6.62u, ROI +30.1% [90% CI -6.1, +64.6], CLV_pin +1.5% (n 15). Under 12-6 +39.8% (n 19); over n 4.
- E35n-b same rows at C price: n 17, 10-7, +3.81u, ROI +22.4% [-18.3, +62.5], CLV_pin -4.1%.
- Reading: still only about 23 bets in 33 nights, CI spans zero. The A price is better than C on the same rows (CLV +1.5% vs -4.1%), same direction as NHL. Sample far too small to call.
**Verdict: no candidate (n 22 is not a result). READY FOR SHARP: no.**
Forward: auto-scorer's latest entry (AH13 fwd +1.2% n145, CLV_pin -3.2%) is below bar; nothing clears.
Next: (1) forward counts accrue slowly (~0.7 a night); (2) proposal for the CEO: earlier reads or more reads per day would raise volume, only if Matt wants more pulls.

## 2026-11-27, Run 33 (Researcher daily; price shop + HR lag, NBA ports of NHL S32a/H33a)

## 2026-11-29, AH13 (auto; Stale HR + unders)
Filter: MOVES where HR price unchanged AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 31 nights): n 210 graded 206 116-90 +9.11u ROI +4.4% CLV_pin -3.1% (n 183)
Discovery FAIR (ev_pin>=0): n 29 graded 29 14-15 -3.43u ROI -11.8% CLV_pin -0.1% (n 25)
Forward (>=2026-11-10, 18 nights): n 145 graded 143 78-65 +1.76u ROI +1.2% CLV_pin -3.2% (n 132)
Forward FAIR: n 18 graded 18 6-12 -6.81u ROI -37.8% CLV_pin +0.0% (n 17)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-28, Run 34 (Researcher daily; HR MOVES ALONE + EARLY-READ TIMING, NBA ports)
Registered before any test: H34n-a/b and P34n-a/b in HYPOTHESES.md (Run 34). Code research/code/run34/nba_r34.py, output nba_r34_results.txt. Stored data only (32 odds nights Oct 25 - Nov 27), no key. Discovery = all stored nights; forward from 2026-11-28 (none yet).
- H34n-a FOLLOW HR solo move: n 77 graded, 37-40, -9.38u, ROI -12.2% [90% CI -28.8, +4.4], CLV_pin -7.8%. Over -28.0% [-47.3, -8.1] (n 51); under +18.9% (n 26, CI spans 0).
- H34n-b FADE: n 78, 40-38, -0.38u, ROI -0.5% [-17.5, +17.2], CLV_pin -4.6%. Under +16.2% [-4.5, +36.8] (n 51, post hoc split).
- P34n-a/b early-read EV >= +3% vs others' median: only 5 rows in 32 nights (4-0). NBA books at read A almost never leave HR 3% above consensus. Untestable, no result.
**Verdict: H34n-a/b FAILED (no positive ROI with CLV; CLV negative in every cut). P34n untestable. No candidate. READY FOR SHARP: no.**
Forward: auto-scorer's latest entry AH12 fwd -2.3% n194 (below bar); nothing clears.
Next: (1) no scorers needed; (2) NBA idea backlog is thin on stored data: new edges likely need more reads a day (proposal for CEO only if Matt wants more pulls).

## 2026-11-28, AH12 (auto; Solo large (3+ pt, solo Pinnacle))
Filter: MOVES where move >= 3 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 30 nights): n 309 graded 304 165-139 +4.12u ROI +1.4% CLV_pin -3.4% (n 261)
Discovery FAIR (ev_pin>=0): n 55 graded 53 31-22 +6.54u ROI +12.3% CLV_pin -0.2% (n 46)
Forward (>=2026-11-10, 17 nights): n 199 graded 194 102-92 -4.46u ROI -2.3% CLV_pin -3.6% (n 175)
Forward FAIR: n 32 graded 30 15-15 -2.59u ROI -8.6% CLV_pin +0.4% (n 27)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered before any test: S33n and H33n in HYPOTHESES.md (Run 33). Code research/code/run33/nba_r33.py, output nba_r33_results.txt. Stored data only (31 odds nights Oct 25 - Nov 25), no key. Discovery = all stored nights; forward from 2026-11-27 (none yet).
- S33n price shop (HR decimal >= 5% above median of >= 3 other books, -200..+200): n 300, 297 graded, 132-165, -16.62u, ROI -5.6% [90% CI -16.1, +3.9], CLV -0.8% (n 257), placebo 0.93. Over -13.7% (n 42), under -4.3% (n 255). By market: points +1.0% (n 50), assists -7.7%, rebounds -4.2%, threes -8.8%.
- H33n HR lags consensus (others' median moves >= 2 pts A->C, HR < 0.5 pt): n 74, 36-38, -3.96u, ROI -5.4% [-23.8, +12.7], CLV -2.6%. Over 9-15 -31.8% [-61.8, -2.2] (n 24); under 27-23 +7.3% [-15.3, +31.4] (n 50, post hoc split, noise).
**Verdict: both FAILED on discovery (negative ROI and CLV). No candidate. READY FOR SHARP: no.** Unlike NHL shots, an NBA price shop gives no lead: HR's longest-price rows lose about the hold.
Forward: auto-scorer's latest entry (AH11 fwd -0.5% n106) below bar; nothing clears.
Next: (1) no scorer needed for S33n/H33n; (2) backlog: time-of-day staleness needs more than 4 reads a day, which we do not store (proposal for CEO only if Matt wants more pulls).

## 2026-11-25, Run 30 (Researcher daily; R30a main-line majority, NBA)

## 2026-11-27, AH11 (auto; Morning overs vs unders)
Filter: MOVES in 11AM->90 window, split by side. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 558 graded 550 291-259 -14.14u ROI -2.6% CLV_pin -4.5% (n 544)
Discovery FAIR (ev_pin>=0): n 34 graded 34 22-12 +9.64u ROI +28.4% CLV_pin -0.2% (n 34)
Forward (>=2026-11-10, 4 nights): n 106 graded 106 58-48 -0.53u ROI -0.5% CLV_pin -4.5% (n 102)
Forward FAIR: n 3 graded 3 1-2 -1.20u ROI -40.0% CLV_pin -1.1% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-26, Run 32 (Researcher daily; PINNACLE LINE LEVEL vs HARD ROCK LINE, priority 2 book comparison)
Registered before any test: N32a/N32b in HYPOTHESES.md (Run 32). Code research/code/run32/line_level_n32.py, output line_level_n32_results.txt. Stored data only (31 odds nights, Oct 25 - Nov 25), no key. Discovery = all stored nights; forward from 2026-11-26 (none yet).
- N32a follow Pinnacle's main line (HR line differs by >= 0.5; over if Pinnacle line higher, else under; at HR's price): n 1,640 graded, 886-754, -86.53u, ROI -5.3% [90% CI -8.6, -1.8], CLV_pin -8.1% (n 61, close line often changes so CLV n is small), placebo 1.0. Over -6.6%, under -2.9%. Points -5.3%, rebounds -1.0%, assists -11.6%, threes -7.0%.
- N32b fade (opposite side): n 1,666 graded, 763-903, -121.49u, ROI -7.3% [-11.3, -3.3], CLV_pin -4.0%.
**Verdict: FAILED, both directions lose about the hold.** Hard Rock's price already compensates for a line that differs from Pinnacle's; a line gap is not a bet. READY FOR SHARP: no.
Forward: auto-scorer latest entries (AH9 -14.6% n305, AH10 -8.3% n330) are below bar; R30a/N31 still need scorers.
Next: (1) no forward scorer needed for N32 (failed); (2) idea backlog: HR price vs other books' raw price shop on NBA (NHL S32a lead below) once NHL forward shows anything.

## 2026-11-26, AH10 (auto; Large move unders by size band (3-4 vs 4+))
Filter: MOVES: unders, split 3-4 pts vs 4+ pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 30 nights): n 567 graded 553 284-269 -32.62u ROI -5.9% CLV_pin -3.1% (n 503)
Discovery FAIR (ev_pin>=0): n 85 graded 83 43-40 -1.36u ROI -1.6% CLV_pin +0.1% (n 73)
Forward (>=2026-11-10, 16 nights): n 340 graded 330 166-164 -27.54u ROI -8.3% CLV_pin -3.0% (n 301)
Forward FAIR: n 49 graded 47 20-27 -9.70u ROI -20.6% CLV_pin +0.2% (n 44)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR

Registered in HYPOTHESES.md (Run 30) before any test. Books' main-line majority vs Hard Rock's line: >= 4 other books, strict majority above -> HR OVER, below -> HR UNDER, reads B and C, -200..+200, points / rebounds / assists / threes. Stored data only, no key. Code research/code/run30/main_line_majority.py, output main_line_majority_results.txt.
- R30a discovery (all nights through 2026-11-25): 1,034 graded, 593-441, -22.25u, ROI -2.2% [90% CI -6.1..+1.9], CLV_pin -4.6% (n218). Placebo share 0.98.
- By market: points -4.1% (n505), rebounds +3.5% (n285, CI -4.1..+10.7, CLV -4.7%), assists -7.9% (n165), threes +2.0% (n79). Over -5.0%, under +0.3%.
**Verdict: FAILED on discovery. No candidate for the Sharp.** The book majority does not point to the side that wins; CLV is negative in every cut. Forward judged from 2026-11-26 (none yet).
Next: (1) forward scorer for R30a from 2026-11-26 (Engineer, nightly auto run); (2) R29a/b and R28 items still need scorers.
## 2026-11-25, Run 31 (Researcher daily; TWO-STEP PINNACLE TREND, priority 1 line movement)
Registered before any test: N31a/N31b in HYPOTHESES.md (Run 31). Code research/code/run31/trend_n31.py, output research/code/run31/trend_n31_results.txt. Stored data only (31 odds nights, Oct 25 - Nov 25; box scores for grading). No odds pull, no credits. Discovery = every stored night; forward starts 2026-11-26.
Rule: Pinnacle de-vigged fair moves >= 1 pt on each of two steps (A->B, B->C) the same way, cumulative >= 3 pts, Hard Rock two-sided on the line at C, bet price -200..+200. Population: 80 trend-follow bets, 81 trend-fade bets (first per player/market/night).
- N31a FOLLOW the trend at HR's C price: n 80 graded 80, 41-39, -6.28u, ROI -7.9% [90% CI -23.9, +8.7], CLV_pin -4.1% (n 79), placebo share 0.68. Overs 47: -3.0%; unders 33: -14.8%. By market: points 27 bets +2.1%, rebounds 25 -0.7%, assists 19 -22.4%, threes 9 -27.0%.
- N31b FADE (opposite side at HR's C price): n 81 graded 81, 39-42, -4.08u, ROI -5.0% [-22.5, +11.4], CLV_pin -8.5% (n 80), placebo share 0.87. Overs 34: -0.5%; unders 47: -8.3%. By market: assists 19 +17.4% (CI -13, +48), points 28 -17.7%, rebounds 25 -14.7%, threes 9 +14.0% (n 9).
**Verdict: nothing passed; no candidate for the Sharp. READY FOR SHARP: no.** Follow loses and fade loses: the trend is not a usable direction at Hard Rock's price. Follow's CLV is -4.1 pts (HR's C price is already worse than Pinnacle's later fair), so the trend is not what is being paid. The assists fade (+17.4%, n 19) is a 19-bet cell found after splitting by market; it is a lead for the forward test, not a result.
Volume: about 2.6 bets a night, so 150 graded forward takes about 2 months (early Feb). Forward scoring is not automated yet.
Next: (1) N31a/N31b forward from 2026-11-26 (Engineer adds a scorer to the nightly auto run; reuse run31/trend_n31.py with the forward window); (2) NHL port (T31a/T31b) has only 7 bets in 44 nights, so it is untestable as written (see the NHL log); (3) no data proposal: the test needs only A, B, C and D reads already stored.

## 2026-11-24, Run 30 (Researcher daily; MARKET SPLIT of the Pinnacle-move population, priority 4)
Registered before any test: MK1-MK4 in HYPOTHESES.md (Run 30). Discovery = every stored night through 2026-11-25; forward starts 2026-11-26 (no forward nights yet). Population unchanged from AH1-AH15: auto_hypothesis.build_moves() (Pinnacle >= 2 pt move, Hard Rock two-sided on the line both reads, -200..+200, first per player/market/night). Stored data only, no key. Code research/code/r2026_11_24/mk_market.py, output mk_results.txt.
Re-scored: AH9 (latest auto entry, 2026-11-25) forward 140-165, -44.61u, ROI -14.6%, CLV_pin -3.9% (below bar, unchanged).

- All markets, reference: n 1422 graded, 749-673, -37.58u, ROI -2.6%, CLV_pin -4.2% (n 1252).
- MK1 points: n 451, 236-215, -15.40u, ROI -3.4%, 90% CI [-10.4, +3.5], CLV_pin -3.7% (n 393), placebo share 0.99.
- MK2 rebounds: n 422, 232-190, +2.48u, ROI +0.6%, 90% CI [-6.8, +8.2], CLV_pin -4.6% (n 367), placebo share 0.98.
- MK3 assists: n 286, 154-132, -5.75u, ROI -2.0%, 90% CI [-10.3, +6.8], CLV_pin -4.3% (n 260), placebo share 0.86.
- MK4 threes: n 263, 127-136, -18.92u, ROI -7.2%, 90% CI [-17.2, +2.6], CLV_pin -4.1% (n 232), placebo share 0.37.

**Verdict: no market clears; no candidate for the Sharp.** Rebounds is the only near-zero line (+0.6%) and its CLV is -4.6%, so the move population shows no market where Hard Rock's price beats the close. The placebo column is the share of shuffled W/L assignments at or above the actual ROI: 0.99 for points and 0.98 for rebounds means the actual wins sat on worse prices than random would give. Discovery only; nothing here can pass.
Next: (1) forward scoring of MK1-MK4 from 2026-11-26 (Engineer adds a scorer to the nightly auto run); (2) R29a/b and R28 items still need scorers; (3) R28g totals and R28h blocks/steals/combos need a credit decision from Matt (not stored; assists IS stored and MK3 covers it).

## 2026-11-21 (Researcher run 29, daily; code research/code/r29/nba_r29.py; registered in HYPOTHESES.md before any test)
Stored data only: data/shadow reads A/B/C/D/X* (every side, price, market fair, hold), graded from data/state/box. No odds pull, no credits. Discovery = nights through 2026-11-25 (Run 29 registered this run; forward starts 2026-11-26).
- R29a Read timing, paired: every Hard Rock side at -200..+200 on points, rebounds, assists, threes seen at BOTH read A and read C (same player, market, line, side, night). n 12,442 sides.
  At A price: 6,204-6,238 (W-L), ROI -6.2% [90% CI -6.4, -5.9], CLV -3.25 pts vs C fair. At C price: ROI -6.3% [-6.6, -6.1], CLV -3.26 pts.
  Paired A-minus-C units per bet +0.002 (A better on 2,153 of 12,442 pairs). Shuffle placebo share >= actual 1.000.
  **Verdict: no timing edge.** The early read and the late read price the same sides within 0.1 pt of ROI. Both are the hold (~-6%). Price timing does not rescue the books.
- R29b Low-hold favorites (hold <= 0.045 at read C): 0 sides. The floor is real: across all 20,412 read-C sides on the four markets the minimum hold is 4.64% (median 6.8%; 3,800 sides at or under 6.0%), so this filter cannot run on stored data. Mirror (favorite, hold >= 0.07, context only): n 275, W-L 149-126, ROI -8.3% [-16.6, -0.4], CLV -3.9 pts. Heavier-vig favorites lose more; no pass, the mirror is not a bet.
- Forward: no nights yet for R29 (first forward night 2026-11-26). R28a-R28h also forward from 2026-11-21 (nothing scored yet by this run).
- Auto-scorer (read, not re-run): latest AH9 (2-4 books following, forward n 305 graded, ROI -14.6%, CLV -3.9 pts, BELOW BAR); AH8 unders late (forward n 21, +38.5%, 2 nights, too early); AH6 (forward n 19, +44%, 2 nights); AH7 (forward n 2 nights).
- Finding on data: NBA stored data has no price below ~4.5% hold at read C, so "cheap line" ideas are not testable here. Hold, not timing, is the wall.
**Verdict: nothing passed; no candidate for the Sharp. READY FOR SHARP: no.**
Next: (1) R28a-R28h forward scorers (Engineer) before the first forward night reads; (2) R29a/R29b forward from 2026-11-26 (add a scorer to the nightly auto-scorer via Engineer); (3) data proposal for the CEO: a totals pull (R28g) and blocks/steals/combos (R28h) need credits, Matt's call.

## 2026-11-16, Run DM (Sharp; data mining 2026-11-16 — three leads registered)

## 2026-11-25, AH9 (auto; 2-4 books following (consensus middle band))
Filter: MOVES where 2-4 other books moved >= 1 pt the same way. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 28 nights): n 532 graded 517 266-251 -20.87u ROI -4.0% CLV_pin -4.0% (n 442)
Discovery FAIR (ev_pin>=0): n 58 graded 55 29-26 +2.91u ROI +5.3% CLV_pin -0.6% (n 47)
Forward (>=2026-11-10, 15 nights): n 316 graded 305 140-165 -44.61u ROI -14.6% CLV_pin -3.9% (n 260)
Forward FAIR: n 38 graded 35 15-20 -6.15u ROI -17.6% CLV_pin -0.6% (n 31)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: BELOW BAR


## 2026-11-24, AH8 (auto; Unders in last 90 min)
Filter: MOVES where side = under AND window in last 90 min. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 101 graded 101 69-32 +24.73u ROI +24.5% CLV_pin -3.0% (n 68)
Discovery FAIR (ev_pin>=0): n 20 graded 20 12-8 +2.48u ROI +12.4% CLV_pin -0.0% (n 12)
Forward (>=2026-11-10, 2 nights): n 21 graded 21 16-5 +8.08u ROI +38.5% CLV_pin -2.7% (n 14)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-23, AH7 (auto; 45->20 window only)
Filter: MOVES in the 45->20 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 13 nights): n 65 graded 65 38-27 +6.06u ROI +9.3% CLV_pin - (n 0)
Discovery FAIR (ev_pin>=0): n 10 graded 10 7-3 +3.47u ROI +34.7% CLV_pin - (n 0)
Forward (>=2026-11-10, 2 nights): n 10 graded 10 4-6 -2.34u ROI -23.4% CLV_pin - (n 0)
Forward FAIR: n 1 graded 1 0-1 -1.00u ROI -100.0% CLV_pin - (n 0)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-22, AH6 (auto; 90->45 window only)
Filter: MOVES in the 90->45 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 14 nights): n 127 graded 127 77-50 +13.49u ROI +10.6% CLV_pin -4.0% (n 125)
Discovery FAIR (ev_pin>=0): n 14 graded 14 9-5 +3.14u ROI +22.4% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 2 nights): n 20 graded 20 16-4 +8.86u ROI +44.3% CLV_pin -3.0% (n 19)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

## 2026-11-21, Run 28 (Researcher; idea register, no results)
- 8 new ideas registered as R28a-R28h (see HYPOTHESES.md). Nothing tested yet; forward from 2026-11-21 reads. R28f is a descriptive audit; R28g and R28h need credits (totals and blocks/steals/combos are not stored). Scorers needed from the Engineer for R28a-R28e; R28c needs lineups.json prior-state history to be confirmed first. No lab.json entries yet: each new track needs a summary writer first.


## 2026-11-21, AH5 (auto; Large solo (4+ pt solo Pinnacle move))
Filter: MOVES where move >= 4 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 24 nights): n 107 graded 106 62-44 +8.27u ROI +7.8% CLV_pin -3.4% (n 85)
Discovery FAIR (ev_pin>=0): n 22 graded 21 13-8 +3.03u ROI +14.4% CLV_pin -0.4% (n 18)
Forward (>=2026-11-10, 11 nights): n 62 graded 61 34-27 +0.92u ROI +1.5% CLV_pin -4.0% (n 54)
Forward FAIR: n 10 graded 9 4-5 -1.98u ROI -22.0% CLV_pin -0.1% (n 8)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-20, AH4 (auto; Stale HR + FAIR (HR stale, EV >= 0))
Filter: MOVES where HR price unchanged (stale) AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 17 nights): n 35 graded 35 19-16 +1.57u ROI +4.5% CLV_pin -0.6% (n 31)
Discovery FAIR (ev_pin>=0): n 35 graded 35 19-16 +1.57u ROI +4.5% CLV_pin -0.6% (n 31)
Forward (>=2026-11-10, 8 nights): n 20 graded 20 8-12 -4.46u ROI -22.3% CLV_pin -0.4% (n 19)
Forward FAIR: n 20 graded 20 8-12 -4.46u ROI -22.3% CLV_pin -0.4% (n 19)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-19, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 103 graded 103 62-41 +11.92u ROI +11.6% CLV_pin -3.1% (n 60)
Discovery FAIR (ev_pin>=0): n 14 graded 14 11-3 +6.80u ROI +48.6% CLV_pin +0.2% (n 10)
Forward (>=2026-11-10, 2 nights): n 15 graded 15 10-5 +3.37u ROI +22.4% CLV_pin -2.5% (n 7)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH15 (auto; Late + FAIR (last 90 min, ev_pin >= 0))
Filter: MOVES where window is last 90 min AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 10 nights): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Discovery FAIR (ev_pin>=0): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 1 nights): n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH14 (auto; Small FAIR moves (2-3 pt, ev_pin >= 0))
Filter: MOVES where move 2-3 pts AND ev_pin >= 0 (the small-move FAIR question). MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 7 nights): n 10 graded 8 4-4 -0.43u ROI -5.4% CLV_pin -0.2% (n 9)
Discovery FAIR (ev_pin>=0): n 10 graded 8 4-4 -0.43u ROI -5.4% CLV_pin -0.2% (n 9)
Forward (>=2026-11-10, 2 nights): n 5 graded 3 1-2 -0.85u ROI -28.3% CLV_pin -2.6% (n 4)
Forward FAIR: n 5 graded 3 1-2 -0.85u ROI -28.3% CLV_pin -2.6% (n 4)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH13 (auto; Stale HR + unders)
Filter: MOVES where HR price unchanged AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 113 graded 98 56-42 +4.96u ROI +5.1% CLV_pin -2.9% (n 95)
Discovery FAIR (ev_pin>=0): n 22 graded 20 10-10 -2.08u ROI -10.4% CLV_pin -0.1% (n 19)
Forward (>=2026-11-10, 7 nights): n 48 graded 35 18-17 -2.39u ROI -6.8% CLV_pin -2.9% (n 44)
Forward FAIR: n 11 graded 9 2-7 -5.46u ROI -60.7% CLV_pin +0.0% (n 11)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH12 (auto; Solo large (3+ pt, solo Pinnacle))
Filter: MOVES where move >= 3 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 178 graded 167 96-71 +13.22u ROI +7.9% CLV_pin -3.1% (n 146)
Discovery FAIR (ev_pin>=0): n 33 graded 30 20-10 +9.16u ROI +30.5% CLV_pin -0.7% (n 27)
Forward (>=2026-11-10, 7 nights): n 68 graded 57 33-24 +4.64u ROI +8.1% CLV_pin -3.3% (n 60)
Forward FAIR: n 10 graded 7 4-3 +0.02u ROI +0.3% CLV_pin -0.0% (n 8)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH10 (auto; Large move unders by size band (3-4 vs 4+))
Filter: MOVES: unders, split 3-4 pts vs 4+ pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 21 nights): n 363 graded 336 179-157 -6.13u ROI -1.8% CLV_pin -3.1% (n 322)
Discovery FAIR (ev_pin>=0): n 57 graded 51 28-23 +2.43u ROI +4.8% CLV_pin +0.1% (n 48)
Forward (>=2026-11-10, 7 nights): n 136 graded 113 61-52 -1.04u ROI -0.9% CLV_pin -2.6% (n 120)
Forward FAIR: n 21 graded 15 5-10 -5.90u ROI -39.3% CLV_pin +0.5% (n 19)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH9 (auto; 2-4 books following (consensus middle band))
Filter: MOVES where 2-4 other books moved >= 1 pt the same way. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 361 graded 325 185-140 +20.66u ROI +6.4% CLV_pin -3.8% (n 307)
Discovery FAIR (ev_pin>=0): n 40 graded 34 20-14 +6.42u ROI +18.9% CLV_pin -0.2% (n 32)
Forward (>=2026-11-10, 7 nights): n 145 graded 113 59-54 -3.08u ROI -2.7% CLV_pin -3.1% (n 125)
Forward FAIR: n 20 graded 14 6-8 -2.64u ROI -18.9% CLV_pin +0.2% (n 16)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH8 (auto; Unders in last 90 min)
Filter: MOVES where side = under AND window in last 90 min. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 101 graded 101 69-32 +24.73u ROI +24.5% CLV_pin -3.0% (n 68)
Discovery FAIR (ev_pin>=0): n 20 graded 20 12-8 +2.48u ROI +12.4% CLV_pin -0.0% (n 12)
Forward (>=2026-11-10, 2 nights): n 21 graded 21 16-5 +8.08u ROI +38.5% CLV_pin -2.7% (n 14)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH7 (auto; 45->20 window only)
Filter: MOVES in the 45->20 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 13 nights): n 65 graded 65 38-27 +6.06u ROI +9.3% CLV_pin - (n 0)
Discovery FAIR (ev_pin>=0): n 10 graded 10 7-3 +3.47u ROI +34.7% CLV_pin - (n 0)
Forward (>=2026-11-10, 2 nights): n 10 graded 10 4-6 -2.34u ROI -23.4% CLV_pin - (n 0)
Forward FAIR: n 1 graded 1 0-1 -1.00u ROI -100.0% CLV_pin - (n 0)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH6 (auto; 90->45 window only)
Filter: MOVES in the 90->45 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 14 nights): n 127 graded 127 77-50 +13.49u ROI +10.6% CLV_pin -4.0% (n 125)
Discovery FAIR (ev_pin>=0): n 14 graded 14 9-5 +3.14u ROI +22.4% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 2 nights): n 20 graded 20 16-4 +8.86u ROI +44.3% CLV_pin -3.0% (n 19)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH5 (auto; Large solo (4+ pt solo Pinnacle move))
Filter: MOVES where move >= 4 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 81 graded 76 45-31 +7.39u ROI +9.7% CLV_pin -3.1% (n 62)
Discovery FAIR (ev_pin>=0): n 18 graded 17 12-5 +5.23u ROI +30.8% CLV_pin -0.5% (n 14)
Forward (>=2026-11-10, 7 nights): n 36 graded 31 17-14 +0.04u ROI +0.1% CLV_pin -3.8% (n 31)
Forward FAIR: n 6 graded 5 3-2 +0.22u ROI +4.5% CLV_pin -0.4% (n 4)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH4 (auto; Stale HR + FAIR (HR stale, EV >= 0))
Filter: MOVES where HR price unchanged (stale) AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 29 graded 26 14-12 +0.37u ROI +1.4% CLV_pin -0.5% (n 25)
Discovery FAIR (ev_pin>=0): n 29 graded 26 14-12 +0.37u ROI +1.4% CLV_pin -0.5% (n 25)
Forward (>=2026-11-10, 6 nights): n 14 graded 11 3-8 -5.66u ROI -51.4% CLV_pin +0.0% (n 13)
Forward FAIR: n 14 graded 11 3-8 -5.66u ROI -51.4% CLV_pin +0.0% (n 13)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 103 graded 103 62-41 +11.92u ROI +11.6% CLV_pin -3.1% (n 60)
Discovery FAIR (ev_pin>=0): n 14 graded 14 11-3 +6.80u ROI +48.6% CLV_pin +0.2% (n 10)
Forward (>=2026-11-10, 2 nights): n 15 graded 15 10-5 +3.37u ROI +22.4% CLV_pin -2.5% (n 7)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH2 (auto; Late + large (last 90 min, move 3+ pts))
Filter: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 134 graded 134 80-54 +14.18u ROI +10.6% CLV_pin -3.5% (n 87)
Discovery FAIR (ev_pin>=0): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 2 nights): n 22 graded 22 14-8 +3.77u ROI +17.1% CLV_pin -2.7% (n 16)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-16, AH1 (auto; Large unders (4+ pt move, under side))
Filter: MOVES where Pinnacle move >= 4 pts AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 20 nights): n 213 graded 207 105-102 -14.93u ROI -7.2% CLV_pin -2.7% (n 187)
Discovery FAIR (ev_pin>=0): n 40 graded 39 20-19 -1.73u ROI -4.4% CLV_pin +0.4% (n 34)
Forward (>=2026-11-10, 6 nights): n 79 graded 77 37-40 -9.84u ROI -12.8% CLV_pin -2.2% (n 69)
Forward FAIR: n 15 graded 14 5-9 -4.90u ROI -35.0% CLV_pin +0.4% (n 13)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


Source: data_mining_2026-11-16.md. Base population: 9,176 graded sides (all Pinnacle-on-line sides with HR -200..+200, shadow reads Oct 26-Nov 15, 20 slates). Three findings reviewed; all three registered as forward lab tests (DM1, DM2, DM3).

**DM1 — Minutes down 3+, unders (registered).** Discovery: n=153 (second half, Nov 6+), 64.1% hit, +19.3% ROI, 90% CI [+7.2, +31.4]. CLV_pin -5.7% (same as base): this is a player-state filter, not a pricing-edge, so CLV gate not required. Record live picks in bucket: 4 picks 1-3 — too thin to override the shadow sample, but flagged. Mirror (minutes up 3+, overs): -15.1% ROI, CI entirely negative — tracked as the inverse. Registered as DM1 with gate: n >= 100 graded forward unders in bucket, hit rate > 55%, ROI > 0.

**DM2 — Hot-form overs fade (registered).** Last-5 output 10%+ above season avg, overs: n=361, 45.7% hit, -12.6% ROI, CI [-21.0, -4.3]. Points overs: 40.0%, -25.1%. Hot unders near breakeven — no action. LVA2 overlap check done: LVA2 (line 5%+ above rolling avg) and DM2 (output 10%+ above season avg) are different features. LVA2 says overs hit when line is high; DM2 says overs miss when player is hot. These are conceptually compatible (line being high = market already priced it correctly; hot player whose line hasn't caught up = different). DS to report overlap correlation at first scoring check. Registered as DM2 with gate: n >= 80 forward overs in hot bucket, hit rate < 50%, ROI < -5%.

**DM3 — Pinnacle 3+ pts off market, skip unders (registered).** Discovery: n=81, 32-49, 39.5% hit, -26.3% ROI, CI [-43.2, -9.5]. Both halves negative (first -18.1%, second -39.6%). Overs in same bucket +13.4% — not stable (second half only +30.6%), watch only, not registered. Registered as DM3 with gate: n >= 50 forward unders in Pinnacle-outlier bucket, hit rate < 48%.

Files changed: lab.json (3 new entries: DM1, DM2, DM3), HYPOTHESES.md (Run DM section), LOG.md.

## 2026-11-15, LVA2 (Sharp; line vs rolling avg — over signal registered)

## 2026-11-16, AH11 (auto; Morning overs vs unders)
Filter: MOVES in 11AM->90 window, split by side. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 14 nights): n 526 graded 518 274-244 -12.66u ROI -2.4% CLV_pin -4.5% (n 512)
Discovery FAIR (ev_pin>=0): n 34 graded 34 22-12 +9.64u ROI +28.4% CLV_pin -0.2% (n 34)
Forward (>=2026-11-10, 3 nights): n 74 graded 74 41-33 +0.96u ROI +1.3% CLV_pin -4.4% (n 70)
Forward FAIR: n 3 graded 3 1-2 -1.20u ROI -40.0% CLV_pin -1.1% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Finding: pin_solo OVER picks where Pinnacle's line is 5%+ above the player's rolling season average hit at 100% (8-0, n=8) at min 3 prior games, vs base over rate 78.9% (15-4). Result holds across all three minimum-game cutoffs. Post-hoc discovery.
Sharp decision: Register LVA2 as forward lab test. n=8 is thin but 8-0 is notable and the logic is coherent — line set high vs recent output, overs still hitting, possible upward trend or systematic market caution. Independent from under_avg_skip (different side: overs, different condition: line above avg). Forward gate: n>=30 fresh forward over picks in the above-5% bucket (min 3 prior games), hit rate clearly above the base over rate (78.9%). No live rule change until gate is met and DS names the sample.
Files changed: lab.json (new LVA2 entry), HYPOTHESES.md (LVA2 added under Run LVA section). Shadow tracking begins 2026-11-16.

## 2026-11-15, under_avg_skip (Sharp; line vs rolling avg — under filter registered)
Finding: pin_solo UNDER picks where Pinnacle's line is 5%+ below the player's rolling season average hit at 23.5% (4-13, n=17) vs 50% base under rate. Pattern holds at min 1, 3, and 5 prior games.
Sharp decision: Register under_avg_skip as forward lab test. Post-hoc, so discovery numbers are informational only — no conclusion possible from them. Forward gate: n>=40 skipped under picks (below-5% bucket, min 3 prior games), hit rate above breakeven, skipped ROI below kept-unders ROI. No live rule change until gate is met and DS names the sample.
Files changed: lab.json (new under_avg_skip entry), HYPOTHESES.md (Run LVA section). Shadow tracking begins 2026-11-16.

## 2026-11-15, NP4 (DS; exchange move, HR unchanged)
Rule: novig AND prophetx both move fair-over >= 1 pt (0.01) same direction, HR prices unchanged, consecutive reads. Bet HR in exchange direction. No Pinnacle condition. NHL analogs: NN4/LL5. Code: scratchpad/np4_discovery.py.
Discovery Oct 25-Nov 14 (21 nights): n 861 graded 795 398-397 -46.79u ROI -5.9%
  overs: n 383 graded 355 176-179 -25.00u ROI -7.0%
  unders: n 478 graded 440 222-218 -21.78u ROI -5.0%
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: DISCOVERY - accumulating.
NOTE: Discovery shows 795 graded events over 21 nights (~38/night) — large sample base, but 50/50 W-L with negative ROI from vig. No edge visible in discovery. Forward test required; needs 150 graded.

## 2026-11-12, Run 13 (CEO; Matt: when does Pinnacle move, and how far before tip). Code: research/code/run11/when_moves.py. 18 nights, consecutive stored reads, lines Pinnacle posted at both.

## 2026-11-15, AH11 (auto; Morning overs vs unders)
Filter: MOVES in 11AM->90 window, split by side. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 14 nights): n 526 graded 518 274-244 -12.66u ROI -2.4% CLV_pin -4.5% (n 512)
Discovery FAIR (ev_pin>=0): n 34 graded 34 22-12 +9.64u ROI +28.4% CLV_pin -0.2% (n 34)
Forward (>=2026-11-10, 3 nights): n 74 graded 74 41-33 +0.96u ROI +1.3% CLV_pin -4.4% (n 70)
Forward FAIR: n 3 graded 3 1-2 -1.20u ROI -40.0% CLV_pin -1.1% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH10 (auto; Large move unders by size band (3-4 vs 4+))
Filter: MOVES: unders, split 3-4 pts vs 4+ pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 19 nights): n 312 graded 307 167-140 +0.90u ROI +0.3% CLV_pin -3.1% (n 277)
Discovery FAIR (ev_pin>=0): n 44 graded 44 26-18 +6.00u ROI +13.6% CLV_pin -0.2% (n 36)
Forward (>=2026-11-10, 5 nights): n 85 graded 84 49-35 +5.99u ROI +7.1% CLV_pin -2.3% (n 75)
Forward FAIR: n 8 graded 8 3-5 -2.33u ROI -29.1% CLV_pin -0.2% (n 7)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH9 (auto; 2-4 books following (consensus middle band))
Filter: MOVES where 2-4 other books moved >= 1 pt the same way. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 18 nights): n 301 graded 296 171-125 +23.07u ROI +7.8% CLV_pin -3.9% (n 258)
Discovery FAIR (ev_pin>=0): n 28 graded 28 18-10 +8.47u ROI +30.3% CLV_pin -0.7% (n 23)
Forward (>=2026-11-10, 5 nights): n 85 graded 84 45-39 -0.67u ROI -0.8% CLV_pin -3.2% (n 76)
Forward FAIR: n 8 graded 8 4-4 -0.59u ROI -7.4% CLV_pin -0.9% (n 7)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH8 (auto; Unders in last 90 min)
Filter: MOVES where side = under AND window in last 90 min. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 101 graded 101 69-32 +24.73u ROI +24.5% CLV_pin -3.0% (n 68)
Discovery FAIR (ev_pin>=0): n 20 graded 20 12-8 +2.48u ROI +12.4% CLV_pin -0.0% (n 12)
Forward (>=2026-11-10, 2 nights): n 21 graded 21 16-5 +8.08u ROI +38.5% CLV_pin -2.7% (n 14)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH7 (auto; 45->20 window only)
Filter: MOVES in the 45->20 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 13 nights): n 65 graded 65 38-27 +6.06u ROI +9.3% CLV_pin - (n 0)
Discovery FAIR (ev_pin>=0): n 10 graded 10 7-3 +3.47u ROI +34.7% CLV_pin - (n 0)
Forward (>=2026-11-10, 2 nights): n 10 graded 10 4-6 -2.34u ROI -23.4% CLV_pin - (n 0)
Forward FAIR: n 1 graded 1 0-1 -1.00u ROI -100.0% CLV_pin - (n 0)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH6 (auto; 90->45 window only)
Filter: MOVES in the 90->45 minute window. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 14 nights): n 127 graded 127 77-50 +13.49u ROI +10.6% CLV_pin -4.0% (n 125)
Discovery FAIR (ev_pin>=0): n 14 graded 14 9-5 +3.14u ROI +22.4% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 2 nights): n 20 graded 20 16-4 +8.86u ROI +44.3% CLV_pin -3.0% (n 19)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH4 (auto; Stale HR + FAIR (HR stale, EV >= 0))
Filter: MOVES where HR price unchanged (stale) AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 13 nights): n 19 graded 19 12-7 +3.82u ROI +20.1% CLV_pin -0.8% (n 16)
Discovery FAIR (ev_pin>=0): n 19 graded 19 12-7 +3.82u ROI +20.1% CLV_pin -0.8% (n 16)
Forward (>=2026-11-10, 4 nights): n 4 graded 4 1-3 -2.20u ROI -55.0% CLV_pin +0.1% (n 4)
Forward FAIR: n 4 graded 4 1-3 -2.20u ROI -55.0% CLV_pin +0.1% (n 4)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 103 graded 103 62-41 +11.92u ROI +11.6% CLV_pin -3.1% (n 60)
Discovery FAIR (ev_pin>=0): n 14 graded 14 11-3 +6.80u ROI +48.6% CLV_pin +0.2% (n 10)
Forward (>=2026-11-10, 2 nights): n 15 graded 15 10-5 +3.37u ROI +22.4% CLV_pin -2.5% (n 7)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH2 (auto; Late + large (last 90 min, move 3+ pts))
Filter: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 134 graded 134 80-54 +14.18u ROI +10.6% CLV_pin -3.5% (n 87)
Discovery FAIR (ev_pin>=0): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 2 nights): n 22 graded 22 14-8 +3.77u ROI +17.1% CLV_pin -2.7% (n 16)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH1 (auto; Large unders (4+ pt move, under side))
Filter: MOVES where Pinnacle move >= 4 pts AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 19 nights): n 191 graded 187 100-87 -4.02u ROI -2.1% CLV_pin -2.8% (n 169)
Discovery FAIR (ev_pin>=0): n 32 graded 32 18-14 +1.84u ROI +5.8% CLV_pin +0.2% (n 27)
Forward (>=2026-11-10, 5 nights): n 57 graded 57 32-25 +1.08u ROI +1.9% CLV_pin -2.3% (n 51)
Forward FAIR: n 7 graded 7 3-4 -1.33u ROI -19.0% CLV_pin -0.2% (n 6)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH15 (auto; Late + FAIR (last 90 min, ev_pin >= 0))
Filter: MOVES where window is last 90 min AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 10 nights): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Discovery FAIR (ev_pin>=0): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 1 nights): n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH14 (auto; Small FAIR moves (2-3 pt, ev_pin >= 0))
Filter: MOVES where move 2-3 pts AND ev_pin >= 0 (the small-move FAIR question). MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 5 nights): n 5 graded 5 3-2 +0.42u ROI +8.3% CLV_pin +1.6% (n 5)
Discovery FAIR (ev_pin>=0): n 5 graded 5 3-2 +0.42u ROI +8.3% CLV_pin +1.6% (n 5)
Forward (>=2026-11-10, 0 nights): n 0 graded 0 0-0 +0.00u ROI - CLV_pin - (n 0)
Forward FAIR: n 0 graded 0 0-0 +0.00u ROI - CLV_pin - (n 0)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH13 (auto; Stale HR + unders)
Filter: MOVES where HR price unchanged AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 18 nights): n 91 graded 89 55-34 +12.21u ROI +13.7% CLV_pin -2.8% (n 75)
Discovery FAIR (ev_pin>=0): n 15 graded 15 9-6 +1.17u ROI +7.8% CLV_pin -0.2% (n 12)
Forward (>=2026-11-10, 5 nights): n 26 graded 26 17-9 +4.86u ROI +18.7% CLV_pin -2.5% (n 24)
Forward FAIR: n 4 graded 4 1-3 -2.20u ROI -55.0% CLV_pin +0.1% (n 4)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, AH12 (auto; Solo large (3+ pt, solo Pinnacle))
Filter: MOVES where move >= 3 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 18 nights): n 148 graded 148 87-61 +15.37u ROI +10.4% CLV_pin -2.8% (n 121)
Discovery FAIR (ev_pin>=0): n 26 graded 26 17-9 +7.90u ROI +30.4% CLV_pin -0.8% (n 22)
Forward (>=2026-11-10, 5 nights): n 38 graded 38 24-14 +6.79u ROI +17.9% CLV_pin -2.4% (n 35)
Forward FAIR: n 3 graded 3 1-2 -1.23u ROI -41.0% CLV_pin +0.9% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-15, NP1-NP3 (DS; NHL parity registration — sharp/soft split, fade soft move, whole-market follow)
Registered from nhl_parity_2026-11-15.md. NHL analogs: MM2a/b (NP1), NN6 (NP2), NN5 (NP3).
Code: research/code/np1_np2_np3_discovery.py. Discovery = all 21 nights Oct 25-Nov 14. Forward from Nov 15. Gate: 150 graded.

NP1 (sharp vs soft split, B/C reads, abs(sf-tf)>=0.03, EV>=0 vs sharp):
Discovery (21 nights): n 90 graded 87 49-38 +11.48u ROI +13.2%
  over subset: n 7 graded 6 3-3 +0.30u ROI +4.9%
  under subset: n 83 graded 81 46-35 +11.18u ROI +13.8%
Sample: 90 bets but all discovery (all 21 nights already seen). Gate at 150 graded forward.

NP2 (fade soft move, sharp not follow, HR stale, EV>=0 vs sharp):
Discovery (21 nights): 23 candidate pairs before EV gate; 0 bets after EV gate.
Sharp never prices the fade side favorably at HR's stale price — EV gate is structural.
Sample: too thin to judge. Accumulating forward.

NP3 (whole market moves >= 3 books, HR still, follow direction, not conditioned on Pinnacle):
Discovery (21 nights): n 3 graded 3 1-2 -0.85u ROI -28.3%
Sample: 3 bets. Too thin to judge. Accumulating forward.

## 2026-11-15, AH5 (auto; Large solo (4+ pt solo Pinnacle move))
Filter: MOVES where move >= 4 pts AND others < 1 pt. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 18 nights): n 66 graded 66 42-24 +12.07u ROI +18.3% CLV_pin -2.2% (n 51)
Discovery FAIR (ev_pin>=0): n 14 graded 14 10-4 +4.78u ROI +34.1% CLV_pin -0.3% (n 12)
Forward (>=2026-11-10, 5 nights): n 21 graded 21 14-7 +4.72u ROI +22.5% CLV_pin -2.0% (n 20)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.3% (n 2)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


## 2026-11-14, AH4 (auto; Stale HR + FAIR (HR stale, EV >= 0))
Filter: MOVES where HR price unchanged (stale) AND ev_pin >= 0. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 12 nights): n 18 graded 18 12-6 +4.82u ROI +26.8% CLV_pin -0.9% (n 15)
Discovery FAIR (ev_pin>=0): n 18 graded 18 12-6 +4.82u ROI +26.8% CLV_pin -0.9% (n 15)
Forward (>=2026-11-10, 3 nights): n 3 graded 3 1-2 -1.20u ROI -40.0% CLV_pin -0.3% (n 3)
Forward FAIR: n 3 graded 3 1-2 -1.20u ROI -40.0% CLV_pin -0.3% (n 3)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

- 2026-11-13 (Researcher run 9, daily; NBA; books, not players). No key used, no odds pull.
  Registered BB1a/BB1b (book agreement, dispersion of other books' no-vig fairs) in HYPOTHESES.md before any test.
  NOT TESTED THIS RUN: data/odds has no read labels (pull is absent in every fetch), so the B/C reads need mapping by time, and grading needs the box-score join (data/state/box, keyed by pid and date). Neither mapping is built yet. Registration is in place; the test is queued.
  Current NBA auto-scorer (AH3 entry 2026-11-13, solo + late, forward 15 graded 10-5 +3.37u, CLV -2.5%) is below the bar (n 150 needed); no READY FOR SHARP.
  **Verdict: nothing tested, no candidate for the Sharp.**
  Next: (1) build B/C read mapping and box grading for BB1a/BB1b, script to research/code/run9/; (2) keep AH forward scoring nightly.

## 2026-11-13, AH3 (auto; Solo + late (solo Pinnacle, last 90 min))
Filter: MOVES where others < 1 pt AND window is 90->45 or 45->20. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 103 graded 103 62-41 +11.92u ROI +11.6% CLV_pin -3.1% (n 60)
Discovery FAIR (ev_pin>=0): n 14 graded 14 11-3 +6.80u ROI +48.6% CLV_pin +0.2% (n 10)
Forward (>=2026-11-10, 2 nights): n 15 graded 15 10-5 +3.37u ROI +22.4% CLV_pin -2.5% (n 7)
Forward FAIR: n 1 graded 1 1-0 +0.77u ROI +76.9% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

Share of Pinnacle lines that moved 2+ pts per read window: 11 AM -> 90 min (about 7 h): 544 of 2,334 (23%), 3.3% per line-hour, 199 moved 4+ | 90 -> 45 min: 155 of 3,082 (5.0%), 6.1% per line-hour | 45 -> 20 min: 90 of 3,136 (2.9%), 8.6% per line-hour.
By minutes before tip (window end): 25-50 min 6.2%/h; last 25 min 8.7%/h; 80-120 min about 11%/h (n 78). Rate rises toward tip: about 3%/h in the morning, 6%/h from 90 to 45, 9%/h in the last 45.
By market per line-hour: points 8.1%, rebounds 7.7%, assists 6.7%, threes 4.9% (threes move least).
Reads only bracket a move, so the exact minute is unknown; there is no time of day when Pinnacle moves and then stops. It moves all day, and fastest close to tip. Clock-time buckets are confounded by tip time and not used.
Verdict: no sweet spot to aim one check at. Because Hard Rock follows in 20-30 minutes, catching a move needs a check within about 25 minutes of it, so cover the day evenly and tighten toward tip. Tonight (2026-11-12): 24 Pinnacle moves of 2+ pts, 0 bettable when seen, 8 would have been fair at Hard Rock's earlier price, most in the 11 AM -> 90 min window.
Change shipped: reads.extra.mins now 240, 180, 135, 75, 60, 30 (new: 3 PM, 4 PM, 4:45 PM for a 7 PM game), never before the morning read. About +24 credits a game, only from credits the planned reads do not need.

## 2026-11-12, Run 12 (CEO; Matt: scan other Hard Rock markets). One snapshot at 3:22 PM ET, 4 games (DET@WAS, TOR@PHI, DAL@MIN, CHA@PHX), 83 credits. Files: research/market_probe/ (raw + summary.txt); code research/market_probe.py (workflow nba-market-probe, one-time).
Hard Rock posts 21 player markets (we use 4): points, rebounds, assists, threes + points+rebounds+assists, points+rebounds, points+assists, rebounds+assists, steals, blocks, steals+blocks, double-double, triple-double, first basket, q1 points/assists/rebounds, and alternate ladders for points, rebounds, assists, threes.
Other books and Pinnacle: Pinnacle prices only points, rebounds, assists, threes, and points+rebounds+assists. Combos (P+R, P+A, R+A): 6-7 other books, no Pinnacle. Steals 4, blocks 3-5, steals+blocks 1-2, q1 markets 0-1: almost nothing to compare against. Double-double 6, first basket 4, triple-double 6, no Pinnacle.
Hard Rock margin (avg over/under hold) vs the other books: points 6.9% vs 7.8% | rebounds 6.6% vs 7.1% | assists 6.3% vs 6.9% | threes 6.4% vs 6.8% | PRA 6.9% vs 7.7% | P+R 6.9% vs 11.8% | P+A 6.8% vs 13.6% | R+A 6.6% vs 9.8% | steals 8.3% vs 8.8% | blocks 8.3% vs 9.7%.
Verdict: Hard Rock is not loose anywhere in this snapshot: its margin is at or below the other books on every market with a comparison, including the combos. No stale-price edge visible. Where Hard Rock IS thicker (steals, blocks, q1: 8.3-8.6%) there is no Pinnacle or only 0-5 books to judge against, so we could not tell a mistake from a fair price. One snapshot, so a single night cannot rule markets out.
Next: (1) a no-model consistency test on stored combo prices: Hard Rock P+R+A vs the sum of Pinnacle's points, rebounds and assists medians (needs the combo snapshot saved nightly, about 5 credits a game); (2) steals and blocks: nightly snapshot, judge against the 4-5 books that post them.

## 2026-11-12, Run 11 (CEO; Matt: test the top-5 ideas that need no new data). Code: research/code/run11/moves_thr.py. 18 nights.
T1a 3-pointers / all markets on a smaller Pinnacle move, FAIR (Hard Rock >= Pinnacle fair): move >= 2.0 pts 58 bets 38-20 +16.25u 3.22/night CLV -0.19%; >= 1.0: 61, 38-23; >= 0.5: 61, 40-21. Threes FAIR 12-0 (2 pts) / 14-1 (0.5 pt), CLV +1.2% (n 8-11). Without the fair check threes: 147-295 bets, ROI about 0, CLV -4.3..-4.8%.
  Verdict: the move size is NOT what limits volume; the fair-price check is. A looser trigger adds 3 bets in 18 nights. Closed.
T1b no move, Hard Rock X%+ over Pinnacle (B/C/D): threes >= 0%: 45, 26-19 +10.07u, 2.5/night, CLV -0.03% (beat 81%); >= 1%: 17, 10-7, CLV +0.93%; >= 2%: 11, 7-4, CLV +2.69% (7/7). Points/rebounds/assists: CLV negative at every bar.
  Verdict: threes >= 1% is a small lead (about 1 a night). Forward-track, do not go live on n 17.
T2 HOW FAST HARD ROCK FOLLOWS a 2+ pt Pinnacle move (state of Hard Rock's price when our next read saw the move):
  reads <= 30 min apart: 65 moves, Hard Rock already followed 52%, unchanged 40%, still fair-or-better 15%
  31-50 min: 102 moves, followed 76%, still fair 11% | 51-120 min: 34, followed 76%, fair 8% | over 2 h: 498, followed 82%, fair 6%
  Upper bound for faster reads = the same bets at Hard Rock's price from BEFORE the move: 333 bets, 177-156 +20.13u ROI +6.0%, 18.5/night, CLV +3.30%, beat close 91% (n 306). The rule today gets 58 of them (3.2/night).
  Missed today: 280 bets (15.6/night) 142-138 +3.32u, CLV +3.58%.
  Verdict: LEAD, the biggest so far. Hard Rock follows Pinnacle in roughly 20-30 minutes; our reads are 25-45+ minutes apart, so about 5 of 6 moves are gone when we look. The edge is speed, not a new filter. Caveats: upper bound (assumes every move is seen before Hard Rock reacts; some reactions are near-instant); CLV at the old price is partly by construction; ROI +6% on 333 has a wide interval.
Next: forward trial of tighter reads in the last 90 minutes (every 15 min), measure the real catch rate and CLV. Needs engine work (reads are fixed A/B/C/D) and about +100 credits a night.

## 2026-11-12, Run 10 (CEO; Matt picked idea #2 of the 100: LINE disagreements, Hard Rock main line != Pinnacle main line)
Code: research/code/run10/line_disagree.py, line_convert.py. 18 nights, reads B/C/D, one bet per player/market/night, Hard Rock -200..+200, bet toward Pinnacle (Pinnacle higher = over, lower = under).
Volume: 1,028 graded disagreements, 60.5 a night. Bet blind: 546-482 -68.07u ROI -6.6%. Hard Rock's line moved our way by the close 11%, against 1%.
No-model lower bound (Pinnacle's chance at ITS line x Hard Rock price): 1 of 1,028 >= 0%.
Converted (Pinnacle chance carried to Hard Rock's line; Normal(mu, k sqrt(mu)), k fitted per market from book-vs-book line pairs, rmse 0.022-0.026; calibration said .483/.522/.566 -> hit .488/.540/.575):
ev >= +2%: 10 bets in 18 nights, 5-5 -0.52u. ev >= +4%: 7, 3-4. ev < -2%: 997 of 1,028.
Verdict: NO CANDIDATE. When Hard Rock's line differs it has already re-juiced the price (same finding as Run 4 F8, now on 18 nights). A different line is not a stale line. No volume here. Do not re-test on main lines.
Note: the side toward Pinnacle hit 1-2 pts more often than the converted chance across ~700 bets, far short of the ~7% price handicap.

## 2026-11-12, CLV2 (CEO; closing-line value of the Lab track pin_judge = Hard Rock 2%+ over Pinnacle fair, no move needed)
Matt asked to put a "2%+ edge" bar in the Lab: it is already there (pin_judge, since 2026-10-28). Scored it against the close from stored reads.
pin_judge 55 graded: 30-25 +6.71u, 4.2 a night. CLV measured 27 (D-read flags have no later read yet): mean -1.05%, beat close 55%.
By market (n, W-L, CLV n / mean): threes 10 7-3 +2.69% (7/7 beat) | assists 9 4-5 -0.40% | points 17 8-9 -1.13% | rebounds 19 11-8 -4.26% (2/9 beat).
Edge size: pin_ev >= 3%: 26, 16-10, CLV -2.93% (n 8). 2-3%: 29, 14-15, CLV -0.25% (n 19). A bigger gap to Pinnacle does NOT hold to the close: Pinnacle tends to come back toward Hard Rock.
Entry edge of the live Record picks: mean +1.60%, median +1.01% (n 55); 27 under 1%.
Verdict: raising the live bar to 2% is not supported. Only threes beat the close in both the Record (+1.15%, n 8) and pin_judge (+2.69%, n 7). Tiny samples.
Next (volume, Matt 2026-11-12 "we need more picks a night"): (1) NOT the NHL Gap + Guard port: already closed twice (Oct 28 and Run 9, 2026-11-10: about 2 sides in 15 nights; Hard Rock NBA is priced too tight to the other books). Do not re-test. (2) H: threes-only variants of pin_solo and pin_judge; (3) the late closing read (reads.close, live today) will give D-read flags a close; (4) new NBA markets are the open volume route (needs credits: CEO/Matt).

## 2026-11-12, CLV1 (CEO; closing-line value of the live Record, stored reads only)
Code: research/code/clv/clv_record.py. Close = last stored read of the game after the pick was first shown (usually D, 20 min); close_fair = Pinnacle no-vig on the same line; CLV = close_fair x decimal(posted price) - 1.
Record singles 58: 37-21 +14.27u. Measured 46: mean CLV +0.01%, median +0.67%, beat close 74% (one -12.6% outlier).
By market (measured n, mean CLV): points 17 +0.80% | threes 8 +1.15% | rebounds 13 -1.33% | assists 8 -0.64%.
Unmeasured 12: picks first shown on the last read (window 45->20: 10 picks, 7-3) have no later read.
Hard Rock on the same line at the last read (42): moved our way 12, same 28, moved against 2.
Verdict: the +14u is running well ahead of the price edge (about zero vs the close so far; NHL shots measure +4.7%, n 42). Small sample; watch rebounds and assists. No rule change.
Next: a late read (about 8-10 min before tip) for games holding a pick, so the 45->20 picks get a close too (needs the 2 extra keys Matt is adding).

## 2026-11-11, AH1 (auto; Large unders (4+ pt move, under side))

## 2026-11-12, AH2 (auto; Late + large (last 90 min, move 3+ pts))
Filter: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 134 graded 134 80-54 +14.18u ROI +10.6% CLV_pin -3.5% (n 87)
Discovery FAIR (ev_pin>=0): n 24 graded 24 16-8 +6.61u ROI +27.5% CLV_pin -0.2% (n 14)
Forward (>=2026-11-10, 2 nights): n 22 graded 22 14-8 +3.77u ROI +17.1% CLV_pin -2.7% (n 16)
Forward FAIR: n 2 graded 2 1-1 -0.23u ROI -11.5% CLV_pin +1.2% (n 1)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating


Filter: MOVES where Pinnacle move >= 4 pts AND side = under. MOVES population (Pinnacle >= 2 pt move, HR on line, -200..+200, 1/player/market/night).
Discovery (<2026-11-10, 15 nights): n 143 graded 139 72-67 -6.74u ROI -4.8% CLV_pin -3.0% (n 127)
Discovery FAIR (ev_pin>=0): n 27 graded 27 15-12 +1.17u ROI +4.3% CLV_pin +0.0% (n 23)
Forward (>=2026-11-10, 1 nights): n 9 graded 9 4-5 -1.64u ROI -18.3% CLV_pin -2.7% (n 9)
Forward FAIR: n 2 graded 2 0-2 -2.00u ROI -100.0% CLV_pin -2.7% (n 2)
Pass bar: n>=150 graded fwd, ROI>0, CI>0, CLV>0. Status: FORWARD - accumulating

﻿# LOG.md (NBA research, newest first)

## 2026-11-10, Run 9 (Researcher; owner: re-test NHL's live Gap + Guard on NBA with all stored data)
Code: research/code/run9_nhl_port.py. DISCOVERY ONLY (15 nights Oct 25 - Nov 9, no Nov 3, all already seen). Port of NHL v3.5:
gap EV vs median de-vigged fair of >= 4 books incl. Pinnacle (hold 0-15%) >= +3%, Pinnacle-fair EV >= 0, price -200 or better;
guard = 0.8 fair + 0.2 NBA model (shadow model_p, offset 0) final EV >= +2% and model >= break-even; picks at B/C only, first passing
read, 1 side per player per night. CLV = Pinnacle fair at the last read.
- Sides checked: 21,774 (all reads), 11,376 at B/C. Clearing at B/C: NHL bar 2, 2% 2, 1% 4, 0% (+Pinnacle) 8, 0% gap-only 13.
  Full NHL rule (gap + guard): 2 picks, 1-1 +0.10u, both Nov 2 (Daniels U5.5 ast +110 at a +17.5% gap = one bad/stale quote; McCollum
  U3.5 ast +120). 0% + Pinnacle: 8 picks 3-5 -2.11u, CLV -0.1% (n 5). 0% gap-only: 12 picks 5-7 -1.81u, CLV -1.4% (n 9).
  Late nights (Nov 4-9): NHL bar 0 picks; 0% bar 2 picks 1-1.
- Hard Rock median gap per night: -6.1% to -6.3% every night; early -6.2% (n 11,797), late -6.2% (n 9,977). By market: pts -6.5%, reb
  -6.2%, ast/3pm -6.1%; overs -6.8%, unders -5.6%; every read -6.2/-6.3%. Share of sides at gap >= 0: 0.16% early, 0.06% late. The
  ~6% hold has NOT narrowed.
- Pinnacle 2+ pt moves (614; 548 with a later read): median share of the eventual move done at first sight 100%; mean drift after
  -0.11 pts. Held 466 (241-214 -9.67u, CLV -4.1%), reversed 1+ pt 47 (26-20 +2.15u), ran on 1+ pt 35 (16-18 -5.58u). It is a one-time
  jump; drift direction does not predict results. In the FAIR subset, held 34 bets 23-10 +12.33u, CLV +1.1%.
- Record overlap (66 pin_solo picks, 40-25 +12.29u): at their own read the median gap vs market is -4.6% (max +1.3%; 0 at >= 3%,
  2 at >= 0%). The NHL rule picks 0 of them; the 0% bar shares 2.
- Verdict: NO CANDIDATE. NHL's Gap + Guard has nothing to bet on NBA at Hard Rock: ~2 sides in 15 nights, same as Oct 28. The NBA
  Record's edge comes from Pinnacle's new fair price after a move, not from Hard Rock beating the market.
- Next 3: (1) DraftKings as the priced book under the same gap test (rule now allows HR or DK); (2) gap vs Pinnacle-only fair on the
  held-move subset forward; (3) flag single-book stale quotes like Daniels Nov 2 as a data check, not an edge.
## 2026-11-09 night, Run 8 (Researcher; Matt: line moves and book moves for NBA like NHL)
Code: research/code/run8_moves.py (M1-M7, re-run any day; splits discovery / forward at 2026-11-10). DISCOVERY ONLY: 14 nights with
moves (Oct 26 - Nov 9, no Nov 3), all already seen through the Record. Nothing here can pass; forward counts from 2026-11-10.
Populations: MOVES = every Pinnacle 2+ pt move, Hard Rock on the line, bet at Hard Rock: 614 bets, 316-260, +7.65u (+1.3%, 90% CI
-6..+8%). FAIR = Hard Rock at or better than Pinnacle's new fair (the live gate): 53 bets, 36-15, +19.68u (+38.6%, CI +18..+60%).
Record (live picks as shown): 66 picks, 40-24, +13.29u. The fair-price gate is the whole edge: moves without it are break-even.
- M1 CLV (close = the 20-min read; 9 Record picks made at that read have no later price). Record: n 57, mean CLV vs Pinnacle's close
  -0.8%, median +0.1%, 54% above 0. CLV > 0 picks 19-11 +7.35u; CLV <= 0 picks 15-10 +2.80u. Vs Hard Rock's own close: Hard Rock closed
  shorter on 13 (9-4 +4.66u), same price on 37 (21-14 +5.65u), longer on 3, line gone on 4. Plain words: the Record wins but is NOT
  beating the close on average; on NHL the lead idea runs CLV +3.4%. That is the weak spot to watch. All MOVES: CLV -4.4% (7% above 0).
- M2 Hard Rock lag. Hard Rock re-priced with Pinnacle on 484 of 614 moves (79%), stale on 109 (18%). Stale: 56-45 +3.37u (+3.3%, CI
  -11..+19%); followed: 251-205 +6.20u (+1.4%). In FAIR: stale 11-3 +7.02u (n 15), followed 22-10 +11.80u (n 33). M2b (other books
  move 2+ pts, Hard Rock unchanged): 32 bets, 15-14 +0.16u, CLV -5.5%. No lag edge by itself; same answer as R3.
- M3 Consensus vs Pinnacle-only. MOVES: solo 112-90 +7.73u (+3.8%) vs consensus 204-170 -0.09u. FAIR: solo 18-7 +10.68u vs consensus
  18-8 +9.00u. Record: solo 24-16 +6.80u vs consensus 16-8 +6.49u. No difference. By books following 1+ pt (MOVES): 0-1 books 45-49
  -10.82u, 2-4 books 121-80 +25.20u (+12.5%, CI +2..+23%), 5+ books 150-131 -6.73u. A middle-band bump with no story: likely luck.
- M4 Move size. Record: 2-3 pts 7-8 -2.74u (n 15), 3-4 pts 13-6 +7.32u (n 19), 4+ pts 20-10 +8.71u (n 30). FAIR: 2-3 pts 3-2 (n 5),
  3-4 11-3, 4+ 22-10. All MOVES: flat (+2.8% / +3.0% / -1.3%). The Record's 2-3 band is the only losing band, on 15 bets; the big
  population does not back "small moves are worse" and the FAIR 2-3 group is 5 bets. Lead, not a finding. Keep the Sharp's watch.
- M5 Timing. MOVES: 11 AM -> 90 min 224-194 -4.08u (-1.0%); last 90 min 92-66 +11.73u (+7.4%, CI -4..+19%); 45 -> 20 alone 34-21
  +8.40u (n 55). FAIR: morning 21-9 +11.84u, 90->45 8-4, 45->20 7-2. Record: 23-13 / 11-8 / 6-3. Late moves look a bit better on all
  moves, but with the fair gate every window wins. 74% of moves come from the long 11 AM window.
- M6 Reverse move at the next read (Pinnacle comes back 1+ pt). Record: reversed 6-2 +3.73u (n 8), held 28-16 +9.42u (n 46), ran on
  0-2. MOVES: reversed 19-14 +2.40u (n 33), held 246-205 +3.92u, ran on 12-15 -5.85u. A reversal is NOT a pull signal so far.
  Side note: the 7 picks the page pulled ("Hard Rock took the line down") went 2-5 -3.67u vs 38-19 +16.96u not pulled. 7 bets.
- M7 Side. MOVES: unders 188-143 +14.67u (+4.4%), overs 128-117 -7.02u (-2.9%). FAIR: overs 10-1 +9.93u (n 11), unders 26-14 +9.75u
  (n 40). Record: overs 13-6 +7.42u, unders 27-18 +5.87u. 77% of FAIR picks are unders; both sides win. No asymmetry to act on.
- Count: 7 ideas x 3 populations, ~60 groups looked at on nights already seen. Expect ~3-6 "significant" by luck.
- Verdict: NO CANDIDATE FOR SHARP. Nothing to change live. Most useful fact: the live rule's edge is the fair-price gate, not the move's
  size, timing, side or how many books followed; and its CLV vs the 20-min Pinnacle price is ~0, not positive.
- Missing data: (1) no true close (last read is ~20 min before tip; 9 of 66 picks have no later price); (2) no historical NBA prop
  odds (paid, Matt only); (3) reads are 20-45 min apart (11 AM -> 90 min is hours), so "which book moves first" can only be seen as
  who had moved by the next read; (4) no A read on Oct 25, Nov 1-2; no Nov 3.
- Builder request (not made; outside research/): see the report to the CEO. (a) a daily step that runs run8_moves.py after grading and
  saves the output under research/fwd/; (b) an optional closing read ~2 min before tip for games with a shown pick (costs credits:
  CEO / Matt decide).
- Next 3: (1) re-run run8 weekly; first forward read at ~60 forward Record picks; (2) use each book's `last_update` stamp inside a read
  to order who moved first (free, already stored); (3) M1 by pick state (early / clear / starters) once n allows.

## 2026-10-29 ~8:10 AM, Run 7 (CEO as Researcher; Matt: fewer picks a day by a calculated method, no hard limits)
Code: research/code/run7_reduce.py; the 74 scored bets: research/run7_population.json. Discovery only (Oct 25-28), nothing can pass.
- Population: every Pinnacle 2+ pt move at B/C/D passing the v2.1 base, before the v2.2 gap gate: 74 bets, 44-30, +7.53u. Live-rule
  subset (gap >= 2 pts): 40 bets, 27-13, +10.80u. By night (all / live): Oct 26 26 / 11, Oct 27 3 / 2, Oct 28 45 / 27.
- Only one score separated winners from the rest: **S1, Hard Rock's price is at or better than Pinnacle's NEW fair price (EV vs
  Pinnacle >= 0%)**. All 74: kept 16 bets 12-4 +7.12u (+44.5%), cut 58 bets 32-26 +0.41u (+0.7%), random-cut placebo p = 0.05.
  Live subset: kept 16 12-4, cut 24 15-9 +3.68u (+15.3%), placebo p = 0.16. Kept by night: Oct 26 2 of 26, Oct 27 1 of 3, Oct 28
  13 of 45 (9-4). So a quiet night leaves 1-2 picks and a busy one ~13. The edge threshold is not a smooth gradient (>= -1%: +30.9%,
  >= 0%: +44.5%, >= +1%: +35.6% on 10 bets), and the picks it cuts still made money, so on units alone cutting costs ~3.7u of
  discovery profit; the case for it is per-pick quality and theory, not units.
- S2 (Pinnacle's new fair minus Hard Rock's break-even minus 1.5 pts of noise > 0): keeps NOTHING. In plain words: Pinnacle's POSTED
  price carries its own margin, so beating it by 2 pts (the v2.2 gate) lands near its FAIR number, not past it. Of the 40 live-rule
  bets, 16 are at or better than fair (S1) and 24 are 0-3 pts under it (all 40 within 3 pts). Those 24 win only if Pinnacle's move keeps
  running (the book catching up to news), not because the price is a bargain. S2 keeps none because it asks for 1.5 pts of cushion
  past fair. (First version of this line said 'almost every live pick'; that fit the 74-bet population, not the 40 live-rule bets.)
- No selection power: S3 (move vs others) cut groups did as well or better; S4/S4b (cell track record) and S7 (composite) came out
  INVERSE (the picks they drop did better): noise at this n; S5 overlap discount cut nothing in the live subset (no pile-ups big
  enough); S6 model (cut model 5+ pts below Pinnacle) kept 23 bets 16-7 +31.5% vs cut 17 bets 11-6 +20.9% (placebo p 0.35): a lead
  at best, same as the earlier look at 43 bets.
- Caveat in one line: 11 rules x 2 populations = ~22 looks at 4 nights; one at p = 0.05 is what chance alone gives. 13 of the 16 kept
  bets are from one night. Treat S1 as the one lead worth a forward test, not as a finding.
- Verdict: NO CANDIDATE FOR SHARP. Nothing to change live. Forward test needs no code: the shadow `solo` rows already carry
  `ev_vs_pin` for every move, so F9 scores itself from Oct 29 on.
- Next 3: (1) F9 forward (below); (2) after ~60 live bets, check whether S1 >= 0 picks beat the rest on CLV (Pinnacle's D-read fair
  vs the frozen price), which tests "still +EV after the move stopped" directly; (3) separate quiet nights from busy ones: does the
  hit rate fall on nights with 20+ picks (more moves on thin news)? A calculated version of "bad nights" without a cap.

## 2026-10-28 ~10:55 AM, Run 5 (CEO; Matt: Pinnacle as judge on alt lines)
- Pinnacle posts NO alt lines, so each HR alt rung was judged against Pinnacle's main line converted with our stat distributions (an
  estimate). One snapshot, 3 games (Oct 26 alt probe). HR alt overs -200..+200: n 102, median -10.8%, 5 >= +3% (all points), graded
  42-60 -16.9u. HR overs on Pinnacle's exact line: median -7.0%, 0 >= +3%. All 35 alt rungs >= +3% vs converted Pinnacle: 24-11 but
  -3.8u (mostly -200 to -550 favorites, outside Matt's -200 limit; low points rungs are where the conversion is least reliable).
  Verdict: no case for alt lines. Testing more needs nightly alt pulls (+4 credits a game per read), not in the November budget.

## 2026-10-28 ~10:45 AM, Run 4 (CEO)
- F8 (bet toward other books' line move when HR keeps its line): 19-31, -14.6u on 50 in discovery. Price check agrees: HR's price at its
  old line was already ~5.5% worse than the fair price at that line (HR re-juices instead of moving the line). F8b fade: 31-19, +6.5u,
  post-hoc. Today's runs tried ~20 slices on 3 nights; expect 1-2 to look good by chance. Forward nights decide.

## 2026-10-28 ~10:30 AM, Run 3 (CEO)
- Pinnacle moved >= 2 pts between reads 46 times in 3 nights; 16 of those the other books didn't follow (median < 1 pt). Betting the
  side Pinnacle moved toward, at Hard Rock: 11-5, +4.45u. 16 bets = could easily be luck (11-5 vs ~50% is p ~0.1). Registered F7 forward.

## 2026-10-28 ~10:20 AM, Run 2 (CEO; Matt: find it by comparing books before any model)
- Pinnacle alone: 6 distinct sides >= +2% in 3 nights (only 1 >= +3%, Reaves U23.5 pts -120, lost), all unders, graded 5-1.
  Against the 8-9 book median the same sides were -0.6% to -4.4%: Pinnacle was the outlier, not Hard Rock.
- Each book alone as the judge: <= 0.9% of sides clear +3%, every book's median -6.1 to -6.5%. No single book is a better judge.
- Pinnacle moves, Hard Rock doesn't: 9 of 1,360 read pairs; 1 cleared +2% (Collins U15.5, W).
Verdict: book comparison finds nothing bettable yet; F2b and F6 tracked forward. Code: research/code/run2_books.py.

## 2026-10-28 ~10:30 AM, Run 1 (CEO as Researcher, set up the role)
Matt: 0 picks in 2+ full nights, "figure it out". Data: shadow log Oct 25-27 (3,318 sides with >= 4 books on Hard Rock's line).
- R1: Hard Rock sits a steady ~6% below the market on every market, read, band and side. Best side +2.9% (bar +3%). Zero
  qualifying. Threes are not softer (median -5.8%).
- R2: vs Pinnacle alone, 2 points sides cleared +3% in 3 nights (median still -6.2%).
- R3: Hard Rock re-prices with the market (1 stale event in 2,198 pairs): no "slow book" edge at 20-45 min spacing.
Verdict: the main-line Gap + Guard rule has nothing to bet at Hard Rock NBA. Not a bug: Hard Rock's NBA props are priced at
market with ~6-7% hold. Next: F1 model disagreement, F2 Pinnacle-only, F3 injury-news reaction (all forward from tonight).
Blocker for anything faster than weeks: no historical NBA prop prices (paid; Matt's call).

