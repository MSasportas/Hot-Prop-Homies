# Task 1: Baseline audit (pick generation -> odds -> EV -> settlement -> record.json)

Status by component (Mathematical approval framework):
| Component | Status | Basis |
|---|---|---|
| Record grading arithmetic, both sports | APPROVED | All 396 graded rows: units recomputed at graded price equal recorded units (0 mismatches at 0.006u); result vs `actual` vs `line`/`side` recomputed (0 mismatches); break-even field = 100/(a+100) form (0 mismatches > 0.001); no price worse than -200; no push recorded (no actual == line); NBA 3 VOIDs are DNP, excluded from n. |
| record.json headline vs events.jsonl | APPROVED | NHL 89-89 +11.67u n 178; NBA 111-104 + 3V -2.10u n 215 reproduce exactly from events. |
| Duplicates | APPROVED | 0 duplicate ids; 0 same player/market/night repeats; 0 exact duplicate bets. |
| Posted price integrity | APPROVED | Every pick's price and price_at re-found in the raw odds file (NHL 178/178, NBA 218/218), same game, player, line, side. No pick shown after its start; no price_at after start. |
| NHL Gap+Guard step 1 | APPROVED (reproduced) | Independent re-implementation from raw odds (own proportional de-vig, fresh <60 min, hold 0-15%, median of others, Pinnacle sign check): 119/119 paper flags reproduced; gap_ev max abs diff 2e-16; n_books exact. |
| NHL guard (step 2) | NOT VERIFIED | Needs the engine's read-time model probability; I used the shadow open model (mean abs final_ev diff 0.0025%, max 0.28%). Close enough to say no formula defect, not an exact reproduction. |
| NBA pin_solo selection | NOT VERIFIED | Replay of the candidate universe yields 304 first-read rows with ev_vs_pin >= 0 in the explore window vs 127 Record picks; the engine's per-player/night, age and other filters are not reproduced. Prices and grades are verified; selection is not. |
| Closing-line value | REJECTED as evidence | See defect 3. |

## Defects (with evidence)
1. **NHL silent zero-pick stretch (HIGH, cause NOT VERIFIED).** paper/events.jsonl and the Record have no flags or vetoes for slates Dec 16 to Dec 22, but paper/cursor.json shows all 54 games in that span were read. Independent step-1 replay on those slates finds 31 qualifying lines (Dec 17: 2, 18: 3, 19: 4, 20: 11, 21: 3, 22: 8; Dec 16: 0). With the approximate guard 19 pass (10W-9L, +2.0u); all 31 at step 1: 16W-15L, +2.84u. `sources.nhl_stats = failed`, `stats_meta.last_error = "skater/summary ... HTTP 400 Unsupported request (SEASON)"`, `last_source = boxscore` (fallback). `run.block_new()` returns true when stats are missing or behind for half the slate. History to confirm is not in this clone (51 commits, one day). Impact: bets silently not made, page shows nothing. Not a loss: the missed set was about flat.
2. **Paper log gap Nov 5-9 (MED).** 15 Record shots picks (4W-11L, -6.0u; gg_ids on Nov 5, 6, 7, 8, 9) have no flag event in paper/events.jsonl (14 absent entirely, 1 only as a grade). All 15 pass step 1 in replay, so the picks are legitimate; the research log is incomplete. Effect: paper summary, close/CLV coverage (89 of 134 shots picks have a pseudo-close) and any analysis keyed on paper events under-count.
3. **No true closing line for NHL; NBA coverage 47% (MED).** NHL Record CLV: 0/178 (`no_close_missing`). NBA: 102 ok, 103 `no_close_missing`, 10 `no_close_line_moved` of 215. NBA closes exist only for games since 2026-11-13 that held a pick. The NHL paper log "clv" is EV of the frozen price against the same consensus at the 45-minute read: mean +4.96pp (shots, n 89), +4.53pp (points, n 34), versus mean gap_ev 4.95pp. It equals the gap by construction (consensus barely moves in 45 min); it says the price was stale vs consensus, not that it beat the market close. SE 0.28pp makes it look "significant"; it must not be labelled CLV.
4. **Lab/live divergence (MED).** NP1 Dec 8-18: Lab 75 bets -1.71u; Record np1 34 bets -5.32u. The 41 bets that were not made live were +3.6u. The Lab number that justified promotion (84 bets +11.37u, z 1.30) was in-sample selection; the 122 bets after: +7.34u; the 34 live: -5.32u.
5. **Premature VOIDs (LOW).** Shadow: 188 VOID rows; 19 on 2026-10-22 have TOI > 0 in state/stats (stats outage day, never re-graded). Record: one regrade (id 2026-11-03:2026020240:8481604:shots:2.5:under, "VOID: did not play" -> W with 1 shot, +1.3u) shows the same failure class reached the Record once and was corrected.
6. **Duplicate Lab tracks (LOW).** NBA AH2 and AH6: identical n 11, 1-10, -9.23u. They are one test counted twice.
7. **Process (not a code defect).** pin_solo v2.0 to v2.6 changed thresholds, books and reads inside the discovery window (Oct 25-Nov 3) and quotes its own replay. Whatever the rule earned there is in-sample. NHL offsets were refit once on 2025-26 data (clean, frozen).
8. **Observations, not defects.** 2 NBA picks have price_at != shown_at (Nov 4, Nov 24) but price matches the raw read at price_at. Monthly record shards stop at 2026-11 for both sports (events.jsonl is complete; shards unused by my reads). Pulled picks stay in the Record at the posted price (NHL 23 pulled: +3.78u; NBA 22 pulled: -3.53u; 3 NBA `rule_change` pulls -3.0u): policy consistent with "every pick exactly as shown"; no bias in direction.

## Stale data
NHL: no games Dec 23-25 (schedule), so `prices_state: not_yet`, stats_through 2026-12-22: not stale. NBA: status 2026-12-24 09:00 ok, all steps ok. NHL `sources.nhl_stats = failed` is the live concern (defect 1).

## Missing data
NHL odds A/B/C reads for 504 of 514 scheduled games Oct 12 to Dec 22 (98%); 459 with all three pulls. NBA closes: 25 days (Nov 13 to Dec 22).
