# HYPOTHESES.md (NBA). Register before scoring. Status: open / forward / failed / candidate / live.

## Run 1 (2026-10-28, CEO as Researcher; descriptive, discovery nights Oct 25-27, nothing here can pass)
- R1 Gap distribution: Hard Rock main-line EV vs the median de-vigged fair of >= 4 books on the same line, by market, read,
  price band, side. Result: 3,318 sides, median -6.2%, 90th pct -3.8%, best +2.9%, 0 at >= +3%, 1 at >= +2%. Threes -5.8%
  median (no better). Unders -5.5% vs overs -6.9%; plus-money -100..+120 best band (median -5.7%, 6 of 612 >= 0). STATUS: done.
- R2 Market = Pinnacle alone (same line): 2,024 sides, median -6.2%, 27 >= 0, 10 >= +2%, 2 >= +3% (both points). STATUS: forward (F2).
- R3 Hard Rock stale prices (market moved >= 3 pts between consecutive reads, HR price unchanged): 1 event in 2,198 pairs; HR
  re-priced 29% of pairs. Hard Rock tracks the market on NBA props. STATUS: done (no lag edge at our read spacing).

## Forward ideas (registered 2026-10-28, scored from the night of 2026-10-28 on; discovery nights don't count)
- F1 Model disagreement: bet the side where our stat model's chance exceeds the market fair by >= X pts (X = 4, 6, 8), price
  -200..+200, at the C read. Metric: ROI at HR price, CLV. Prior from NHL: model-only rules lost (NHL TEAM.md item 20).
- F2 Pinnacle-only market: R2 rule (HR EV >= +3% vs Pinnacle fair, same line), C or D read. Metric: ROI, CLV vs D-read median.
  F2b same at >= +2% (Run 2 discovery: 6 distinct sides Oct 25-27, all unders, 5 points + 1 assists, graded 5-1; noise-size).
- F3 Injury-news reaction: when a top-7 rotation player is newly listed Out between two reads, teammates' lines on Hard Rock vs
  the other books at the next read (does HR move later than the median?). Metric: gap EV at the first read after news.
- F4 Opening read: the 11 AM A read vs the market (Run 1's best side was at A). Metric: gap distribution at A, forward.
- F5 Plus-money unders, -100..+120, best gap side per player (Run 1's least-bad band). Metric: ROI, CLV.

## Run 2 (2026-10-28 ~10:20 AM, CEO; Matt: compare books before any model)
- R4 Each single book as the only judge (latest B/C/D read, same line, -200..+200): every book median -6.1% to -6.5%; sides >= +3%:
  DraftKings 7 (0.8%), BetRivers 7, Novig 6, BetMGM 4, ProphetX 3, BetOnline 2, FanDuel 0, ESPN Bet 0, Pinnacle 0 (at the latest
  read). STATUS: done (one book's own errors, not Hard Rock's).
- F6 Pinnacle-move lag: between consecutive reads Pinnacle's fair moves >= 2 pts toward a side and Hard Rock's price does not move;
  bet that side at Hard Rock if EV vs the new Pinnacle fair >= +2%. Discovery: 9 of 1,360 pairs moved this way, 1 >= +2% (W).
  STATUS: forward from 2026-10-28.

## Run 3 (2026-10-28 ~10:30 AM, CEO; Matt: how many 'Pinnacle moves alone' examples?)
- F7 Follow Pinnacle's solo move: between two consecutive reads Pinnacle's fair moves >= 2 pts toward a side while the other books'
  median moves < 1 pt that way; bet that side at Hard Rock's price on the later read (no EV filter). Discovery Oct 25-27: 46 Pinnacle
  moves >= 2 pts, 16 alone, graded 11-5, +4.45u at HR prices; 0 of 16 were +2% vs Pinnacle's new number at HR's price.
  STATUS: forward from 2026-10-28 (discovery nights don't count). Code: research/code/run3_pin_alone.py.
- F7b Follow Pinnacle's solo LINE move (its main line changes, <= 1/3 of the other books' lines change): bet the direction it moved at
  Hard Rock's main line. Discovery: Pinnacle moved its line on only 1.7% of checks (19 times; HR 6.9%, DraftKings 12.9%); 7 solo,
  graded 3-4, -1.66u. F7 (price-only moves, same line) is the main idea. STATUS: forward from 2026-10-28.

## Run 4 (2026-10-28 ~10:45 AM, CEO; Matt: other books move the line, Hard Rock keeps its line - bet that direction?)
- F8 Follow a line move Hard Rock didn't make: between consecutive reads >= 2 of the 7 sportsbooks move their main line the same way,
  none the other way, Hard Rock keeps its line; bet the move's direction (over if lines went up) at HR's line and later price, first
  time per player/market/night. Discovery Oct 25-27: 50 bets, 19-31, -14.63u; HR odds unchanged 8-19, HR odds juiced 11-12; EV vs the
  fair at HR's line median -5.5%, 0 of 49 >= +3%. STATUS: failed in discovery (kept forward only as the mirror of F8b).
- F8b FADE that move (the opposite side at HR's line and price, same moments): discovery 31-19, +6.51u on 50. Post-hoc (found by
  flipping a loser after ~20 slices tried today), so treat as a lead only. STATUS: forward from 2026-10-28.

## Run 7 (2026-10-29 ~7:45 AM, CEO as Researcher; Matt: fewer picks a day by a CALCULATED method, no hard caps)
Matt's constraint: NO fixed limits (no max per night, per game or per player). A pick is cut only because a computed score says it
is a worse bet over the long run; a big night stays big if every pick scores well, a thin night stays thin. The goal is the same
as the judging rule: picks that hit at the posted price. Fewer is fine, worse is not.
Population: every Pinnacle >= 2 pt move at a B/C/D flag read that passed the live v2.1 base (Hard Rock same line both reads, others
< 2 pts, >= 4 other books, price -200..+200), one per player/market/night, BEFORE the v2.2 gap gate, nights Oct 25-28 (discovery
only: nothing here can pass). The live picks are the subset that also passed the v2.2 gap. Result = W/L at Hard Rock's frozen price.
Each score below is a number computed from data available at the read; the cut is "score >= bar" where the bar comes from a formula
or from the OTHER nights (leave-one-night-out), never from looking at the night being judged.
- S1 Price edge vs Pinnacle: EV of Hard Rock's price at Pinnacle's NEW fair chance (`ev_vs_pin`). Bar: >= 0%, then >= +2% (the
  break-even bars), plus the leave-night-out best bar.
- S2 Net Pinnacle edge after noise: Pinnacle's new fair minus Hard Rock's break-even, minus one standard error of a de-vigged
  two-sided price (1.5 pts, set from how much Pinnacle's fair jumps between consecutive reads when nothing happens). Keep if > 0.
- S3 Move strength: Pinnacle's move size in pts divided by the move size the other books made (bigger lead over the crowd, same
  direction). Bar by leave-night-out.
- S4 Cell track record: hit rate minus break-even of the pick's cell (market x side) on the OTHER nights, shrunk to zero with
  k = 20 bets (Bayesian shrinkage). Keep if the shrunk edge > 0. Also tested: price band (plus money / -100..-130 / -131..-200).
- S5 Overlap discount: picks in one game that ride the same game script (same team's players all overs, or both teams' unders) are one
  bet, not many. Score = S1 divided by sqrt(number of overlapping picks in that game and direction). A calculated discount, not a cap:
  a lone strong pick is untouched.
- S6 Model agreement (research only, NOT a product change; Matt said no live tag): our stat model's chance for the side is not
  below Pinnacle's new fair by more than 5 pts. Registered because the 5-pt version looked good in discovery on 43 bets; it is a lead.
- S7 Composite = the sum of the standardized S1, S3 and S4 (equal weights, no fitting). Keep the top group above the bar.
Metric per score and bar: kept n, W-L, ROI at the posted price, share of picks cut, ROI of the CUT group (must be lower than the kept
group or the score is not selecting). Plus a shuffle placebo (same count cut at random, 2,000 draws) and the leave-night-out result.
Forward: scored from the night of 2026-10-29. Pass bar as RESEARCH.md rule 4 (n >= 150 graded, kept-group ROI > 0, 90% game-clustered
bootstrap lower bound > 0, and kept ROI above the cut-group ROI).

### Run 7 results (2026-10-29 ~8:10 AM, discovery Oct 25-28, 74 bets; full write-up in LOG.md)
- S1 >= 0%: kept 16 12-4 +44.5%, cut 58 32-26 +0.7% (placebo p 0.05; live subset 0.16). STATUS: forward (F9). S1 >= +2%: 4 bets, too few.
- S2: keeps 0 of 74 (Hard Rock's price is worse than Pinnacle's new fair on nearly every pick). STATUS: done, informative only.
- S3, S5: no selection (cut groups as good or better). STATUS: failed in discovery. S4/S4b/S7: inverse. STATUS: failed.
- S6: kept 47 14.0% vs cut 3.5% on all, 31.5% vs 20.9% on live (p 0.35). STATUS: open lead, research only (no live tag, Matt 10-29).
- F9 (forward from 2026-10-29): the picks the live rule makes with ev_vs_pin >= 0 vs the rest, from the shadow `solo` rows
  (`ev_vs_pin`, graded from box scores). Metric: ROI at the posted price for each group, CLV (frozen price vs the D-read Pinnacle
  fair), games-clustered 90% bootstrap, shuffle placebo. Pass bar: RESEARCH.md rule 4 on the S1 >= 0 group AND its ROI above the
  rest. At ~4 bets a night that group reaches 150 bets in about 5 weeks (early Dec); the 2026-11-25 checkpoint gets a first read.

## Run 8 (2026-11-09 night, Researcher; Matt 2026-11-09: "line movements, book movements for both NHL and NBA. Expand to NBA.")
Registered before any of these were scored. Not committed first (this run may not commit; the CEO commits), so the order is on trust.
What NHL research does on moves that NBA did not: closing-line value on every forward idea (NHL bar: mean CLV > 0), a re-scorer for
every registered forward idea (research/code/fwd/run_all.sh -> fwd/scores.md), early read vs late read (Q6, Q15, Q16, Q21), flag
early / bet late (Q16b), Hard Rock stale events and minutes to re-price after news (Q2-desc, shadow `stale_events`), Hard Rock's own
open-to-close move (R10), Pinnacle agrees / disagrees (Q22), Pinnacle steam (Q13, Q19), and a kill gate on open-to-close movement.
NBA had: R3 / F6 Hard Rock lag (3 nights), F7 / F7b / F8 / F8b solo and line moves (3 nights), Run 7 scores (4 nights). None re-scored
since Oct 29, no CLV on the Record, no size / timing / side / reversal splits.

Data for all M ideas: `data/odds/<date>.json` (Hard Rock + 9 books: Pinnacle, DraftKings, FanDuel, BetMGM, BetRivers, ESPN Bet, BetOnline,
Novig, ProphetX; 4 markets; reads A 11 AM, B ~90, C ~45, D ~20 min before tip), `data/record/events.jsonl` (the live Record), box
scores for grading. 15 nights stored, Oct 25 - Nov 9 (no Nov 3; Oct 25, Nov 1-2 have no A read). "Close" = the D read (~20 min before
tip): the last price stored. There is no true closing price in the repo.
MOVES population (same for M2-M7): consecutive reads of a game (A->B, B->C, C->D); Pinnacle two-sided on the same line both reads
(hold 0-15%), its de-vigged chance moved >= 2 pts; Hard Rock two-sided on that line on both reads; bet the side Pinnacle moved toward
at Hard Rock's later-read price, -200..+200; first time per player/market/night. Graded like the Record. Each split is also shown on
FAIR = the subset with Hard Rock's price at or better than Pinnacle's new fair (the live v2.6 gate) and on the live Record itself.
Discovery = every night through 2026-11-09 (the Record was already seen). Forward counts from the night of 2026-11-10.
Pass bar for every M idea (RESEARCH.md rule 4): the kept group n >= 150 graded forward, ROI > 0 at Hard Rock's price with the 90%
game-clustered bootstrap lower bound > 0, mean CLV vs the D-read Pinnacle fair > 0, and for a split the kept group's ROI above the
other group's. 7 ideas, ~20 groups: expect 1-2 to look good by luck.
- M1 Closing-line value of every shown pick. CLV_pin = Pinnacle's de-vigged chance for the side at the D read (same line) x frozen
  decimal price - 1. CLV_hr = frozen decimal / Hard Rock's D-read decimal on the same side and line - 1 (above 0 = Hard Rock closed
  shorter than the price we showed). Picks made at the D read have no later price and are left out (counted). Metric: mean and
  median CLV, share > 0, and W-L / units of CLV > 0 picks vs CLV <= 0 picks. Sample: every Record pick; 150 graded with a later read.
- M2 Hard Rock lag. MOVES split by what Hard Rock's price on that side did between the two reads: unchanged (stale) / shortened
  (followed) / lengthened (went the other way). Bet the stale ones. M2b: the OTHER books lead: median de-vigged move of the non-Pinnacle
  books (>= 4 books on the line both reads) >= 2 pts, Hard Rock's price unchanged, Pinnacle not required; bet that side at Hard Rock.
  Metric: W-L, units, CLV_pin. Sample: 150 stale bets (M2), 150 (M2b).
- M3 Consensus move vs Pinnacle-only move. MOVES split by the other books' median move the same way: < 1 pt (solo) / >= 1 pt
  (consensus), and by how many of them moved >= 1 pt that way: 0-1 / 2-4 / 5+. Sample: 150 in each of solo and consensus.
- M4 Move size bands: Pinnacle's move 2-3 / 3-4 / 4+ pts. (The live Record's 2-3 pt band is what the Sharp is watching to 15 bets.)
  Sample: 150 in the 2-3 band; the question is whether 2-3 is worse than 3+.
- M5 Move timing: the window the move happened in: 11 AM -> 90 min / 90 -> 45 / 45 -> 20 (and "last 90 min" = the last two together).
  Sample: 150 per group (morning vs last 90 min).
- M6 Reverse move after we post, as a pull signal. For each bet with a later read: Pinnacle's chance for the side at the NEXT read
  moved back >= 1 pt (reversed) / stayed within 1 pt / ran on >= 1 pt more. Metric: W-L and units per group at the frozen price. A pull
  rule would only be proposed if reversed picks lose money AND the rest stay ahead. Sample: 60 reversed bets (they are rare).
- M7 Unders vs overs. MOVES and the Record split by side. Sample: 150 per side.
Code: research/code/run8_moves.py (one script scores M1-M7 on every stored night; re-run it each run).

## Run Auto (2026-11-11, CEO; Matt: "rescore movement should be automatic nightly, at least 1 new hypothesis a day")
Automated nightly hypothesis tester. Each night one variant is selected from AH1-AH15 (round-robin), scored against all
stored nights (discovery through 2026-11-09, forward from 2026-11-10), and appended to LOG.md. Base population = same MOVES
as Run 8 (Pinnacle 2+ pt move, Hard Rock on line, -200..+200, 1/player/market/night). Code: research/code/auto_hypothesis.py.
Pass bar for all: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered bootstrap lower bound > 0, CLV > 0).
- AH1  Large unders: MOVES where Pinnacle move >= 4 pts AND side = under. Metric: W-L, ROI, CLV_pin. Hypothesis: large
  moves on unders may carry stronger signal (run8 M4+M7 combination).
- AH2  Late + large: MOVES where window is 90->45 or 45->20 AND move >= 3 pts. Metric: W-L, ROI, CLV_pin.
- AH3  Solo + late: MOVES where others < 1 pt (Pinnacle solo) AND window is last 90 min. Metric: W-L, ROI, CLV_pin.
- AH4  Stale HR + FAIR: MOVES where HR price unchanged AND ev_pin >= 0. Metric: W-L, ROI, CLV_pin.
- AH5  Large solo (4+ pt): MOVES where move >= 4 pts AND others < 1 pt. Metric: W-L, ROI, CLV_pin.
- AH6  90->45 window: MOVES in the 90->45 minute window only. Metric: W-L, ROI, CLV_pin.
- AH7  45->20 window: MOVES in the 45->20 minute window only. Metric: W-L, ROI, CLV_pin.
- AH8  Unders + late: MOVES where side = under AND window is last 90 min. Metric: W-L, ROI, CLV_pin.
- AH9  2-4 books following (consensus middle band): MOVES where 2-4 other books moved >= 1 pt same way. Metric: W-L, ROI.
  Prior: M3 found this group won +12.5% in discovery on 201 bets; forward test here.
- AH10 Large unders by band: MOVES where side = under AND move >= 3 pts. Sub-split 3-4 vs 4+. Metric: W-L, ROI, CLV_pin.
- AH11 Morning by side: MOVES in 11AM->90 window, split by side. Metric: W-L, ROI, CLV_pin.
- AH12 Solo large (3+ pt): MOVES where move >= 3 pts AND others < 1 pt. Metric: W-L, ROI, CLV_pin.
- AH13 Stale HR unders: MOVES where HR price unchanged AND side = under. Metric: W-L, ROI, CLV_pin.
- AH14 Small FAIR moves: MOVES where move 2-3 pts AND ev_pin >= 0. Metric: W-L, ROI, CLV_pin.
  Prior: M4 found 2-3 pt band was the only losing band in the Record (15 bets); this is the FAIR subset question.
- AH15 Late FAIR: MOVES where window is last 90 min AND ev_pin >= 0. Metric: W-L, ROI, CLV_pin.

## Run NP (2026-11-15, DS; NHL parity registration). Registered before discovery scoring. Discovery = Oct 25-Nov 14 (21 nights). Forward counts from Nov 15. NHL analogs: MM2a/b (NP1), NN6 (NP2), NN5 (NP3). Code: research/code/np1_np2_np3_discovery.py. Pass bar for all: n >= 150 graded forward, ROI > 0, 90% game-clustered bootstrap lower bound > 0, CLV > 0.

- NP1  Sharp vs soft group split: Reads B or C. SHARP = pinnacle, novig, prophetx (>= 2 two-sided, hold 0-15%, fresh < 60 min).
  SOFT = draftkings, fanduel, betmgm, espnbet, betonlineag, betrivers (>= 3). sf = mean sharp fair over, tf = median soft fair over.
  Event abs(sf - tf) >= 0.03; side = over if sf > tf else under. Bet HR if EV vs sf >= 0, price -200..+200, first read per
  player/market/night. Metric: ROI at HR price, CLV vs close Pinnacle fair. Status: DISCOVERY.
  Discovery Oct 25-Nov 14 (21 nights): n 90, graded 87, 49-38, +11.48u, ROI +13.2%.

- NP2  Fade soft-book price move, sharp did not follow: Consecutive reads of same game. HR over and under identical at both reads.
  Books two-sided and fresh at both reads (>= 3 soft, >= 2 sharp). dT = soft median fair over change; dS = sharp mean change.
  Event abs(dT) >= 0.02 and dS x sign(dT) < 0.005. Bet HR AGAINST the soft direction at the later read if EV vs later sharp
  mean >= 0, price -200..+200, first per player/market/night. Metric: ROI, CLV. Status: FAILED (Sharp review 2026-11-15).
  Discovery Oct 25-Nov 14 (21 nights): 23 candidate pairs; 0 cleared the EV >= 0 gate.
  Sharp decision: DROP. The 0/23 result is structural, not a thin-sample issue. When soft books move and sharp books don't
  follow, HR is by definition on the stale (soft) side, so HR's price will never be at or better than the sharp fair value.
  The EV gate is correct. Redesigning by removing the EV gate would mean betting at negative EV — that is not a pick.
  Registered as a structural barrier: soft-move-only setups cannot generate valid picks under any sensible edge rule.

- NP3  Whole market moves, HR still: follow (not conditioned on Pinnacle): Consecutive reads, HR over and under identical.
  Per-book fair-over change c, books fresh at both reads. Event: >= 3 books with c >= +0.015 and none with c <= -0.015 (or
  mirror), and median c >= 0.02. Bet HR toward the market move if EV vs later median fair >= 0, price -200..+200, first per
  player/market/night. Metric: ROI, CLV. Status: DISCOVERY.
  Discovery Oct 25-Nov 14 (21 nights): n 3, graded 3, 1-2, -0.85u. Sample too thin to judge.

- NP4  Exchange move, HR unchanged: Consecutive reads, HR prices identical at both reads. novig AND prophetx
  both move their fair-over >= 1 pt (0.01) in the same direction. No Pinnacle condition. Bet HR in the direction
  of the exchange move, price -200..+200, first per player/market/night. NHL analogs: NN4/LL5. Metric: ROI, CLV.
  Status: DISCOVERY.
  Discovery Oct 25-Nov 14 (21 nights): n 861, graded 795, 398-397, -46.79u, ROI -5.9%.

## Run LVA (2026-11-15, Sharp; line vs rolling season average). Registered after discovery review; discovery = Oct 25-Nov 14 (71 live picks). Forward counts from 2026-11-16. Data: data/state/box/players_2026-27.json.gz (rolling avg), data/odds/<date>.json (Pinnacle line at pick time), data/record/events.jsonl (graded picks). Pass bar: n>=40 fresh forward under picks in the below-5% bucket (Pinnacle line >= 5% below player rolling avg, min 3 prior non-DNP games), hit rate above breakeven (~52%). Sharp decision to register: 4-13 (23.5%) on unders in the below-5% bucket vs 50% base under rate; pattern holds across all three minimum-game cutoffs (1, 3, 5), which earns forward tracking. Post-hoc, so forward gate is the only evidence that counts. Overs are not part of this test (overs-below-avg n=5, too small). No change to live picks during the test.

- under_avg_skip  Under filter (line 5%+ below avg): pin_solo UNDER picks where Pinnacle's line is >= 5% below the player's rolling season average (prior non-DNP games, min 3 prior games). Shadow-track only: count the bet, record whether the pick would have been skipped, and score it as W/L at the posted price. Metric: W-L and ROI of the skipped group vs the non-skipped group (kept unders). Pass bar: n>=40 skipped (the below-5% under picks), hit rate above breakeven, and skipped-group ROI clearly below the kept-group ROI. If it passes: Sharp reviews the sample with DS before any live rule change. Status: FORWARD from 2026-11-16.
  Discovery Oct 25-Nov 14 (71 live picks): 17 unders in bucket, 4-13, 23.5%, -9.05u.

- LVA2  Over signal (line 5%+ above avg): pin_solo OVER picks where Pinnacle's line is >= 5% above the player's rolling season average (prior non-DNP games, min 3 prior games). Shadow-track only: flag these picks and score W/L at the posted price. Metric: W-L and ROI of the flagged group vs the non-flagged group (remaining overs). Pass bar: n>=30 flagged (the above-5% over picks), hit rate clearly above the base over rate (78.9%), and flagged-group ROI clearly above the remaining-overs ROI. If it passes: Sharp reviews with DS before any live rule change. Status: FORWARD from 2026-11-16.
  Discovery Oct 25-Nov 14 (71 live picks): 8 overs in bucket, 8-0, 100%, +8.69u. Base over rate 78.9% (15-4). Post-hoc. Complements under_avg_skip (independent: different side, different condition).

## Run DM (2026-11-16, Sharp; data mining on the base population). Three leads registered from data_mining_2026-11-16.md. Discovery = Oct 26-Nov 15 (base population: 9,176 graded sides, shadow reads). Forward counts from 2026-11-16. These are base-population filters, not live-pick filters; the gate is on shadow tracking, not on the live Record. CLV gate not applied to DM1 (player-state filter, not a pricing-edge). Pass bar: n >= stated threshold graded forward, hit rate / ROI at stated level (see each). No live rule change without DS naming the sample and Sharp sign-off.

- DM1  Minutes down 3+, unders: in the base population, when a player's last-3-game minutes average is 3+ below his season average, bet the under. Discovery: n=153 (second half), 64.1% hit, +19.3% ROI, 90% CI [+7.2, +31.4]. All markets positive. CLV_pin -5.7% (same as base — this is a player-state filter, not a price gap; CLV gate not required). Mirror: minutes up 3+, overs fade (-15.1% ROI, CI [-27.8, -2.5]) — tracked as the inverse. Record live picks in this bucket: 4 picks 1-3 (too thin; forward tracks separately). Pass bar: n >= 100 graded forward unders in bucket (base population, min 3 prior games), hit rate > 55%, ROI > 0. Status: FORWARD from 2026-11-16.

- DM2  Hot-form overs fade: in the base population, when a player's last-5-game average is 10%+ above his season average, overs miss. Points overs worst. Note: LVA2 tracks overs where the LINE is 5%+ above rolling avg (8-0 in discovery; overs hit there). These are different features — recent output vs line level — but may share players. DS to report LVA2 overlap at the first scoring check. Hot unders near breakeven (+0.7%), no action on unders. Discovery: overs in hot bucket n=361, 45.7% hit, -12.6% ROI, 90% CI [-21.0, -4.3]. Points hot overs n=105, 40.0%, -25.1%. Second half only (min 5 prior games). Pass bar: n >= 80 graded forward overs in hot bucket (last-5 >= 10% above season avg, min 5 prior games), hit rate < 50%, ROI < -5%. Status: FORWARD from 2026-11-16.

- DM3  Pinnacle 3+ pts off market, skip unders: in the base population, when Pinnacle's de-vigged fair differs from the consensus (other-books median) by 3+ pts on the bet side, unders fail badly. Both halves negative. Overs in the same bucket positive (+13.4% ROI) but not stable across halves — watch only, not registered. Discovery: unders n=81, 32-49, 39.5% hit, -26.3% ROI, 90% CI [-43.2, -9.5]. Pass bar: n >= 50 graded forward unders in the Pinnacle-outlier bucket (consensus vs Pinnacle gap >= 3 pts), hit rate < 48%. Status: FORWARD from 2026-11-16.

## Run 9 (2026-11-13, Researcher; Matt: books, not players). Registered before any of these were tested.
Discovery only: every stored night through 2026-11-12 was already seen by the AH series, so nothing below can pass. Forward collection starts with the 2026-11-13 reads. Code: to be written at research/code/run9/ (not built yet; see LOG 2026-11-13).

- BB1 Book agreement (dispersion). Reads B and C (about 90 and 45 min before tip) of data/odds. For each (game, player, market, line) where Hard Rock posts both sides on that line at -200..+200 and at least 5 other books have both sides on the same line (hold 0-15%, last update < 60 min before the read): each book's proportional no-vig over chance; spread = max minus min; consensus = median. BB1a TIGHT: bet the side where Hard Rock EV vs consensus >= 0 AND spread <= 2 pts. BB1b DISPUTED: same, spread >= 4 pts. First qualifying read per player/market/line/night. 1u flat at Hard Rock's price; graded from box scores (DNP = void, whole-number line exact = push). CLV = frozen price vs consensus fair at the last read. 2 variants. Status: DISCOVERY, judged forward from 2026-11-13. Forward bar = RESEARCH.md rule 4 (n >= 150 graded, ROI > 0, 90% game-clustered CI > 0, CLV > 0).

## Run 28 (2026-11-21, Researcher). Ideas registered before any test. Discovery and forward: no nights seen yet for these rules. Pass bar: rule 4 (n >= need graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0). Stored data only (markets stored: points, rebounds, assists, threes; no totals, no blocks/steals/combos).

- R28a Back-to-back under. Base: HR sides at -200..+200 on points, rebounds or assists where the player's team played the previous calendar day (schedule.json) and Pinnacle line unchanged over the last two reads. Bet Under at HR if EV vs Pinnacle fair >= 0, first read per player/market/night. Need 150. Data: schedule.json history, data/odds, box minutes. Overlap: DM1 (minutes down) is correlated; DS reports overlap at first check.
- R28b Injury usage bump (F3, re-specified and still unscored). Trigger: a top-7 rotation player newly listed Out in injuries.json between reads. Bet teammates' OVER points or assists at HR if HR price unchanged since the news read and EV vs Pinnacle fair >= 0. Need 150. Data: injuries.json history (git), data/odds. Overlap: F3 (registered 2026-10-28, never scored).
- R28c Confirmed-starter lag. Trigger: lineups.json moves a player to confirmed starter who was not in the prior state. Bet OVER his points at HR if HR price unchanged 30+ min after the change. Need 150. Data: lineups.json history (Engineer confirms prior state is kept; if not, R28c is dropped). Overlap: none on Lab.
- R28d LVA population widen. under_avg_skip/LVA2 rule applied to all HR sides on the base population, not only pin_solo live picks. Under when Pinnacle line >= 5% below rolling avg; Over when >= 5% above. Need 150 per side. Data: data/state/box/players_2026-27.json.gz, data/odds. Overlap: under_avg_skip/LVA2 (same condition, wider population; if it passes it replaces them).
- R28e Late lag to close. Between read C and odds_close (E), Pinnacle moves >= 2 pts toward a side and HR price unchanged. Bet toward it at HR. Need 150. Data: data/odds_close, data/odds. Overlap: AH2, AH3, AH8, AH15 (late windows, different close source).
- R28f Market gap audit (descriptive, not a test). HR EV vs median fair by market (points, rebounds, assists, threes) at read C, forward nights only. Purpose: find which market the gap lives in. Feeds Matt's priority 4. No need.
- R28g Totals / pace environment: NOT TESTABLE. Totals are not stored in data/odds. Proposal to CEO: one totals pull for 10 nights (credits are Matt's call).
- R28h Blocks, steals, combos: NOT TESTABLE. Not stored. Proposal to CEO as above (Matt's call on credits).

## Run 29 (Researcher, 2026-11-21 run; registered 2026-11-25 run, before any of these were tested). Discovery = stored nights through 2026-11-25; forward = nights after this registration (first forward night 2026-11-26). Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0). Stored data only: data/shadow reads (A, C), data/state/box for results. Nothing here re-runs R1-R28, F1-F5, M1-M7, AH1-AH15, NP1-NP4, LVA, DM, BB1 or DP-style dispersion.

- R29a Read-timing on the base population: for every Hard Rock side at -200..+200 on points, rebounds, assists or threes that appears at BOTH read A and read C (same player, market, line, side, night), bet at A's price vs at C's price. Metric: ROI at A vs ROI at C (paired), and count of pairs where A's price is better. Tests Matt's priority 3 (price timing vs close). Discovery and forward both reported.
- R29b Low-hold lines: at read C, every Hard Rock side at -200..+200 on points, rebounds, assists or threes whose row hold <= 0.045 (cheap overround). Bet the FAVORITE side (market_fair > 0.5) at its C price (no EV filter; first read per player/market/night). Amended before any test ran: both sides of a line would be two bets per line with built-in hold loss. Metric: ROI, 90% game-clustered CI, CLV vs the C-read market fair. Mirror hold >= 0.07 tracked for context only.
- Placebo for both: shuffle results within night (500 draws).

Results (run 29, 2026-11-21 run; discovery through 2026-11-25; details in LOG.md):
- R29a: n 12,442 paired sides. ROI at A price -6.2% [-6.4, -5.9]; at C price -6.3% [-6.6, -6.1]. Paired difference +0.002u per bet. No timing edge. Status: failed. Forward: first night 2026-11-26.
- R29b: 0 favorite sides at read C with hold <= 0.045. The stored hold floor is 4.64% (median 6.8%) across 20,412 sides. Untestable on stored data. Mirror (favorite, hold >= 0.07) -8.3% n275 (context). Status: untestable.

## Run 30 (Researcher, 2026-11-24 daily run; registered before any of these were tested). MARKET SPLIT OF THE MOVES POPULATION (priority 4: which prop market the Pinnacle-move edge lives in)
Discovery = every stored night through 2026-11-25 (MOVES built by research/code/auto_hypothesis.py build_moves: Pinnacle >= 2 pt move, Hard Rock two-sided on that line both reads, -200..+200, first per player/market/night). Forward = nights from 2026-11-26 on (none yet). This only splits the existing population by market; the population rule itself is unchanged, so it is not a re-run of AH1-AH15 (those split by window, size, side and HR price state, never by market).
- MK1 points MOVES only. Metric: W-L, ROI, CLV_pin.
- MK2 rebounds MOVES only.
- MK3 assists MOVES only.
- MK4 threes MOVES only.
Each variant is judged on its own market. The market with the best discovery number is NOT promoted by this registration; forward starts 2026-11-26 for each.
Pass bar: RESEARCH.md rule 4 (n >= 150 graded forward, ROI > 0 at HR price, 90% game-clustered lower bound > 0, CLV_pin > 0, and the market's ROI above the other three markets' combined ROI). Shuffle placebo: results permuted within the market (2,000 draws), share of placebo ROI >= actual.
Code: research/code/r2026_11_24/mk_market.py.

## Run 30 (Researcher, 2026-11-25). MAIN-LINE MAJORITY (line disagreement, NBA port of NHL LL6). Registered before any of these were tested.
Discovery = every stored odds night through 2026-11-25 (all of these nights were already seen by AH1-AH15 and R29, but this rule is new, so counts as discovery only). Forward = nights from 2026-11-26 on (none yet). Not a re-run of F7b/F8 (Pinnacle's own line move, a line move HR did not make) or of R28d/LVA (line vs rolling average).
Population: data/odds reads B and C (90 and 45 min before tip). Markets: points, rebounds, assists, threes. Books: Hard Rock plus `others` (fresh < 60 min at the read, two-sided, hold 0-15%).
Main line per book for a player and market = its two-sided line whose proportional no-vig over chance is closest to 0.5. Hard Rock's line = the same rule on Hard Rock.
Event: at least 4 other books have a main line for that player and market, and a strict majority of them sit ABOVE Hard Rock's line: bet Hard Rock OVER. A strict majority BELOW: bet Hard Rock UNDER. Side price on Hard Rock -200..+200 (no EV filter). First qualifying read per (night, game, player, market). 1u flat, graded from box scores (DNP = void, whole-number line exact = push).
- R30a Main-line majority, all four markets pooled (the rule above). 1 variant.
CLV = Pinnacle's no-vig chance for the side on the same Hard Rock line at the last read of that game that night, times the frozen price, minus 1 (CLV_pin; n = 0 where Pinnacle has no two-sided price on that line).
Pass bar: RESEARCH.md rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV_pin > 0). Discovery cannot pass. Placebo: results shuffled within night, 500 draws, share of placebo ROI >= actual.
Code: sports/nba/research/code/run30/main_line_majority.py (output main_line_majority_results.txt).

## Run 30 (Researcher, 2026-11-25). MAIN-LINE MAJORITY (line disagreement, NBA port of NHL LL6). Registered before any of these were tested.
Discovery = every stored odds night through 2026-11-25 (all seen by AH1-AH15, so discovery only). Forward = nights from 2026-11-26 on. Not a re-run of F7b/F8 (Pinnacle's own line move; a line move HR did not make) or of R28d/LVA (line vs rolling average).
Population: data/odds reads B and C (90 and 45 min before tip). Markets: points, rebounds, assists, threes. Books: Hard Rock plus `others` (fresh < 60 min at the read, two-sided, hold 0-15%).
Main line per book for a player and market = its two-sided line whose proportional no-vig over chance is closest to 0.5. Hard Rock's line = the same rule on Hard Rock.
Event: at least 4 other books have a main line for that player and market, and a strict majority of them sit ABOVE Hard Rock's line: bet Hard Rock OVER. A strict majority BELOW: bet Hard Rock UNDER. Side price on Hard Rock -200..+200 (no EV filter). First qualifying read per (night, game, player, market). 1u flat, graded from box scores (DNP = void, whole-number line exact = push).
- R30a Main-line majority, all four markets pooled (the rule above). 1 variant.
CLV = Pinnacle's no-vig chance for the side on the same Hard Rock line at the last read of that game that night, times the frozen price, minus 1 (CLV_pin; n = 0 where Pinnacle has no two-sided price on that line).
Pass bar: RESEARCH.md rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV_pin > 0). Discovery cannot pass. Placebo: results shuffled within night, 500 draws, share of placebo ROI >= actual.
Code: sports/nba/research/code/run30/main_line_majority.py (output main_line_majority_results.txt).
Result (discovery, 2026-11-25 run): 1,056 bets, 1,034 graded, 593-441, -22.25u, ROI -2.2% [90% CI -6.1..+1.9], CLV_pin -4.6% (n218). Placebo share 0.98. Points -4.1% (n505), rebounds +3.5% (n285, CI -4.1..+10.7, CLV -4.7%), assists -7.9% (n165), threes +2.0% (n79). Over -5.0%, under +0.3%. Verdict: FAILED on discovery. Forward from 2026-11-26: none yet.
## Run 31 (Researcher, 2026-11-25 daily). TWO-STEP PINNACLE TREND (market, priority 1). Registered before any of these were tested.
Discovery = every stored night in data/odds through 2026-11-25 (31 nights, Oct 25 - Nov 25). Forward = nights from 2026-11-26 on (first forward night is the 2026-11-26 reads). Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, mean CLV > 0). Code: research/code/run31/trend_n31.py. Stored data only (data/odds reads A, B, C, D; data/state/box for results).
Population: every game with reads A (11 AM), B (~90), C (~45) and D (~20) in data/odds; Pinnacle two-sided on the same (player, line) at A, B and C (hold <= 15% each read, de-vigged fair over fA, fB, fC). Trend UP: fB - fA >= +1 pt, fC - fB >= +1 pt and fC - fA >= +3 pts, so the side is OVER. Trend DOWN: the mirror, side UNDER. Hard Rock two-sided on that line at C. Price window -200..+200 on the bet side at Hard Rock's C price. First per player/market/night (earliest line in sorted order). This is not a single-step move: AH1-AH15 and M1-M7 need one consecutive read pair with a >= 2 pt move, and this needs two steps each >= 1 pt in the same direction.
- N31a FOLLOW the trend: bet the trend side at Hard Rock's C price.
- N31b FADE the trend: bet the opposite side at Hard Rock's C price for that opposite side (same -200..+200 window).
Metrics per variant: n, W-L, units, ROI at the posted price, 90% game-clustered bootstrap CI, mean CLV vs Pinnacle's D-read fair on the same side (close_pin), shuffle placebo (results shuffled within night, 500 draws; share of placebo ROIs >= actual). Split: over vs under.
Expected overlap: some N31a bets will also be in AH-series populations (a >= 2 pt step is allowed inside the trend). Reported as a count, not removed.

## Run 32 (Researcher, 2026-11-26 daily). PINNACLE LINE LEVEL VS HARD ROCK LINE (book comparison, priority 2). Registered before any test.
Ids N32a/N32b. Not a re-run of R30a (majority of >= 4 other books), F7b (Pinnacle line MOVE) or R4 (single-book judge on same line). Discovery = every stored odds night through 2026-11-25; forward from 2026-11-26. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV_pin > 0).
Population: data/odds reads B and C; per player/market, Pinnacle main line = Pinnacle two-sided line (hold <= 15%) with fair over closest to 0.5; Hard Rock main line = same rule on Hard Rock. Pinnacle line differs from Hard Rock's by >= 0.5 and HR two-sided on its own line, HR price -200..+200 on the bet side. First read per player/market/night.
- N32a: Pinnacle line > HR line -> HR OVER; Pinnacle line < HR line -> HR UNDER (HR's line is soft on that side).
- N32b: the opposite side (fade), same populations, for context.
Code: research/code/run32/line_level_n32.py. Stored data only.

## Run 33 (Researcher, 2026-11-27 daily). TWO IDEAS, registered before any test. Discovery = every stored odds night through 2026-11-26; forward from 2026-11-27. Pass bar: rule 4.
- S33n (NBA port of NHL S32a, price shop): reads B and C, HR two-sided on a line also two-sided on >= 3 other books (hold <= 15%). Bet the side where HR's decimal price is >= 5% above the MEDIAN raw decimal of the other books for that side, price -200..+200, first per player/market/night. CLV vs other books' median no-vig at the last later read.
- H33n (NBA port of NHL H33a, HR lags the consensus move): pulls A and C, same line two-sided at HR and >= 3 other books at both. Consensus (median no-vig over) moves >= 2 pts toward a side A->C while HR's own no-vig moves < 0.5 pt that way: bet that side at HR's C price, -200..+200, first per player/market/night. Over/under split labelled post hoc.
Not a re-run of N31 (Pinnacle trend), N32 (Pinnacle line level), R30a (line majority), AH moves (Pinnacle only). Code: research/code/run33/nba_r33.py.

## Run 34 (Researcher, 2026-11-28 daily). NBA PORT: HR MOVES ALONE + EARLY-READ PRICE TIMING. Registered before any test.
Ids H34n-a (follow), H34n-b (fade), P34n-a (bet at A), P34n-b (same rows at C). Same rules as NHL Run 34 (HR no-vig moves >= 2 pts A->C, others' median < 0.5 pt that way; early read A with EV vs others' median fair >= +3%), all four markets (points, rebounds, assists, threes), price -200..+200, >= 3 other books, first per player/market/night. Not a re-run of H33n (others move, HR does not) or N31/N32. Discovery = every stored night through 2026-11-27; forward from 2026-11-28. Pass bar: rule 4.
Code: research/code/run34/nba_r34.py.

## Run 35 (Researcher, 2026-11-29 daily). NBA EARLY-READ EDGE AT A LOOSER BAR + PERSISTENCE (price timing, priority 3). Registered before any test.
Ids E35n-a, E35n-b. P34n (EV >= +3% at read A) fired 5 times, so it is untestable; this lowers the bar once, in advance. Not a re-run of P34n (bar), S33n (raw-price shop) or H33n. Discovery = every stored night through 2026-11-28; forward from 2026-11-29. Pass bar: rule 4.
Population: read A, HR two-sided, >= 3 other books, side with EV vs others' median fair >= +1% at HR's A price (-200..+200), first per player/market/night. E35n-a bets at the A price. E35n-b same rows, same side, at HR's C price if the line is unchanged (paired timing). CLV_pin as in P34n. Over/under and by-market splits are labelled post hoc.
Code: research/code/run35/nba_e35.py.

## Run 36 (Researcher, 2026-11-27 scheduled slot, run on the 2026-11-30 clock). NBA CONSENSUS OVERREACTION: FADE THE OTHER BOOKS' MOVE WHEN HR STAYS PUT (book comparison, priority 2). Registered before any test.
Id H36n. Mirror of H33n (the NBA port of H33a): same population and trigger, bet the OPPOSITE side at HR's C price. Discovery = every stored odds night through 2026-11-29 (the rows H33n already read, so this is not independent). Forward = games from 2026-11-30 onward. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% lower bound > 0, CLV_pin > 0). Over/under split post hoc.
Code: research/code/run36/nba_h36.py.

## Run 37 (Researcher, dated 2026-11-28 scheduled run; registered before any test). CROSS-MARKET STALE PRICE: POINTS MOVE, SAME PLAYER'S ASSISTS STALE (priority 1 line movement, priority 4 new market pairing)
Ids X37n-a (follow), X37n-b (fade). New: no closed or active idea moves one market and bets a different market of the same player. Not a re-run of H34 (same market, HR moves alone), H33a/H36 (others move, same market), N31/N32/R30a (single market).
Population: reads A and C. Source market points. Same (player, line) two-sided at HR at A and C (hold <= 15%); HR points no-vig over moves >= 2 pts A->C toward side S (over: move >= +0.02; under: move <= -0.02). Target = assists for the same player at HR: at C, the assists line with fair over closest to 0.5 (two-sided, hold <= 15%), also two-sided at A on that same line, with HR assists no-vig over unchanged (|move| < 0.5 pt).
- X37n-a FOLLOW: bet the assists side S at HR's C price, -200..+200, first per player/night.
- X37n-b FADE: bet the opposite assists side at HR's C price, same rows.
CLV = others' median no-vig of the assists side at the last read after C (>= 3 other books), times HR price, minus 1. Over/under split labelled post hoc. Discovery = every stored odds night through 2026-11-27; forward = nights after this registration commit. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0).
Code: sports/nba/research/code/run37/nba_x37.py (output nba_x37_results.txt).

## Run 37b (Researcher, 2026-11-30 daily). THE EARLY X READS: IS HR'S PRICE BETTER HOURS BEFORE TIP? (price timing, priority 3). Registered before any test.
Ids N37a, N37b, N37d. data/odds has reads X360/X240/X180/X135/X75/X60/X30 (11-14 nights, Nov 12 - Nov 28) that no earlier run used. Not a re-run of E35n (read A at 11 AM), P34n, S33n. Discovery = every stored night through 2026-11-29; forward from 2026-11-30. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% lower bound > 0, CLV_pin > 0). Discovery cannot pass; ~13 nights is thin by design.
- N37a: for each game, the EARLIEST read among X360/X240/X180 that exists. Per (player, market, line), HR two-sided, >= 3 other books two-sided at that read (hold <= 15%); bet the side with EV vs the others' median no-vig >= +2% at HR's price at that read (-200..+200). First per player/market/night. Bet at that early price. CLV_pin as in earlier NBA runs (Pinnacle no-vig at the last later read).
- N37b: same rows and side at HR's C price if the line is unchanged (paired).
- N37d (descriptive, no bets, never a pass): mean HR EV vs others' median fair at every read type (A, B, C, D, X*) on the same lines, to show where the price is best. Labelled post hoc.
Code: research/code/run37/n37.py.

## Run 39 (Researcher, 2026-11-30 daily; date of the run, the 11-29 slot already has Run 35). EXCHANGES AS THE FAIR (NBA port of NHL LL5). Registered before any test.
Ids X36a, X36b, X36c. Market: exchange consensus (book-comparison priority 2). Reference fair = mean of the no-vig over fairs of novig and prophetx on the same player, line and side (each must pass the 0-15% hold check; at least one present). Hard Rock must be two-sided on that line; bet the side with EV vs the reference >= +2% at HR's price, -200..+200, first per player/market/night.
- X36a: read B (about 90 min before tip) entry, bet at the HR B price.
- X36b: read C (about 45 min before tip) entry, bet at the HR C price, only for players with no qualifying B row (first qualifying read per player/market/night).
- X36c: X36a rows with a Pinnacle agreement filter: Pinnacle's no-vig fair on the bet side is also at or above the HR implied probability (Pinnacle does not disagree with the price). Pre-registered as a filter, not a post-hoc split.
- Discovery = every stored odds night through 2026-11-29; forward = nights dated 2026-11-30 and later (none stored at registration). Stored data only: data/odds reads B and C, data/state/box for results, CLV_pin = Pinnacle's no-vig at the last later read. No odds pull.
- Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0).
Code: sports/nba/research/code/run36/nba_x36.py, output nba_x36_results.txt.
Finding (2026-11-30, discovery only): X36a n 242 graded, 123-119, ROI +6.6% [90% CI -4.7, +17.9], CLV -3.4% (n 42); X36b n 131 graded, 68-63, ROI +9.3% [-6.2, +25.2], CLV -1.7% (n 30); X36c n 8 (untestable). Recommendation: no candidate; the CLV is negative on both reads, so no Lab card. Forward from 2026-11-30 (none graded yet).

## Run 38 (Researcher, 2026-11-30 scheduled run; registered before any test). B-READ PERSISTENCE OF THE CONSENSUS GAP (price timing + book comparison, priorities 2-3)
Honest note: this is the read-B version of E35n (read A, closed as lead only). It is a variant, not a new market, and is counted as one variant.
- N38 (NBA, points, rebounds, assists, threes). Reads B and C. Judge: median of >= 3 other books' proportional no-vig fair on the same line (fresh), as N37. Bet at B: Hard Rock side with EV >= +2% vs that consensus, price -200..+200, first qualifying read per player per market per night, 1u flat, graded from box scores (DNP void, push on whole-number line).
- N38a PERSIST: that side still has EV >= 0 vs the consensus at C. Graded at the B price.
- N38b FLIP: EV < 0 at C. Same rows, B price.
- CLV_pin: Pinnacle fair at the last later read, as in N37.
- Discovery = all stored nights (through 2026-11-29). Forward from 2026-11-30 (none yet). Pass bar: rule 3 of research/RESEARCH.md (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Stored data only, no key.
- Code: sports/nba/research/code/run38/n38.py, output n38_results.txt.

## Run 40 (Researcher, 2026-12-01 daily; registered before any test). EXCHANGE-LED MOVE, NBA PORT (line movement + book comparison, priorities 1-2)
Ids X40n-a (follow), X40n-b (fade). New: R33/R36 used the median of all other books; no closed idea uses novig/prophetx movement as the trigger (R39 used them as a static fair). Not a re-run of N31/N32 (Pinnacle).
Population: points, rebounds, assists, threes; read A and C, same (player, line) two-sided at HR at both reads and at novig and/or prophetx at both (hold 0-15%; exchange fair = mean of those present). Trigger: exchange no-vig over moves >= 2 pts toward side S A->C AND HR's no-vig moves < 0.5 pt toward S.
- X40n-a FOLLOW: bet S at HR's C price. X40n-b FADE: opposite side, same rows. -200..+200, first per player/market/night, 1u flat. CLV_pin where a later read exists.
- Discovery = stored nights through 2026-11-30; forward from 2026-12-01. Pass bar: rule 4. Over/under and market splits post hoc.
Code: sports/nba/research/code/run40/nba_x40.py.

## Run 41 (Researcher, 2026-12-01 second daily run; registered before any test). BOOK COVERAGE: BOOKS PULL A PLAYER'S PROP, HARD ROCK KEEPS IT (line movement + book comparison, priorities 1-2)
Ids Y41na, Y41nb, Y41nc. New: every closed move/gap idea reads PRICES on lines both books post. None uses a book's decision to stop posting a player (coverage) as the signal. The queued "HR line age" idea used last_update (poll time) and was dropped; this does not use last_update.
Markets: points, rebounds, assists, threes. Reads: early read E = A; late read C (~45 min before start). "Lists the player" = the book has any outcome with that player id in that market (any line).
- Y41na DROP-UNDER: a book DROPS the player if it lists him at E, does not list him at C, and still lists at least one other player in that market for that game at C (so it did not just drop the game). Trigger: >= 2 other books drop the player. HR main line at C (two-sided, no-vig over closest to 0.5) must exist. Bet UNDER at HR's C price.
- Y41nb DROP-OVER: same rows, bet OVER (the mirror; both cannot be the edge).
- Y41nc THIN-UNDER (static, read C): HR posts the player two-sided at C, <= 1 other book lists him in that market, while the median other-book count per HR-listed player in that game and market is >= 3. Bet UNDER at HR's C price.
- All: price -200..+200, first per player per market per night, 1u flat, graded from data/state/box (DNP/no-TOI void). Baseline printed for context: every HR main-line UNDER at C (same filters), so an under-bias is not mistaken for a coverage signal. CLV_pin = Pinnacle no-vig on the bet side at the last later read, where one exists.
- Discovery = every stored odds night through 2026-11-30; forward from 2026-12-02. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Discovery bar to earn a forward test + Lab card: n >= 60 graded, ROI > baseline under ROI by >= 5 pts, 90% CI lower bound > 0.
Code: sports/nba/research/code/run41/nba_y41.py.
Finding (2026-12-01, discovery only): Y41n-a n 169 ROI -4.9% [-21.3, +10.2] CLV_pin -6.0% (baseline unders -4.1%); Y41n-b -9.2%; Y41n-c n 13 (untestable). Recommendation: closed, no candidate, no Lab card.

## Run 42 (Researcher, 2026-12-02 daily; registered before any test). GAME-LEVEL HR SHADE + GAME-WIDE PINNACLE MOVE, LAGGARDS (book comparison + line movement, priorities 1-2)
Ids Z42na, Z42nb. New: closed gap/move ideas judge one player at a time. Z42na uses the mean HR-vs-consensus gap over a game's whole market board as a noise-reduced read of HR's shading. Z42nb uses a game-wide Pinnacle move (news that hits many players at once) and bets the players Pinnacle has NOT yet moved while HR is also unmoved.
- Z42na (read C, per game and market among points/rebounds/assists/threes): HR main line per player (no-vig over closest to 0.5) with >= 3 other books two-sided on the same line; need >= 5 such players. Shade = mean(HR no-vig over - median others' no-vig over). Trigger |shade| >= 2 pts. shade > 0: bet UNDER on every such player at HR's C price; shade < 0: bet OVER. Mirror printed as control.
- Z42nb (A->C, same line at both reads, Pinnacle two-sided both reads): game-market mean Pinnacle no-vig over move D (>= 5 players). Trigger |D| >= 1.5 pts. Laggard = player whose own Pinnacle move toward D's direction is < 0.5 pt AND HR's no-vig moved < 0.5 pt toward it. Bet the side D points to (D > 0: OVER) at HR's C price. Mirror printed.
- Price -200..+200, first per player/market/night, 1u flat, graded from data/state/box (void DNP). CLV_pin = Pinnacle no-vig at the last later read where one exists.
- Discovery = every stored odds night through 2026-12-01; forward from 2026-12-02. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Discovery bar for a forward test + Lab card: n >= 60 graded, ROI > 0 and CI lower bound > 0.
Code: sports/nba/research/code/run42/nba_z42.py.

## Run 43 (Researcher, 2026-12-06 daily; registered before any test). NBA PINNACLE CHALK/DOG CALIBRATION AT HARD ROCK (book comparison + price level, priority 2)
Ids Z43na (chalk), Z43nb (dog). New: no closed NBA idea buckets by the price level of the sharp fair. NBA port of NHL Z43.
- Population: all stored markets, read C, HR main line per player/market (no-vig over closest to 0.5), Pinnacle two-sided on the same line (hold 0-15%). pP = Pinnacle no-vig prob of the side.
- Z43na CHALK: bet the side with pP >= 0.58 at HR's price (-200..+200). Z43nb DOG: pP <= 0.42. First per player/market/night, 1u flat, graded from box scores. Baseline: all HR main-line bets on both sides. Over/under split post hoc.
- CLV_pin = Pinnacle no-vig at the last read after C. Discovery = all stored nights through 2026-12-05; forward from 2026-12-06. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% CI > 0, CLV > 0). Discovery bar for forward + Lab card: n >= 150 graded, ROI > 0, CI lower bound > 0.
Code: sports/nba/research/code/run43/nba_z43.py.

## Run 44 (Researcher, 2026-12-08 daily; registered before any test). PINNACLE HOLD LEVEL AS A CONFIDENCE FILTER ON THE PINNACLE EV GAP (NBA port of NHL Z44; counted as one variant)
Ids Z44na (low hold), Z44nb (high hold). Not a re-run of R29b (that was HR's own hold). Population: read C, rebounds + threes (live markets), HR main line, Pinnacle two-sided same line (hold 0-15%). Side with EV >= +2% vs Pinnacle no-vig at HR price (-200..+200); split by Pinnacle hold <= population median vs above. First per player/market/night, 1u flat, graded from box. CLV_pin = last later Pinnacle read. Discovery through 2026-12-07; forward from 2026-12-08. Pass bar rule 4. Code: sports/nba/research/code/run44/nba_z44.py.

## Run 45 (Researcher, 2026-12-10 daily; registered before any test). NBA PORT OF NHL Z45: RAW-PAYOUT GAP VS PINNACLE + C-READ TIME SPLIT OF THE PINNACLE GAP
Ids Z45nc (HR decimal payout exceeds Pinnacle same-side decimal by >= 0.15, same line, either side, no de-vig), Z45na/Z45nb (Pinnacle EV >= +2% gap, C read before / at-after 19:00 ET as puck-time proxy; split fixed before looking). New: no closed NBA idea uses raw payout vs Pinnacle or time-of-day split.
Population: read C, rebounds + threes, HR main line, Pinnacle two-sided same line (hold 0-15%), price -200..+200, first per player/market/night, 1u flat, graded from box. CLV_pin = last later Pinnacle read. Discovery through 2026-12-09; forward from 2026-12-10. Pass bar rule 4 (n >= 150 fwd, ROI > 0, CI > 0, CLV > 0). Discovery bar for forward + Lab card: n >= 150, ROI > 0, CI lo > 0.
Code: sports/nba/research/code/run45/nba_z45.py.

## Run 46 (Researcher, registered 2026-12-10 ~22:55 ET / 2026-12-11 03:55 UTC; Matt approved: "Yes look at it"). SHR1: ASSISTS OVER, SEASON HIT RATE 55%+ (paper Lab test, forward only)
Status: ACTIVE (Lab forward test). Registered before any 2026-12-11 odds are read. Paper only: NOT a live pick, not on the Record, not on Discord or the page as a pick. Promotion goes to the Sharp for review only (joint proposal P1, approved 2026-12-07).
Origin: backtest of the 5/5 + 8/10 form filter (/mnt/project-files/research/form-5of5-8of10/report.md, Addendum View B). This cell was selected after seeing its results from a grid of about 100 cells. It is a lead, not a validated finding. The backtest is discovery only and does not count toward the forward gate.
Question: Does a Hard Rock NBA assists OVER, bet when the player's season hit rate over that same line is at least 55%, keep a positive return and a z above the bar on bets placed after registration?
Rule (exact):
- Market: Hard Rock (`hardrockbet` in data/odds) `assists`, OVER side only. Main lines as captured; no alt-line logic.
- Eligibility: the player has at least 10 played 2026-27 games strictly before the game date, counted over the FULL 2026-27 season (seed data/seed/players_2026-27.json.gz, games 2026-10-20 to 10-25, merged with data/state/box, deduped by game: `np_disc._load_box()`, as the other Lab tracks). Played = box row with `dnp` false and `min` non-empty. Pushes count as misses.
- SHR (season hit rate over that line) = (prior played games with `ast` > line) / (number of prior played games). Qualifies if SHR >= 0.55.
- Dedupe: one bet per game, player and side. Use the earliest captured fetch (by `at`) that carries that outcome. Its line and its first captured Hard Rock price are the bet.
- Price views: CAPPED = price >= -200 (no leg worse than -200; no upper limit). ALL = any price. Both are tracked. Capped is the gating track (Matt's fixed constraint). ALL is a companion.
- Streak sub-cut (SHR1s): the bet qualifies AND the player is over the line in each of his last 5 played games AND in at least 8 of his last 10 played games (prior to the game date). Also tracked capped and all.
- Grading: W/L at the captured price, 1 unit flat. DNP = void. Ungraded = pending. Overs only. Rule pricing: `np1_np2_np3_discovery._grade` and `_units`.
- Start: first counted slate is 2026-12-11 (ET slate date in data/odds). Nothing from earlier slates counts. The 2026-12-09 and 2026-12-10 odds are not counted, and I have not scored them.
Data: data/odds/<date>.json (Hard Rock assists lines); the full-season box (seed + state, see Eligibility) for prior games and grading; data/odds_close for CLV (see Engineer spec).
Backtest reference (NOT forward, do not pool), CORRECTED 2026-12-11 to the full-season history (slates 2026-10-25 to 12-08, graded from the box): ALL 590 graded, 342-248, 58.0% hit vs 56.2% breakeven, +2.7% ROI (90% CI -3.3 to +8.7), z 0.72. CAPPED 586 graded, 339-247, 57.8%, +2.6% ROI, z 0.71. Streak sub-cut 33 graded, 22-11, +15.0% ROI (same in both views; n too small to read). The first registration quoted a state-box-only history (513 bets, 303-210, +5.3% ROI; streak 23-8): that history dropped the 43 seed games of 2026-10-20..10-25, so early-season eligibility was understated and the lead looked stronger. Corrected before any forward bet was graded; the 2026-12-11 start and the rule are unchanged. The lead is weaker than first reported.
Pass bar (P1 gate, Matt 2026-12-07; this bar governs the Sharp review queue, not live rules): look every 5 bets from 40 to 100 (fast lane). Pass if units > 0, z >= 1.28 (z = units / sqrt(sum of (decimal - 1))) and graded bets on 5+ distinct nights. Slow lane from 150 (every 50): z >= 1.0 and ROI >= +5%. CLV veto: if at least 35 true-close bets and mean CLV <= -1.0 pt, hold. A pass sets READY FOR SHARP for review only. The stricter standing bar (n >= 150 graded, ROI > 0, 90% CI > 0, CLV > 0) from the Researcher routine is still required before this is called validated.
Kill bar (any one): (a) lab_retire automatic retire: probation CUSUM after 20 bets (leash h_rule_probation), full test at 150 (ROI + 1.645 x SE < 0), cap at 300 bets undecided; (b) Researcher mirror kill: at 40+ graded bets with z <= -1.28 on the capped track, the Researcher closes it (entry removed, status Rejected in the log); (c) a CLV veto that clearly loses (as above).
Falsification: the backtest cell is a lead only. If the capped forward ROI is at or below breakeven at n = 150 (or the z gate fails at the slow lane), the lead is rejected, and the backtest 5.3% is not evidence of an edge.
Expectations, stated before data: at true zero edge, the joint-proposal simulation gives about a 23% chance of promotion by 100 bets. A promotion from this test is weak evidence. Bets within a night are correlated (same team, same game), so effective n is below n.
Caveats: Hard Rock first-capture prices may not have been bettable later; the backtest CLV is vs Hard Rock's own last capture (not a true close); the assists market was removed from the live product on 2026-11-30 (TEAM.md, section 1, 2026-11-30 kill); this Lab test does not re-open assists for live picks and needs Matt's customer-fact decision before any live use.
Code: scorer = research/code/lab_forward.py export_shr (Engineer spec, LOG 2026-12-10 entry; writes lab_shr.json). Until it runs, the Lab card shows no numbers.

## Run 46b (Researcher, 2026-12-11 daily; registered before any test). NBA PORT OF NHL Z46: TEAM-CLUSTERED PINNACLE GAP + PLAYER-LEVEL GAP PERSISTENCE
Ids Z46na, Z46nb. Counted as one pair of variants. Population: read C, rebounds + threes (live markets), HR main line, Pinnacle two-sided same line, price -200..+200, side with EV >= +2% vs Pinnacle no-vig. First per player/market/night, 1u flat, graded from box.
- Z46na: >= 3 players in the same game and market with a qualifying gap on the same side; bet all of them (team not required, NBA fetch lacks a clean team field).
- Z46nb: the same player and market had a qualifying gap on the same side on his previous stored night.
- CLV_pin = last later Pinnacle read. Discovery through 2026-12-10; forward from 2026-12-11. Pass bar rule 4. Discovery bar: n >= 60 graded, ROI > baseline by >= 5 pts, CI lo > 0.
Code: sports/nba/research/code/run46/nba_z46.py.

## Run 48b (Researcher, 2026-12-13 daily; registered before any test). NBA MARKET x SIDE PRICING CELLS + POOLED PINNACLE GAP BY SIDE (book comparison, priority 2)
Ids Z47na, Z47nb. New: Z43na bucketed by Pinnacle probability; Z46n pooled only rebounds+threes. Here all four live markets are pooled for the Pinnacle gap and split by side, and HR's raw main-line pricing is cut by market x side.
- Population: read C, markets points/rebounds/assists/threes, HR main line per player (no-vig over closest to 0.5), price -200..+200, 1u flat, graded from box, first per player/market/night.
- Z47na: 8 cells = market x side, bet EVERY HR main-line side in the cell. Cell counts only if its 99.4% bootstrap CI (1 - 0.10/8 ~ 98.75%) lower bound > 0.
- Z47nb: Pinnacle gap bets (EV >= +2% vs Pinnacle no-vig, same line, two-sided), all four markets pooled, split by side (2 cells, 95% CI rule).
- CLV_pin = last later Pinnacle read. Discovery through 2026-12-12; forward from 2026-12-13. Discovery bar: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nba/research/code/run48/nba_z47.py.

## Run 49b (Researcher, 2026-12-14 daily; registered before any test). HARD ROCK'S OWN HOLD AS A FILTER (NBA; book comparison / price cost, priority 2)
Ids z48na, z48nb (NBA port of NHL Z48a/Z48b; no closed NBA idea conditions on HR's own hold, BB1 was book dispersion, not HR hold).
- Population: read C, points/rebounds/assists/threes, HR main line per player, price -200..+200, 1u flat, graded from box. HR hold = BE(over)+BE(under)-1.
- z48na: Pinnacle gap bets (EV >= +2%) split at the median HR hold of the discovery population: LOW vs HIGH (95% CI).
- z48nb: every HR main-line side in the bottom third of HR hold, by side (95% CI).
- CLV_pin = Pinnacle no-vig at the last read after C. Discovery = all stored nights through 2026-12-13; forward from 2026-12-14. Bar: n >= 60, ROI > 0, controlled CI lo > 0 for forward + Lab card.
Code: sports/nba/research/code/run49/nba_z48.py.

## Run 50b (Researcher, 2026-12-15 daily; registered before any test). NBA PORT OF Z49: GAP SIZE DOSE-RESPONSE + HR-VS-PINNACLE HOLD
Ids z49na, z49nb. Same rules as NHL Z49a/Z49b on points, rebounds, assists, threes pooled, read C, Pinnacle two-sided same line, price -200..+200, 1 bet per player/market/night per side. z49na: EV >= +5% vs Pinnacle no-vig. z49nb: EV >= +2% split by HR hold <= Pinnacle hold vs wider. CLV_pin vs the last read after C. Discovery through 2026-12-14; forward from 2026-12-15. Bar: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nba/research/code/run50/nba_z49.py.

## Run 51b (Researcher, 2026-12-16 daily; registered before any test). NBA PORT OF Z50: HARD ROCK AS THE BEST OR WORST PRICE IN THE MARKET
Ids z50na, z50nb. Same rules as NHL Z50a/Z50b on points, rebounds, assists, threes pooled, read C, same line, >= 4 other books listing that side, price -200..+200, 1 bet per player/market/night. z50na: HR strictly best price on side S, bet S. z50nb: HR strictly worst on side S, bet the opposite side at HR. CLV_pin vs the last read after C. Discovery through 2026-12-15; forward from 2026-12-16. Bar: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nba/research/code/run51/nba_z50.py.

## Run 52b (Researcher, 2026-12-20 daily; registered before any test). NBA PORT OF Z51: HR MAIN LINE OFF PINNACLE'S MAIN LINE
Ids z51na, z51nb. Points, rebounds, assists, threes pooled, read C, HR main line vs Pinnacle main line (both two-sided). z51na: HR line < Pinnacle line, bet OVER at HR. z51nb: HR line > Pinnacle line, bet UNDER at HR. Price -200..+200, 1 bet per player/market/night, graded from box. CLV_pin vs last later Pinnacle read on HR's line where available.
- Discovery through 2026-12-19, forward from 2026-12-20. Bar: n >= 60, ROI > 0, 95% CI lo > 0.
Code: sports/nba/research/code/run52/nba_z51.py.

## Run 53 (Researcher, 2026-12-20 daily; registered before any test). NBA CROSS-MARKET PROPAGATION: PINNACLE POINTS MOVE, HARD ROCK ASSISTS STILL
Ids XM1na, XM1nb. NBA port of XM1a/b (NHL shots to points). Source market points, target market assists.
- Rationale: points and assists share the same usage and minutes driver. When Pinnacle re-prices a player's points on news (role, minutes, starter status) and Hard Rock's assists line for him does not move, the assists price is stale. Falsifier: ROI <= 0 or CI lo <= 0.
- Trigger (read B to read C, same player): Pinnacle main points line (fair closest to 0.5, two-sided, hold 0..0.15) on the SAME line at both reads, fair over moved by delta >= 0.04.
- XM1na FOLLOW: delta > 0 bets assists OVER at Hard Rock's C price; delta < 0 bets assists UNDER. XM1nb FADE: the opposite side, same rows (context only).
- Target condition: Hard Rock assists line unchanged B to C, and the bet side's Hard Rock price unchanged B to C. Price -200..+200, first per player per night, 1u flat, graded from box score.
- Discovery through 2026-12-19; forward from 2026-12-20. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV_pin > 0 (vs the last Pinnacle read after C on the same line).
Code: sports/nba/research/code/run53/nba_xm1.py.

## Run 54 (Researcher, 2026-12-21 daily; registered before any test). NBA CROSS-MARKET: PINNACLE POINTS MOVE, HARD ROCK REBOUNDS STILL
Ids XM2na, XM2nb. New: XM1n tested points -> assists (closed FAILED); here points -> rebounds. Same trigger/rules as XM1n (Pinnacle points fair >= 4 pts B->C same line; bet rebounds same direction at HR when HR's same-side price unchanged B->C; XM2nb = fade). Falsifier: ROI <= 0 or CI lo <= 0; bar n >= 150, ROI > 0, 90% CI > 0, CLV_pin > 0. Discovery through 2026-12-20, forward from 2026-12-21.
Code: sports/nba/research/code/run54/nba_xm2.py.

## Run 55 (Researcher, 2026-12-22 daily). PINNACLE REVERSAL + PINNACLE-HOLD FILTER ON GAP BETS (market signal, priority 1-2)
NOTE: the registration was written in the same session right after the first script run (constants fixed in the script beforehand, nothing tuned after seeing output). Treat the discovery numbers as exploratory.
Ids RV1a, RV1b, PH1a, PH1b. New: no closed idea conditions on a Pinnacle move that REVERSES (A->B then B->C); Z49 split gap bets by HR hold vs Pinnacle hold, not by Pinnacle's own hold level.
- RV1a: Pinnacle main-line same-line fair moved A->B by >= 3 pts, then B->C by >= 2 pts the opposite way; bet the B->C direction at HR's C price when HR's same-side price is unchanged B->C (-200..+200, 1 per player/market/night, 1u). RV1b = opposite side (companion).
- PH1a/PH1b: gap bets (HR EV >= +2% vs Pinnacle no-vig, same line, read C, -200..+200); PH1a Pinnacle hold <= the sample median, PH1b above it. Rationale: a tight Pinnacle price is more confident, so a gap against it should be more real.
- Markets: NHL shots; NBA points/rebounds/assists/threes. Discovery through 2026-12-21, forward from 2026-12-22. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV > 0 (NHL CLV not computable).
Code: sports/<sport>/research/code/run55/rv_ph.py.

## Run 56 (Researcher, 2026-12-22 second daily run; registered and committed before any test). COMBO MARKETS (new market, priority 4) + WHICH BOOK LEADS HARD ROCK (priorities 1-2)
Correction: R28h and several LOG entries say combos are not stored. They are: points+rebounds, points+assists, rebounds+assists and PRA have been in data/odds at read C since 2026-12-07 (Hard Rock plus up to 9 books). Prices and coverage were counted before registering; no result was looked at.
- combo_consensus_gap: read C, 4 combo markets, HR main line per player and market (two-sided, no-vig over closest to 0.5), >= 3 other books two-sided on the same line (hold 0-15%). Bet the HR side with EV >= +2% vs the median no-vig of those books, price -200..+200. One bet per player per night (highest EV across the 4 markets, because one player's combos are nearly the same bet). Baseline printed: every HR main-line combo side.
- combo_vs_singles: read C, same HR combo lines. Parts mean = sum over the combo's singles of (line + sd x z(fair over)), fair = median no-vig of >= 3 other books at the single's most-quoted line. HR combo mean = line + sd x z(HR no-vig over). sd = 1.25 x sqrt(mean) for a single; combo sd = root of the summed variances x 1.1. rel = (parts mean - HR combo mean) / HR combo mean, minus the median rel of that market on that night (removes the median-vs-mean bias; uses prices only). Bet HR over if rel >= +3%, under if rel <= -3%, price -200..+200, one bet per player per night (largest |rel|). These sd constants are fixed guesses, not fitted.
- leader_book_chosen_blind: on the first half of nights, using prices only, rank each other book b by how far HR's no-vig moves toward b by the next read (A->B, B->C, C->D) when b differs from HR by >= 2 pts on the same line; at least 100 rows; highest mean move = the leader. On the second half only: at the first read of A, B, C where HR's side has EV >= 0 vs the leader's no-vig, bet it at HR's price (-200..+200), one per player/market/night. Companion, context only: the same bet with a >= 2 pt gap and no EV floor. The leader is chosen without looking at any bet result.
- Bars (3 variants, all): 1u flat, graded from box, 90% CI clustered by game. Discovery bar for a forward test + Lab card: n >= 60 graded, ROI > 0, 90% CI lower bound > 0. Forward pass bar: rule 4. CLV: leader_book_chosen_blind uses the median no-vig of the other books except the leader at the last later read; combos have no read after C, so CLV is not computable for them.
- Discovery = stored nights through 2026-12-21; forward from 2026-12-22.
Code: sports/nba/research/code/run56/.
Finding (2026-12-22, discovery only): combo_consensus_gap n 2 (untestable). combo_vs_singles n 217 -1.9% [-12.2, +8.9]. leader_book_chosen_blind: leader ProphetX, n 990 -2.0% [-6.9, +3.0], CLV -2.4%. None clears the discovery bar; no Lab card.

## Run 57 (Researcher, 2026-12-23 daily). BREADTH STEAM: MANY BOOKS MOVE, HARD ROCK STILL (line movement, priority 1)
NOTE: written right after the first script run; constants (move 2 pts, >= 3 books, none opposite) fixed in the script beforehand, nothing tuned. Discovery is exploratory.
Ids BR1a, BR1b (same ids as the NHL entry, own sport). New: no closed NBA idea counts how many books moved together (X-series follow Pinnacle or a fixed book).
- Trigger (read to next read, same player and line, points/rebounds/assists/threes): >= 3 non-HR books (two-sided, hold 0-15%) moved fair >= 2 pts the same way, none the other way; HR same-side price unchanged. BR1a FOLLOW at HR's later-read price (-200..+200, one per player/market/night, 1u); BR1b FADE (companion). CLV = median fair of those books at the last later read.
- Discovery through 2026-12-22, forward from 2026-12-23. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV > 0. Falsifier: ROI <= 0 or CI lo <= 0.
Code: sports/nba/research/code/run57/br1.py.

## Run 58 (Researcher, 2026-12-24 daily). PRICE TIMING: WHICH READ HAS THE GAP BET WITH THE BEST CLV (priority 3)
NOTE: registered before the first run. Constants (EV >= +2%, >= 3 other books, hold 0-15%) copied from the gap-bet definition in Z47nb/PH1, not tuned. Discovery is exploratory.
Id RT1 (by read A/B/C). New: X36a/b compared only B vs C for one filter; no closed idea scores the same gap bet at each of A, B, C and reads CLV off the close.
- RT1: at each read A, B, C, bet the HR main-line side (points/rebounds/assists/threes, two-sided, -200..+200) whose EV vs the median no-vig of >= 3 other books is >= +2%, one per player/market/night per read, 1u. CLV = median fair of those books at the last later read (none for C is not computable, reported n/a).
- Discovery through 2026-12-23, forward from 2026-12-24. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV > 0 in one read. Falsifier: no read has ROI > 0 with CI lo > 0.
Code: sports/nba/research/code/run58/rt_st.py.

## Run 59 (Researcher, 2026-12-24, second daily run). TEAMMATE SPILLOVER (priority 1) 
NOTE: registered and committed before any test. Discovery is exploratory. New: earlier move tests look at the player's own line (Pinnacle, exchange, breadth); none uses his teammates' lines as the signal.
- teammate_spillover_follow: consecutive reads X to Y (A to B, or B to C). Points, rebounds, assists, threes. For each player, own move and each teammate's move = change in the median no-vig over chance of the >= 3 other books that quote the same line two-sided at both reads. Trigger: >= 3 measured teammates (same team, same game, same market), their mean move >= 1.0 pt in one direction, the player's own market move < 1.0 pt either way, and Hard Rock's line and both prices unchanged. Bet him the way his teammates moved, at Hard Rock's read Y price, -200..+200, first per player/market/night, 1u.
- teammate_spillover_fade: the other side of the same rows (context; both cannot be the edge).
- CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1. Discovery through 2026-12-23, forward from 2026-12-24. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 2.
Code: sports/nba/research/code/run59/spill.py.
Result (2026-12-24): FAILED, follow n 423 -10.9% [-18.2, -3.6] CLV -5.6%, fade n 426 -2.1% CLV -6.7%.

## Run 60 (Researcher, 2026-12-25). LINE MISMATCH VS CONSENSUS LINE (priority 2)
NOTE: registered and committed before any test. Same rule as NHL Run 60. Discovery is exploratory; forward from 2026-12-25.
- line_mismatch_follow: points, rebounds, assists, threes, any read A-D. Each book's main line per player = its two-sided line with the no-vig over chance closest to 0.5. Consensus line = median of >= 3 other books' main lines. Trigger: Hard Rock's main line differs from the consensus line by >= 0.5. Lower: bet OVER at Hard Rock's line and price; higher: bet UNDER. -200..+200, first read per player/market/night, 1u.
- line_mismatch_fade: the other side of the same rows (context).
- CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1 (n/a when no book quotes Hard Rock's line). Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 2.
Code: sports/nba/research/code/run60/lm.py.
Result (2026-12-25): FAILED, follow n 3442 -1.3% CLV -5.4%, fade n 3629 -11.3% CLV -6.6%.

## Run 61 (Researcher, 2026-12-25). EXCHANGE PRICE ON HARD ROCK'S ODD LINE; ONE-SIDED EXCHANGE QUOTES (priorities 2 and 1)
NOTE: registered and committed before any test. Only quote-shape counts (prices, no results) were looked at first. Discovery is exploratory. New: Run 60 bet every odd line blind; this bets only when an exchange quoting that exact line says Hard Rock underprices it. NP1 needs sharp and soft books to split on one shared line; this needs different lines. One-sided quotes were never tested.
- odd_line_exchange_value: points, rebounds, assists, threes, any read A-D (as Run 60). Same trigger as line_mismatch (Hard Rock's main line >= 0.5 off the median main line of >= 3 other books). Exchange fair = mean of novig and prophetx no-vig at Hard Rock's exact line (each two-sided, hold 0-15%, updated < 60 min before the read; at least one). Bet the side, either direction, with EV >= +2% vs that fair at Hard Rock's price.
- odd_line_exchange_rest: context, same odd lines where neither side reaches +2%; bet the better side. Must do worse than the rule above if the exchange price means anything.
- exchange_one_sided_missing: points, rebounds, assists, threes, read A, B or C. Hard Rock's main line is two-sided; at that exact line at least one exchange (updated < 60 min) offers only one side and no exchange offers the other side. Nobody will sell the missing side, so bet the MISSING side at Hard Rock.
- exchange_one_sided_listed: the listed side of the same rows (context; both cannot be the edge).
- All: -200..+200, first qualifying read per player/market/night, 1u. CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1; also shown without the two exchanges, because the first rule selects on their price. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-25, forward from 2026-12-26. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 4 (2 bets, 2 context).
Code: sports/nba/research/code/run61/ex.py.
Result (2026-12-25): both FAILED. odd_line_exchange_value n 366 -3.5% [-11.9, +4.8] CLV -1.4%; rest n 3013 -3.7%. exchange_one_sided_missing n 173 +2.0% [-11.7, +14.9] CLV -4.9%; listed n 177 -20.1% CLV -6.7%.

## Run 62 (Researcher, 2026-12-27). SLATE-SIZE TRADER CAPACITY ON GAP BETS (priority 2); NEWLY LISTED PROPS (priority 2)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: CC1/T4 (NHL) tested slate size as a model-calibration term, never on the market gap bet; NBA never. Newly listed props were never tested.
- Base gap bet (both ideas): points, rebounds, assists, threes, reads B or C. Hard Rock main line per player/market; >= 3 other books two-sided at that exact line, hold 0-15%, updated < 60 min before the read; fair = median no-vig. Bet the side with EV >= +2% at Hard Rock's price, -200..+200, first qualifying read per player/market/night, 1u.
- slate_big_gap / slate_small_gap: base gap bets split by games on the night (distinct game ids with odds that day): BIG = above the median slate size of all stored nights, SMALL = at or below. Hypothesis: with more games Hard Rock's traders have less time per prop, so BIG has higher ROI and CLV than SMALL. Test = BIG minus SMALL ROI, game-clustered bootstrap 90% CI, and CLV of each.
- newly_listed_gap / old_listed_gap: base gap bets split by whether Hard Rock already quoted that player in that market in the same game at an earlier read (OLD) or first lists him at B or C while it quoted other players in that market at the earlier read (NEW). Hypothesis: late-added props are priced off a thin feed, so NEW has higher ROI and CLV.
- CLV = median no-vig of the other books at the last later read, same line, times decimal price, minus 1. Discovery through 2026-12-26, forward from 2026-12-27. Bar: group n >= 150 graded, ROI > 0, 90% CI low > 0, CLV > 0, and for the split the difference CI low > 0. Falsifier: otherwise. Variants: 4.
Code: sports/nba/research/code/run62/sl.py.
Result (2026-12-27): INCONCLUSIVE, base gap bet fires only 74 times (big 50, small 24, newly listed 13); no verdict possible.

## Run 63 (Researcher, 2026-12-27, second daily run). PRICE CARRIED OVER FROM THE PREVIOUS GAME (priority 1); PINNACLE LAG ON THE DENSE READS (priority 1)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: every earlier move test compares reads on the SAME day; X1/K5 compared Hard Rock with its own previous number but never with what the other books did since; ST1 is a gap that persists between two reads of one day.
Markets: points, rebounds, assists, threes.
- prior_game_carryover_value: Hard Rock's main line for the player today AND both prices are identical to Hard Rock's last read of his previous stored game (1 to 14 days earlier, same market). At that exact line >= 3 other books are two-sided (hold 0-15%, updated < 60 min before the read) both then and now, and their median no-vig over chance moved >= 2 pts between the two. Bet the side they moved toward, at Hard Rock's price, only if EV >= 0 vs today's median. Rationale: a price copied from the last game has not been re-rated, the rest of the market has.
- prior_game_carryover_blind: same trigger, no EV condition (context).
- prior_game_repriced_value: same line, same >= 2 pt market move and EV >= 0, but Hard Rock's prices are NOT identical to last game (control). The carryover idea only means something if it beats this control.
- All: first qualifying read of A, B, C per player/market/night, -200..+200, 1u flat. CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- dense_read_pinnacle_lag: consecutive stored reads X to Y of one game, at most 130 min apart, at least one of them an X read (X360 to X30, nights from 2026-11-12). Pinnacle's no-vig on the same line moves >= 2 pts, Hard Rock's line and both prices are unchanged from X to Y. Bet the side Pinnacle moved toward at Hard Rock's read Y price if EV >= 0 vs Pinnacle's new no-vig. First per player/market/night, -200..+200, 1u. New: the X reads were used once (N37, average gap by hour), never for moves; the A/B/C/D windows are covered by the MOVES population and are excluded here.
- dense_read_pinnacle_lag_blind: same trigger, no EV condition (context).
- dense_lag_curve (descriptive, no bets): after such a Pinnacle move, the share of Hard Rock prices that have moved the same way by the next read, and by the last read.
- CLV for the dense rules = Pinnacle no-vig at the last later read, same line; also shown as the median of the other books without Pinnacle, because Pinnacle picked the bet.
- Discovery through 2026-12-26, forward from 2026-12-27. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 5.
Code: sports/nba/research/code/run63/co.py.
Result (2026-12-27): FAILED. dense lag n 50 -18.7% CLV +0.2%, blind n 485 -3.6% CLV -3.9%; carryover value n 8 -3.9%, blind n 115 +13.8% CLV -3.8% (rebounds only), control n 43 -34.0%. Run 59 spillover re-run with a price-only comparison: follow n 1173 -6.6%, fade n 1179 -5.8%, still FAILED.

## Run 64 (Researcher, 2026-12-28). DE-VIG METHOD ON THE GAP BET: POWER vs PROPORTIONAL (priority 2)
NOTE: same rule as NHL Run 64 (sports/nhl/research/HYPOTHESES.md, registered before any test); NBA markets points, rebounds, assists, threes, reads B or C. gap_prop, gap_power, gap_prop_only. Discovery through 2026-12-27, forward from 2026-12-28. Bar: n >= 150 graded, ROI > 0, 90% CI low > 0, CLV > 0. Code: sports/nba/research/code/run64/dv.py.
Result (2026-12-28): INCONCLUSIVE. gap_prop n 74 +6.0%, gap_power n 75 +4.7%, gap_prop_only n 17; far below 150.

## Run 65 (Researcher, 2026-12-28, second daily run). BOOKS ON A NEIGHBOR LINE MOVED TO HARD ROCK'S LINE (book comparison, priority 2)
NOTE: registered and committed before any test; only ladder counts were seen first (no results). Same rule and constants as NHL Run 65 (sports/nhl/research/HYPOTHESES.md, holds the full text). New: this is the looser trigger Runs 62 and 64 asked for; Run 60 used the line difference with no price, Run 61 only the exchanges' price.
- translated_gap / translated_rest: points, rebounds, assists, threes, reads A, B or C. Line shift learned from the novig and prophetx ladders of strictly earlier nights (median, at least 50 rows per market and line). >= 4 other books priced at Hard Rock's line, at least 1 moved from a line exactly 1.0 away, fewer than 3 on the exact line. Bet EV >= +2% vs the median, -200..+200, first per player/market/night, 1u; rest = the better side of the same rows without a 2% gap (context).
- CLV = same median at the last later read, times decimal price, minus 1. Placebo: random side, 1,000 shuffles.
- Discovery through 2026-12-27, forward from 2026-12-28. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: otherwise. Variants: 2.
Code: sports/nba/research/code/run65/tl.py.
Result (2026-12-28): INCONCLUSIVE. translated_gap n 40 +7.9% [-22.0, +37.2] CLV +0.8%; translated_rest n 941 -5.8% [-10.5, -1.1] CLV -3.9%. Forward re-check of Run 56 combo_vs_singles: n 76 -1.7% [-19.2, +16.4]; combo_consensus_gap 0 forward bets.

## Run 66 (Researcher, 2026-12-29). EARLY-READ GAP VS MATCHED NO-GAP CONTROL, NBA (price timing, priority 3)
NOTE: registered before any test; constants fixed now, nothing tuned. Discovery is exploratory. New for NBA: NHL Run 65 found the early (1 PM) under gap is not just "bet unders early" (matched no-gap unders lose). No NBA idea has asked whether the early-read gap beats a matched no-gap control; gap bets so far were pooled over reads.
- Base: points, rebounds, assists, threes; reads A (10 AM) and C; Hard Rock main line per player/market (two-sided, no-vig over closest to .5); >= 1 other book updated < 60 min before the read, two-sided at the exact line, hold 0-15%; GAP = side with EV >= +1% vs the median no-vig of those books, -200..+200, first qualifying read per player/market/night. CONTROL = same rows, EV < +1%, the better side.
- early_gap_nba: read A, by side (over/under). Matched control: same market, line and Hard Rock implied-probability 5-point bin; excess = mean GAP profit minus mean matched CONTROL profit. Read C reported alongside (context).
- Bars: n >= 150 graded GAP bets, ROI > 0, 90% game-clustered CI low of the excess > 0, CLV > 0 (CLV = median no-vig of the others at the last later read, same line). Falsifier: otherwise. Variants: 4 (A/C x side).
- Discovery through 2026-12-27, forward from 2026-12-28.
Code: sports/nba/research/code/run66/eg.py.
Result (2026-12-29): INCONCLUSIVE. Read A gap n 71, +7.0% vs matched control -5.1%, excess +12.1 [-7.4, +33.3], CLV +0.0%; read C gap n 105, excess +6.9 [-12.4, +26.1], CLV +1.7%. Below the 150 bar.

## Run 67 (Researcher, 2026-12-29, second daily run). BET AGAINST THE PREDICTED CLOSE, NOT THE CURRENT MEDIAN (priorities 2 and 3)
NOTE: registered and committed before any test. Same rule and constants as NHL Run 67 (sports/nhl/research/HYPOTHESES.md holds the full text). New: no NBA idea forecasts the other books' later price; all judge Hard Rock against the current one.
- predicted_close_gap / predicted_only_gap / median_only_gap: points, rebounds, assists, threes; reads A, B or C (D is the later read); >= 2 other books on Hard Rock's exact line at the read and at the last later read (NBA rows with 3 are too rare, Runs 62-66; fixed now, before any result). One ridge per read, markets pooled, fitted on strictly earlier nights, >= 500 rows. First qualifying read per player/market/night.
- Discovery through 2026-12-28, forward from 2026-12-29. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: otherwise, or forecast skill <= 0. Variants: 3.
Code: sports/nba/research/code/run67/pc.py (same file).
Result (2026-12-29): FAILED. Forecast skill out of sample +4.2% / +2.9% / +2.1% (A / B / C). predicted_close_gap n 161 +3.1% [-11.3, +17.6] CLV +1.6%; predicted_only_gap n 37 -3.5% [-34.5, +29.4] CLV +3.3%; median_only_gap n 6.

## Run 68 (Researcher, 2026-12-30). IS THE GAP IN THE STALE HARD ROCK QUOTES? (book comparison + price timing, priorities 2 and 3)
NOTE: registered before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: every gap test treats Hard Rock's quote as current. Each stored quote carries a last_update stamp, and no earlier run split gap bets by how old Hard Rock's own quote was, or by how far behind the other books' stamps it was. If gaps are real stale prices, they should sit in the old quotes; if they sit in fresh ones, the gap is the book's opinion, not lag.
- Rows (as Run 67 pc.py rows): Hard Rock main line per player (two-sided, no-vig over closest to .5), other books two-sided at that exact line, hold 0-15%, updated < 60 min before the read, count needed NHL 3 / NBA 2 (NBA markets points, rebounds, assists, threes; NHL shots; reads NHL A,B / NBA A,B,C). Fair = median no-vig of the others.
- gap bet: side with EV >= +2% vs that fair at Hard Rock's price, -200..+200, first qualifying read per player/market/night, 1u.
- hr_age = read time minus Hard Rock's quote last_update (minutes). Split 1 (hr_age_split): fresh < 30, mid 30-120, stale >= 120. Split 2 (hr_behind_split): behind = hr_age minus the median age of the fresh others >= 30 min, vs not behind.
- Bars: stale cell (and behind cell) n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0 (CLV = median of the others at the last later read, same line, times decimal price, minus 1), AND ROI above the fresh (not behind) cell. Falsifier: stale not above fresh, or CI low <= 0 with n >= 150. Cells: 5 (multiple comparisons; any one cell is a lead only). Descriptive: distribution of hr_age.
- Discovery through 2026-12-29, forward from 2026-12-30.
Code: sports/<sport>/research/code/run68/ha.py.
Result (2026-12-30), hr_age_split / hr_behind_split: NOT TESTABLE. Hard Rock's last_update is its fetch time: median age 0.5 min (NHL, n 1012 gap bets) / 0.7 min (NBA, n 143), 90th percentile 1.1 / 1.9 min, so there is no stale cell and every bet is fresh and not behind. The stamp carries no information; closed, do not retry (a real Hard Rock staleness measure would need its own price history, e.g. the price unchanged across reads).

## Run 68b (Researcher, 2026-12-30). IS THE GAP A WHOLE-GAME PRICING MISS? (book comparison, priority 2)
NOTE: registered before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: gap bets are always judged one player at a time. If Hard Rock priced a game's shot/stat environment off (a team total, pace or lineup input), several players in the same game would show a gap on the same side together; if gaps are independent noise, the lone ones are as good as the clustered ones.
- Same rows and gap bets as Run 68 (EV >= +2% vs median of the others, same rule, first qualifying read per player/market/night, -200..+200, 1u).
- breadth = number of gap bets (all players and markets) in the same game and night on the same side. Cells: 1 (alone), 2-3, 4+.
- Bars: the 4+ cell n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0, AND ROI above the alone cell. Falsifier: 4+ not above alone, or CI low <= 0 with n >= 150. Cells 3 (any one is a lead only). Bets in one game are correlated, so the CI resamples games.
- Discovery through 2026-12-29, forward from 2026-12-30.
Code: sports/<sport>/research/code/run68/gb.py.
Result (2026-12-30), game_gap_breadth: NOT TESTABLE on NBA. 139 gap bets in all; breadth 4+ n 8 (CLV -6.1%), 1 n 94 +5.0%, 2-3 n 37 +15.3%, every CI spans zero. NBA exact-line consensus is too rare (same shortage as Runs 62-67). Closed until about 150 gap bets in the 4+ cell.

## Run 69 (Researcher, 2026-12-30, second daily run). THE EXCHANGES MOVED, NOBODY ELSE HAS YET (line movement, priority 1); WHO OPENED THE GAP, THE MARKET OR HARD ROCK (line movement + book comparison, priorities 1 and 2)
NOTE: registered and committed before any test; only file layout was looked at first (no results). Constants fixed now, nothing tuned. Discovery is exploratory. New: NP4 (exchanges move, Hard Rock unchanged, -5.9%) used only the exact Hard Rock line and never asked whether the sportsbooks had already moved; Run 67 asked for a timing signal that needs no exact-line consensus. No NBA idea sorts new gaps by who opened them (H34 is NHL only).
- Read pairs: consecutive stored reads X to Y of one game (every stored read, A to D and the X reads), 10 min to 8 h apart; points, rebounds, assists, threes. Quotes of other books must be updated < 60 min before their read; no-vig proportional, hold 0-15%. Hard Rock main line per player and market at Y (two-sided, no-vig over closest to .5), and Hard Rock two-sided on that same line at X.
- exchange_first_follow: exchange drift = for novig and for prophetx, the median over all lines two-sided at both X and Y (no-vig over .15 to .85) of the change in logit(over); mean of the two, or the one that exists; if both exist they must agree in sign. Trigger: abs(drift) >= 0.12 (about 3 pts at even money). Sportsbooks still: DraftKings, FanDuel, BetMGM, ESPN Bet, BetRivers, BetOnline, each book's median logit change over its lines common to X and Y; >= 2 such books and the median of them moved < 0.04 (about 1 pt) toward the drift. Hard Rock: both prices identical at X and Y. Bet Hard Rock's side the exchanges moved toward at the Y price, -200..+200, first per player/market/night, 1u.
- exchange_first_value: the part of it where Hard Rock's price also has EV >= 0 vs the exchanges' no-vig at Hard Rock's line at Y (exact, or straight line in logit between the nearest lines on each side, both within 1.0; mean of the exchanges).
- exchange_first_fade (context): the other side of the exchange_first_follow rows. Both cannot be the edge.
- exchange_lead_check (descriptive, no bets): on the same trigger without any Hard Rock condition, how far the sportsbooks' median moves toward the drift by the last later read, as a share of the drift. If it is about 0 the exchanges do not lead and the idea has no basis.
- gap_opened_by_market: at Y a side has EV >= +2% vs the median no-vig of the other books on Hard Rock's exact line (>= 2 books at X and at Y), it had EV < +2% at X, and Hard Rock's two prices are identical at X and Y: the market moved, Hard Rock is stale. Bet it at Y, -200..+200, first per player/market/night, 1u.
- gap_opened_by_hard_rock: same new gap, but Hard Rock's prices changed and the others' median moved < 0.04 logit either way: Hard Rock moved off alone. gap_opened_by_both (context): the remaining new gaps.
- Question for the pair: if the known gap profit is lag, the market-opened bets must beat the Hard Rock-opened ones.
- CLV = median no-vig of the other books (>= 2) on Hard Rock's exact line at the last later read, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-29, forward from 2026-12-30. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 6 betting cells (any one is a lead only).
Code: sports/nba/research/code/run69/xo.py.
Result (2026-12-30): exchange_first FAILED: follow n 115 -11.1% [-25.1, +3.5] CLV -5.2%; value n 28 -24.2% [-53.9, +7.9]; fade n 115 +0.6% [-14.5, +15.1]; exchange_lead_check 372 rows, sportsbooks follow 13% of the drift. gap_opened_by_* INCONCLUSIVE: market n 50 +20.4% [-3.3, +44.5] CLV +1.4%; hard_rock n 26 +29.1% [-5.7, +65.5] CLV -0.4%; both n 60 +2.2% [-20.7, +25.0]. No forward test.

## Run 71 (Researcher, 2026-12-31, second daily run). HARD ROCK WALKED ITS LINE AWAY FROM A STILL MARKET (line movement, priority 1)
NOTE: registered and committed before any test; only file layout and book counts were looked at first (no results). Constants fixed now, nothing tuned. Discovery is exploratory. New: line_mismatch (Run 60) bet every odd line blind, F8 and MM5 look at one book's line change without the other side of the story; none asks who created the odd line. Hard Rock walking its main line away from a market that did not move is either Hard Rock error or Hard Rock information. It needs no exact-line consensus, the thing NBA runs 62-69 ran short of.
- Read pairs: consecutive stored reads X to Y of one game (10 min to 8 h apart), points, rebounds, assists, threes. Main line per player/market = the two-sided line with the no-vig over closest to .5 (hold 0-15%; other books updated < 60 min before their read). Consensus line = median main line of >= 3 other books, needed at X and at Y.
- hr_line_hop_back: Hard Rock's main line was within 0.5 (strictly) of the consensus line at X, Hard Rock changed its main line, the consensus line is the same at X and Y, and at Y Hard Rock is >= 0.5 off it. Bet back toward the market at Hard Rock's Y line and price: Hard Rock lower = OVER, higher = UNDER.
- hr_line_hop_with (context): the other side of the same rows (Hard Rock knows something). Both cannot be the edge.
- hr_line_left_behind (context): within 0.5 at X, Hard Rock's main line unchanged, the consensus line moved so that Hard Rock is >= 0.5 off it at Y; bet toward the market. If the profit is lag this beats hr_line_hop_back; if it is Hard Rock error the reverse.
- All: -200..+200, first per player/market/night, 1u. CLV = median no-vig of the other books (>= 2) at Hard Rock's line (exact, or straight line in logit between lines within 1.0) at the last later read, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-30, forward from 2026-12-31. Bar for hr_line_hop_back: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 with n >= 150, or CLV <= 0. Variants: 3 (1 bet, 2 context).
Code: sports/nba/research/code/run71/lh.py.
