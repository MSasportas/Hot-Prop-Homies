# Project Edge, NHL Sharp cycle 1: results (2026-12-24)

## Bottom line
No new rule survives. 300 pre-declared cells tested, 10 promoted on explore, 0 passed validation. Strategy cards: none. Two forward-watch leads, one measurement gap, one rule-review note.

## Tests run (multiple-testing count)
| Test family | Cells | Promoted (E ROI>=+2%, n>=150) | Passed |
|---|---|---|---|
| Feature screen (code/prereg_and_screen.py, screen_cells.csv) | 232 | 9 | 0 |
| Price bands (price_band_cells.csv) | 40 | 1 | 0 |
| Consensus review: log loss, EV buckets, Gap-step-1 pooled, stale-follow (consensus_review.py) | 28 | n/a | n/a |
| Total hypothesis cells | 300 | 10 | 0 |
Descriptive only (not tests): calibration of HR over fair (8 cells), record/flag review. Expect about 15 false positives at p<.05 across 300 cells; we saw 10 explore promotions and all failed out of sample, consistent with noise.

## Findings
1. Hard Rock first-read prices lose in every segment (flat, all bets): over -7% to -14%, under -1% to -10% on shots 1.5/2.5 and points. The mean loss tracks the hold; no price band, position, slot, rest, goalie, hold or lineup cell beat it out of sample.
2. Over tax is real: actual over rate sits below Hard Rock's proportional de-vig fair by 1.9pp (shots 1.5), 2.9pp (2.5), 4.7pp (3.5), points -0.3pp (SE 0.7/0.9/2.1/0.7, day-clustered). Engine offsets (1.79/1.58/1.70 and 0) are within about 1.5 SE of those. No change recommended; if DS wants to retune, 2.5 and 3.5 are the candidates and need their own named sample.
3. Consensus beats Hard Rock only slightly on log loss (E .6752 vs .6775; V .6767 vs .6769). Median consensus >= Pinnacle (.6795 vs .6800 E, .6778 vs .6785 V on pin rows). Argues against swapping the market anchor to Pinnacle alone.
4. Gap-step-1 alone (EV >= 3% vs consensus median at the first read, no guard, no model): E +8.0% (n344), V -4.8% (n300). With Pinnacle as anchor: E +8.5%, V -16.4%. Realized ROI in the EV<0 buckets matches claimed EV (calibrated); the raw gap signal does not hold up without the Guard. Supports keeping Guard and the model veto; do not loosen it.
5. Late-slot (>= 21:00 ET) shots 1.5 unders: E +3.7% (n684), V +3.7% (n510), LB90 -5.3%, no CLV edge. Lead only, 1 of 232 cells, so not credible alone. Forward watch, no bets.
6. Stale-follow: 21 events, unusable. Needs the forward log (about 300 events).

## Existing-rule review (record, 118 graded flags, 11.4u, ROI +9.7%, mean claimed final EV +5.6%, mean CLV +4.9% on 87 with a close)
| Cut | n | ROI | Note |
|---|---|---|---|
| Pull B | 87 | +22% | CLV +4.9% |
| Pull C | 31 | -25% | no CLV exists for C (no later read); hit 35%. Not significant (SE ~19%) but unmeasurable; fix by logging a final read |
| Shots under | 93 | +16% | |
| Shots over | 25 | -15% | CLV +6% though; small n |
| Line 1.5 / 2.5 / 3.5 | 70 / 43 / 5 | -3% / +28% / +38% | all CLV about +5%; 1.5 is the volume line and has not paid |
| Final EV bucket 3-5 / 5-8 / 8+ | 52 / 46 / 14 | +8% / +19% / +19% | monotone, claimed 4/6/11% |
| Points (record, 44 bets since 11-12) | 44 | +11% | within noise |
Economic read: CLV is positive across every cut, which is the best evidence the Gap rule finds real price gaps. ROI beyond that is variance (day-clustered 95% CI on the record headline is about -12% to +26%). Nothing here justifies a rule change; the pull C and 1.5-line questions go to DS for a named sample once the final-read log exists. The record file (as of 12-16) shows 178 singles at +11.67u; events log shows 118 shots flags, difference is the points track.

## Strategy cards
None survive. Watch cards (forward, paper only, no change to rules):
- W1 Late-slot shots 1.5 unders. Rule: puck >= 21:00 ET, line 1.5, under, price >= -200, first read. Pass: n>=150 forward, ROI>0, LB90>0, CLV >= baseline. Cost to run: zero (Lab log).
- W2 Pull-C CLV. Specify the final-read log (spec item 6), then compare B vs C flags on CLV over n>=100 each.

## Files
/mnt/project-files/research/project-edge/nhl-sharp/HYPOTHESES.md, PROSPECTIVE_LOGGING_SPEC.md, RESULTS.md, screen_cells.csv, price_band_cells.csv, consensus_ev_buckets.csv, code/common.py, code/prereg_and_screen.py, code/consensus_review.py, code/price_bands_and_record.py, code/calib_offset.py.
