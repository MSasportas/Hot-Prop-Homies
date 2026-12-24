# Project Edge, NHL Sharp cycle 1: hypotheses (2026-12-24)

Author: NHL Sharp. All numbers from the repo copy at 2026-12-24 (sports/nhl/data). Nothing here changes a rule. Rule changes still need the DS-named sample, Sharp decision and a 08-rule-log entry.

## What data we actually hold (limits every test below)
- Shadow log 2026-10-12..12-22: 16,667 Hard Rock two-way lines (shots 1.5/2.5/3.5, points 0.5/1.5), open and close price, result both sides, ctx (rest, b2b, position, TOI, home), and from 10-19 consensus fair (median, Pinnacle, books count), goalies own/opp name+status, stale_events. 188 voids dropped.
- NOT held at Hard Rock: moneyline, puck line, totals, team totals, periods, assists, goals (19 reads only), saves, alt rungs. Other-book h2h/spreads/totals sit in data/featured (no Hard Rock price, no results). Hard Rock lists these markets (state/market_menu.json) but nobody logs the prices. So every team-market hypothesis below is "needs logging" (spec in PROSPECTIVE_LOGGING_SPEC.md).
- Common pass bar (pre-declared, applied to every testable item): split by date, explore <= 2026-11-19, validation >= 2026-11-21, frozen before any run. Bet at Hard Rock first read of the day, price gate -200, flat 1u. Promote only if explore n>=150 and ROI>=+2%. PASS only if validation n>=150, ROI>0, day-clustered 90% lower bound >0, and CLV (close fair minus breakeven) no worse than that group's baseline. Forward tests: n>=150 graded, ROI>0, clustered LB90>0, CLV>0 (matches the existing HYPOTHESES.md bar).

## Ranked list (bookmaker lens: where could Hard Rock lag?)
Rank = my prior that Hard Rock's price is wrong x whether we can test it. Status: T = tested now, L = needs prospective logging.

| # | Hypothesis (rule) | Why Hard Rock might lag | Data / status |
|---|---|---|---|
| 1 | Goalie-confirmation lag on team markets: at the moment the opposing starter is confirmed as the backup, bet Hard Rock team total over / moneyline when the consensus has moved >= X cents and Hard Rock has not. | Regional books reprice sides off a feed on a delay; confirmation is a discrete news event (goalie.json status flips). | L. Need Hard Rock h2h/total/team total every 5 min around confirmation + goalie status change timestamps (we have the status side). |
| 2 | Backup-goalie game, points over (opp goalie < 35% of team starts, expanding share, no look-ahead). | Props priced from skater form, not the opposing goalie. | T. Points-over never promoted. The one promoted cell was points UNDER vs a backup goalie: E +5.3% (n212), V -5.2% (n845). Failed. |
| 3 | Stale-follow: when consensus fair moves >= 3pp and Hard Rock price is unchanged, bet the consensus direction at the Hard Rock price. | Slow repricing on low-liquidity props. | T, but only 21 stale events exist (n 10/11). Underpowered. Forward log already there (stale_events); needs ~300 events. |
| 4 | Alt-ladder skew: Hard Rock alt shots rungs priced off a single mean with fixed ladder slope; bet the rung whose implied P differs from consensus main-line-implied negative-binomial by >= 4pp. | Alt ladders are formula-priced, weaker QC than mains. | L. We never stored alt rungs (R4 used one snapshot). Spec: log full ladder. |
| 5 | Period markets vs full game: Hard Rock P1 total / P1 moneyline vs its own full-game total and h2h (coherence: P1 goals ~ 0.31 of total). | Derivative markets made by rule of thumb. | L. |
| 6 | Team total vs (game total, moneyline) coherence: solve implied team goals from total + h2h, compare to the posted team total; bet the incoherent side when gap >= 0.25 goals. | Team totals are secondary products, less sharply managed. | L. |
| 7 | Alt puck line ladder vs Skellam implied by Hard Rock's own h2h + total. | Alt spreads priced from a generic curve; empty-net goals make +1.5/-1.5 tails mispriced. | L. |
| 8 | Saves line vs goalie confirmation: Hard Rock saves lines posted before the starter is confirmed; bet when the line did not move after a backup replaced the expected starter. | Same event-lag logic as #1, on a prop. | L (saves lines not logged since 2026-10-28). |
| 9 | Assists props: Hard Rock shades popular overs (stars), unders on 0.5 assists fairly priced. | Public likes overs; shading shows in a gap versus consensus. | L (assists not logged). |
| 10 | Late-slot unders (>= 21:00 ET puck, shots 1.5 under). | West-coast games priced from the A-read hours earlier; fewer sharp eyes. | T. Lead only: E +3.7% (n684), V +3.7% (n510), LB90 -5.3%, CLV no better than baseline. Not passed. Forward watch only. |
| 11 | Favourite-longshot on player props by price band. | Classic shading of plus-money overs. | T (40 cells). 0 pass. |
| 12 | Position (D vs F) mispricing, shots and points. | D props priced off a thin history. | T (in screen). 0 pass. |
| 13 | Opp on B2B and not team (points over, shots over); rest advantage. | Fatigue under-weighted. | T (in screen). 0 pass. B2B was already failed by Researcher; included for points. |
| 14 | Matinee / weekend / light-slate attention effects (fewer sharp eyes on Mon-Tue, heavy Saturday cards). | Staffing/attention. | T (in screen). 0 pass. |
| 15 | Hard Rock hold level as a quality flag (hi-hold = thin market). | High hold = book uncertain. | T (in screen). 0 pass. Hi-hold shots 1.5 unders promoted, V -7.3%. |
| 16 | Lineup state at open (in vs unknown) and goalie change open-to-close. | Early lines unconfirmed. | T (in screen). 0 pass. |
| 17 | TOI up/down vs season (role change not in the line). | Lines lag role changes. | T (in screen). 0 pass. |
| 18 | Over-side tax: Hard Rock proportional de-vig overstates over probability. | Hard Rock puts extra margin on the over. | T descriptive. Real: actual over rate 1.9pp (1.5), 2.9pp (2.5), 4.7pp (3.5) below de-vigged fair, SE 0.7/0.9/2.1; points -0.3pp +- 0.7. Engine offsets 1.79/1.58/1.70 and 0 are within 1.5 SE. No change. |
| 19 | Pinnacle versus median consensus as the better fair. | Pinnacle sharper. | T. Log loss HR .6775 / cons .6752 / pin .6800 (E); .6769/.6767/.6785 (V, pin rows). Consensus median >= Pinnacle. No evidence for swapping. |
| 20 | Holiday / schedule density (break Dec 24-26, 3-in-4, first game back). | Books underweight density in props. | L (data ends 12-22; flag games_in_last_4_days now, test after the break). |

## Per-hypothesis test design (testable ones, pre-declared)
- Screen (#2, 10, 12-17): 29 feature masks x {pts0.5, sog1.5, sog2.5, sog3.5} x {over, under} = 232 cells. Masks listed in code/prereg_and_screen.py header. Opp/own backup uses an expanding starter share with >= 10 team games prior (no look-ahead).
- Price bands (#11): 5 bands x 8 groups = 40 cells, bands fixed in docstring before run.
- Consensus review (#18-19 and rule review of Gap step 1): 28 comparisons.
