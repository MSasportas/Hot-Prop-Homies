# Project Edge, NHL Sharp cycle 2: pre-registered test specs (2026-12-27)

Author: NHL Sharp. Written BEFORE any outcome in the tested windows was read. No repo file edited, no rule changed. Code: cycle2/code/ (read-only on repo data).

## Standard (unchanged from cycle 1)
Hard Rock posted price (first read of the day, gate -200), flat 1u, night-clustered SE, BH q<0.10 over the registry. K carried forward = 976 (fallback 1,083); cycle-2 NHL Sharp tests below are charged on top: 24 + 12 + 1 + 2 = 39 -> K = 1,015 (1,122). Dropping a cell after seeing a result is not allowed; cells below the pre-declared min n are dropped by rule before any outcome column is touched.
Windows: Explore E <= 2026-11-19. Validation V 2026-11-21..2026-12-22 (seen by team, pseudo-holdout, never counts as validation). Clean holdout H = 2026-12-25 onward; NOT read in this cycle for any bet test (only n counts).
Reality check on BH: with K~1,015, rank-1 BH needs p <= 0.1/1015 ~ 1e-4 (z ~ 3.7, ROI ~ +20% at n=300). E+V alone cannot realistically clear it; E/V is a screen, and any lead goes to a forward holdout spec. Do not read a "pass" on E/V as validated.

## Ranked specs
| Rank | ID | Hypothesis | Data now | Verdict |
|---|---|---|---|---|
| 1 | NHL-20 | Schedule density (3-in-4) mispriced in player props | Yes: shadow 10-12..12-22 + schedule.json | RUN (T1, T2) |
| 2 | NHL-21 (new) | HR main puck line (+/-1.5) incoherent with HR h2h + total (Skellam) | Yes: HR h2h/spreads/totals at A/B/C reads in data/featured since 11-03; team goals in state/stats | RUN only if n gate passes (T3) |
| 3 | NHL-6 | Team total vs (total, h2h) coherence | HR team totals exist only 12-26 on (PR 76 log, 11 graded games + 7 pending); all of it is clean holdout | FORWARD spec, no run (L1) |
| 4 | W1/W2/X6 | Watches | counts only | STATUS below |
| 5 | NHL-1,3,4,5,7,8,9 | event/ladder/period | not stored | LOGGING specs |

## T1/T2: NHL-20 schedule density (RUN)
Flags (from state/schedule.json game dates, no outcomes): d3(team) = team played >= 2 games in the 3 calendar days before today (3rd game in 4 nights); d3(opp) likewise for the opponent.
Masks: M1 d3(team); M2 d3(opp); M3 d3(team) and not d3(opp). Markets: shots 1.5, 2.5, 3.5, points 0.5. Sides: over, under. Bet = first-read HR price, gate -200.
- T1 (24 cells = 3 masks x 4 markets x 2 sides): promote on E if n>=150 and ROI>=+2%. PASS V only if n>=150, ROI>0, day-clustered LB90>0, CLV (close fair minus breakeven) >= that market/side baseline; plus BH on V one-sided p over K.
- T2 (12 cells = 3 masks x 4 markets): mechanism, no price: mean(over outcome - HR proportional de-vig fair over) in mask vs outside, day-clustered z. Reported for E and V; needs same sign and |z|>=2 in both to count as a lead. Never a bet rule on its own.
- Cells with n<150 in E dropped by rule before outcomes read (still counted in K).
- H plan (not read): first game after the Dec 24-26 break (team_rest_days >= 3, slate >= 12-26) vs controls. Each judged once at n>=150 bets per cell. Registered only.

## T3: NHL-21 main puck line vs HR h2h + total (RUN only if gate passes)
Why: the cycle-1 HYPOTHESES said the Skellam coherence test (NHL-7) needed alt ladders; the MAIN +/-1.5 line, h2h and total are all stored (featured, HR first snapshot per game) and games have final goals (state/stats team rows). New hypothesis, not a cycle-1 repeat.
Model (frozen, no fitting to outcomes): proportional de-vig HR total and h2h; solve independent-Poisson goal means (lh, la) with lh+la = mean implied by total fair over at its posted point (Poisson total tail), and P(home wins) = P(h>a) + 0.5 P(h=a) = h2h fair. Implied P(cover) for each side of the puck line from the Skellam; bet the side where implied - HR proportional-fair >= 4.0pp (fixed) at HR price >= -200. 1 test = pooled all qualifying bets, plus E and V reported separately.
Gate before outcomes: count qualifying bets using prices only. If pooled n < 150 or V n < 100 the test is NOT run (goes to forward logging, L2). Grading: final goals incl. OT; shootout-decided games graded with the winner +1 goal; if gf cannot distinguish, those games void and count reported.
Pass: pooled ROI>0, LB90>0, V n>=100 and V ROI>0; BH over K. Else lead/none.

## L1: NHL-6 team totals (FORWARD, nothing run)
n today: 11 graded games (12-26), 7 on 12-27 pending, all clean holdout, one read per game (A time). I saw 6 line results of the first 2 games on 12-26 while inspecting the file schema; no ROI computed, no cell chosen from it. Disclosed.
Design: Arm A (coherence): same Skellam model as T3 gives team-goal means; bet HR team-total side when implied - HR fair >= 4pp. Arm B (consensus gap): HR team-total fair vs median of other books' fair at the same point (Pinnacle, FanDuel, BetMGM, BetOnline; require >= 2 books at the same point); bet when HR EV vs consensus >= 3% (same Gap rule as shots). 2 tests. Price gate -200, flat 1u. Every game's first read only (as logged).
Judge once at n >= 270 bets per arm (about 6-8 weeks at ~11 games/night, ~1-2 bets/night), Dec 25+ data only, LB90>0, ROI>0, BH over K. First 10 nights used only to freeze the dispersion/OT convention (no outcome-based tuning); nothing is tuned after n=270 is read. Engineer ask: none (log exists); keep read A only, add a read B for games with a goalie change.

## Watch status (counts only, no outcomes read in H)
| Watch | Needed | Now | Status |
|---|---|---|---|
| W1 late-slot shots 1.5 unders | n>=150 forward | see results section | not at n |
| W2 pull-C CLV | n>=100 each B and C with true later read | C flags 31, all 31 have a SAME-read close (not a true close); true-close C = 0 | BLOCKED, logging item 6 still undone |
| X6 line 1.5 and read C vs B | n>=100 each | flags since 12-25: 2 (B 1.5 x1, B 2.5 x1); C 0 | not at n |

## Logging specs (rank order, all research-only, none changes a rule)
1. NHL-1/8 goalie-confirmation lag: append-only goalie status-change events with timestamp (goalies.json is overwritten daily) plus HR h2h/total/team total/saves read within 3 min of each change. Test at >=300 events.
2. L2 (NHL-21 forward): keep featured A/B/C HR h2h, spread, total; add final goals by period and OT/SO flag to the stats rows so settlement is exact.
3. NHL-4/7 alt ladders: full alt shots and alt puck-line ladder, same reads; n>=300 rung-sides per cell.
4. NHL-5 period markets: HR P1 h2h/total (keys exist in market_menu), P1 goals for grading.
5. NHL-9 assists/goals/PP points in shadow format.
6. Pull-C final read at pull_latest for every flag (unblocks W2); stale-follow log (NHL-3) continues, ~300 events needed.

## Results (run once, 2026-12-27; scripts cycle2/code/nhl20.py, nhl21_gate.py; tables cycle2/nhl20_T1.csv, nhl20_T2.csv)
Charged to the registry: T1 24, T2 12, T3 1 (gate failed, still counted), L1 2 = 39. K = 1,015 (1,122 gross). H (12-25+) not read for any outcome.

| Spec | Result |
|---|---|
| T1 NHL-20 bets | 6 cells dropped by rule (sog3.5, E n 41-49, below 150). 18 run. 1 promoted on E: sog1.5 under, team 3-in-4 and opp not (E +3.7%, n297), V -12.2% (n297), LB90 -23.8%, fail. Other 17: E ROI negative or below +2%, V ROI -13% to +1.4%, none with LB90>0. 0 pass. |
| T2 NHL-20 mechanism | 11 of 12 cells testable per window; largest |z| = 1.69 (sog1.5 opp 3-in-4, E, +4.6pp), flips to -1.6pp in V. Needs |z|>=2 same sign in E and V: none. Density is already priced. |
| T3 NHL-21 | 347 games with HR h2h, +/-1.5 spread and total; 90 qualifying bets at gap >= 4pp (E 24, V 66). Pooled n 90 < 150: NOT RUN per pre-registration, no result read. Logging spec L2. |
| L1 NHL-6 | no run; clean-holdout n = 11 games, needs ~270 bets (about 6-8 weeks). |

Watch counts (counts only): W1 forward n = 31 of 150 (rows since 12-24, includes 12-27 ungraded). W2 blocked (0 true-close C flags; all 31 C closes are same-read). X6: 2 flags since 12-25, not at n.

Bottom line: no new edge, no rule proposal (default: none). NHL-20 is a clean negative: record it as FAIL (0 of 18 pass, 0 mechanism leads). Next off-cycle trigger: NHL-6 forward at n>=270, or NHL-21 when pooled n>=150 (about 10 more weeks of featured at the same rate, or loosen only via a new registered test, not by amending T3).
