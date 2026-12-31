# HYPOTHESES.md: every idea, registered before it is tested

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| H1 | 2026-10-19 | v2.0 as config (over-hold de-vig, 0.7 blend, edge 0-0.05, 1.5/2.5, caps) | 2025-26 shots -45 | -2.7% n3918 (capped -6.1%) | failed |
| H2 | 2026-10-19 | rule A (over-hold, 0.7 blend, edge >= 0, all lines) | same | -1.4% n4774 | failed |
| H3 | 2026-10-19 | v1.0 | same | n3 | n/a |
| H4 | 2026-10-19 | blind unders 1.5+2.5, -200..+120 | same | -6.3% n13427 | failed |
| H5 | 2026-10-19 | model vs book log loss | same | model worse (0.6832 vs 0.6814) | failed |
| WF1-11 | 2026-10-19 | 11 families / 156 variants: rest/B2B, opp suppression, line subsets, TOI trend, PP role, edge band, price band, fitted blend, saves (2 models) | walk-forward Nov-Feb | all negative, best -0.2% | failed |
| LB1 | 2026-10-19 | v2 + team on back-to-back (frozen) | lockbox Mar-Apr | +2.4% n268, CI -6.8..+11.4 | noise (lockbox look #1) |

## Run 2 (Researcher, 2026-10-19). Registered before any of these were tested.
Common to all: Hard Rock posted price at the -45 min snapshot (5-min grid, as item 19), price >= -200 (plus money any),
1u flat, regulation + OT, void no TOI, push on tie, game-clustered bootstrap. BE = break-even of the Hard Rock price.
Walk-forward test months Nov, Dec, Jan, Feb (train = all earlier months incl. Oct); lockbox Mar 1+ untouched until frozen.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| R1 | 2026-10-19 | **Hard Rock vs other books (stale/off-market line), shots.** Same snapshot, same player, same line. Each other book with both sides: proportional de-vig. Consensus fair = mean over other books. Primary: >= 2 other books, bet the Hard Rock side with consensus fair - BE >= 0.02. No model. Variants (counted): T in {0, .01, .02, .03, .04} x min books {1, 2} x consensus {mean, median} = 20; walk-forward picks the variant with the best train ROI (min n 50) | new pull: player_shots_on_goal, up to 10 books incl. hardrockbet, -45 min, stratified game sample | no bets possible: 0 of 100 probed lines had any HR side at or above consensus fair (see R1-probe) | dropped (untestable) |
| R2 | 2026-10-19 | **Model flaws fixed, then edge.** Walk-forward logistic on every listed two-way line: logit P(over) = a_line + b*logit(proportional-de-vig book) + c*logit(model p_over). Bet side with p - BE >= T, T in {.01,.02,.03} (3 variants) | shots45_lines (existing) | best T=.03 -0.4% n47; T=.01 -5.4% n188 (bets only in Nov); book weight 0.66-0.91, model 0.13-0.47; log loss = book | failed |
| R3 | 2026-10-19 | **Market-implied residuals.** Walk-forward L2 logistic: logit P(over) = a_line + b*logit(prop book) + features known before the game: L5 and L10 SOG mean minus line, season-to-date SOG/game minus line, L10 over-rate at this line, TOI L5 minus season, position, home, team B2B, opponent SOG-against L10, book price band. Bet side with p - BE >= T, T in {.01,.02,.03} (3 variants). Plus a residual table by each feature (descriptive, train months only) | shots45_lines + NHL boxscores (existing) | T=.01 -5.6% n1567 [-9.7,-1.8]; .02 -5.9% n906; .03 -8.5% n500; features add nothing (log loss worse than book 3 of 4 months) | failed |
| R4 | 2026-10-19 | **Hard Rock alt shots ladder vs its own main line.** Fit each player's SOG distribution (negative binomial, dispersion fitted on training months) to the main line's proportional-de-vig fair over; price every alt rung (X+); bet a rung whose model-from-main-line fair - BE >= T, T in {.02,.04} (2 variants). No player model | new pull: player_shots_alternate (only if the probe shows Hard Rock posts it historically) | all 4,676 rungs -12.3% (NB model predicted -12.9%: tails priced as modelled, heavy vig); T=.02 -47% n9, T=.04 n4 | failed |
| R5 | 2026-10-19 | **Sides/totals: Hard Rock vs other books.** As R1 on h2h and totals (same line), one snapshot per game day before the first game; consensus = mean proportional de-vig of other books; bet HR side with consensus - BE >= T, T in {.01,.02,.03} (3 variants per market) | new pull: featured markets, only if credits remain after R1 | not pulled: probe shows HR at or worse than the field on team totals, alt totals, BTTS | dropped |
| R6 | 2026-10-19 | **Game script (shots).** Walk-forward L2 logistic: logit P(over) = a_line + b*logit(prop book) + c*strength diff + d*strength diff x is-D, strength diff = team minus opponent goal differential per game in 2025-26 games before the date (0 if < 5 games). Bet side with p - BE >= T, T in {.01,.02,.03} (3 variants). If walk-forward ROI > 0, R6b repeats it with Hard Rock's moneyline (featured h2h, paid) | shots45 + boxscores | T=.01 -15.4% n337; .02 -14.5% n169; .03 -19.3% n81 | failed |
| R7 | 2026-10-19 | **Teammate absence (shots).** Same logistic with c*absent_sog = sum of 2025-26 SOG/game of teammates who played >= 5 of the team's last 10 games but not its last game (knowable pre-game), and d*absent_sog x player's own SOG share. T in {.01,.02,.03} (3 variants) | shots45 + boxscores | T=.01 -13.6% n235; .02 -13.9% n186; .03 -9.6% n139 | failed |
| R8 | 2026-10-19 | **1.5 overs at plus money (low-volume shooters' tails).** Found while screening R4 (looked at Oct-Feb outcomes: 1.5 lines with fair over < .44 hit 2+ at 47.9%, n 144), so Nov-Feb is NOT clean for it. Rule: bet over 1.5 when Hard Rock over price >= +100. Variants: price >= +100 / >= +110 / >= +120 (3). Clean test = lockbox only, once, if Nov-Feb ROI > 0 with n >= 300 | shots45 | >=+100 +0.0% n780; >=+110 +6.4% n293 [-4.8,+17.6] (in-sample, n<300); >=+120 +11% n77 | not a candidate (post-hoc, n<300, CI spans 0) |
| R1-probe | 2026-10-19 | R1 frequency check (prices only, no results): Hard Rock vs 8-9 other books (Pinnacle, FD, DK, MGM, Caesars, ESPN, BetRivers, BetOnline) on 4 snapshots (1 PM x2, -70 min, -45 min), shots 62 lines + points/assists 38 lines: **0 lines where any Hard Rock side beats the other books' de-vigged consensus (T = 0)**; best -0.014. Hard Rock copies the market and keeps ~3.5 pts per side. R1 untestable (no bets) and structurally empty at these times; R5 (featured) not pulled for the same reason (team totals/alt totals/BTTS probe: Hard Rock worse than the field on longshots) | probe pulls | 0 bets | dropped |
| R4b | 2026-10-19 | **Stale alt ladder.** Same -45 snapshot: when Hard Rock's alt rung at the main line's own point pays MORE than the main over (alt price > main over price), bet that alt rung. Variant R4b2: in that case also bet every higher rung with EV >= 0 under NB tails from the main fair (r fitted on training months). 2 variants. Probe example: Forsling main O1.5 +120, alt 1.5 +145 | new pull: player_shots_alternate, HR only, the 104 pre-lockbox games that have 1 PM prices | ~1% of player-games (13 of 1,348); test n10 +40.8% [-2.5,+95.6] = luck: mean EV vs HR main fair -0.2%; R4b2 -21.8% n18 | failed (no mechanical edge) |
| R10 | 2026-10-19 | **Follow Hard Rock's own move (under-reaction to news).** Lines with a 1 PM and a -45 price at the same point: if proportional fair over moved by >= d between 1 PM and -45, bet the side it moved toward at the -45 price. d in {0.005, 0.02, 0.04} (3 variants). Same-point line changes (1.5 -> 2.5) counted as a move toward the over/under by line direction, bet at the new line | shots13 + shots45 (existing, 104 pre-lockbox games) | d=.005 -8.0% n210; .02 -14.1% n76; .04 -11.3% n25 | failed |
| R11 | 2026-10-19 | **Saves vs the shots props (cross-market, no player model).** Implied shots against = sum over the opponent's listed skaters of NB mean (r 20) solved from each Hard Rock shots line's proportional fair, scaled by a ratio fitted on training months (team SOG / listed sum). Walk-forward logistic: logit P(saves over) = a + b*logit(saves book fair) + c*(scaled implied SA - saves line)/sqrt(line). Bet side with p - BE >= T, T in {.01,.02,.03} (3 variants) | saves45 + shots45 (existing) | T=.01 +2.0% n42 [-24,+27]; .02 n6; feature weight ~0 and flips sign | failed (no signal, n tiny) |

Run 2 count: 25 variants tested (R2 3, R3 3, R4 2, R4b 2, R6 3, R7 3, R8 3, R10 3, R11 3; R1's 20 had no bets, R5 not pulled).
Expected false positives at 5%: ~1.25. Positives seen: R4b n10, R8 +6.4% n293 (post-hoc), R11 n42: all n < 300, CIs span 0.
Cumulative variants all runs: 181. Lockbox looks: still 1.

## Run 3 (Researcher, 2026-10-19 PM). Registered before any of these were tested.
Brief: stop polishing the shots model; attack Hard Rock as a retail book (market-vs-market, local bias, structure, timing).
Probes before registering (prices only, no results, 50 credits): featured h2h/totals/spreads, 10 books, 2025-11-18 22:30Z and
2025-12-09 17:00Z. Findings that shaped the pull: `hardrockbet_fl` returns nothing historically (only `hardrockbet`); Hard Rock has
no h2h_3_way or 1st-period totals historically (probe 641); at 17:00Z next-day games have no Hard Rock price, at 22:30Z most do,
so one 22:30Z snapshot per game day gives every game a LATE price (same-day games, ~0.5-4.5 h before puck) and an EARLY price
(next-day games, ~24-28 h before). Pull: featured h2h, 10 books (hardrockbet + pinnacle, draftkings, fanduel, betmgm,
williamhill_us, espnbet, betrivers, fanatics), 22:30Z every game day Oct 7 - Apr 16 (~1,650 credits).
Common: consensus fair = mean of proportional de-vig fair over the OTHER books with both sides at that snapshot (>= 3 books);
Pinnacle fair = Pinnacle alone de-vigged. EV = fair x decimal(Hard Rock price) - 1. Hard Rock price must be >= -200. h2h graded
on the final result incl. OT/shootout (NHL final score). 1u flat, game-clustered bootstrap. Walk-forward folds Nov, Dec, Jan, Feb
reported per variant; lockbox (Mar 1+) only for a frozen variant positive Nov-Feb with n >= 300, once.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| S1 | 2026-10-19 | **Moneyline stale vs the market, LATE price.** Same-day games (puck 0.25-6 h after the snapshot). Bet the Hard Rock side whose EV >= T. T in {0, .01, .02} x fair in {consensus, Pinnacle} (6 variants) | featured h2h pull (1,102 games late) | Hard Rock ML = consensus within 0.5 pts (mean abs fair gap); EV >= 0 on 0.13% of sides (cons) / 0.31% (Pinnacle); 99th pct EV -1.2%. T=0: n2 / n5; T>=.01: n0-1 | failed (no bets) |
| S1e | 2026-10-19 | **Same, EARLY price (timing).** Next-day games (puck 18-34 h after the snapshot), same 6 variants. Plus descriptive: does Hard Rock's early-to-late move lag the consensus move (regress HR late-early on consensus late-early)? | same (685 games early) | EV >= 0 on 0.5% of sides; T=0 n5 / n3, T>=.01 n0. Hard Rock's early-to-late move tracks consensus (slope 0.94, corr 0.92); early gap does not predict consensus moving toward Hard Rock (slope -0.23) | failed (no bets; no timing lag) |
| S2 | 2026-10-19 | **Florida local bias.** Descriptive: d = Hard Rock fair(team) - consensus fair(team), late price, for FLA and TBL sides vs every other team (game-clustered CI). Bets: S2a every FLA/TBL opponent ML at Hard Rock (late, >= -200); S2b same only when that price's EV vs consensus >= -0.01 (2 variants). n ~150 games, so it can never reach the n >= 300 lockbox bar alone: a shading finding would go forward-only | same | Shading tiny: FLA +0.12 pts (90% -0.00..+0.25; 4th of 32 = Hard Rock makes FLA slightly dearer), TBL -0.15 pts (cheaper). Overround FL games 4.36% vs 4.39%. S2a n86 +0.5% [-19.7,+20.6], Nov-Feb n70 -12.9%, mean EV -4.2%; S2b n0 | failed (no local bias worth a cent) |
| S3 | 2026-10-19 | **Moneyline calibration (favourite-longshot) at Hard Rock.** Walk-forward logistic: logit P(win) = a + b*logit(consensus fair) + c*home, fit on months before m; bet Hard Rock side with p - BE >= T, T in {.01, .02, .03} (3 variants) | same | Consensus slightly overconfident in sample (slope 0.77-0.89) but out of sample: T=.01 -0.1% n187 [-15,+17]; .02 -5.5% n76; .03 +15.7% n22 | failed |
| P1 | 2026-10-19 | **Correlated parlays (structure), same-team shots overs.** Every pair of teammates' two-way shots OVER lines at the -45 snapshot (each leg >= -200), parlay paid at the PRODUCT of Hard Rock decimal prices (what a product-priced parlay would pay). Report ROI, joint hit vs product of fair (lift), and the break-even same-game-parlay price. No fitting | shots45 (existing) | n40,338 pairs -9.9% [-12.6,-7.2]; lift x1.03 (joint 27.2% vs 26.3% independent); needs a price 1.107x the product to break even | failed |
| P2 | 2026-10-19 | Same, teammates' UNDER pairs | shots45 | n40,445 -15.2%; lift x0.98 (teammates' unders slightly anti-correlated) | failed |
| P3 | 2026-10-19 | Same, OVER pairs from opposing teams (same game) | shots45 | n44,377 -11.5%; lift x1.02 | failed |
| P4 | 2026-10-19 | Goalie saves OVER + each opposing skater's shots OVER (same game, -45) | saves45 + shots45 | 168 games, n2,052 pairs -1.9% [-12.6,+8.3]; lift x1.13; Nov-Feb -4.0% | failed |
| P5 | 2026-10-19 | Goalie saves UNDER + each opposing skater's shots UNDER | saves45 + shots45 | 168 games, n2,055 pairs +4.3% [-5.6,+14.4]; Nov-Feb n1,676 +4.6% [-6.7,+15.7]; folds +1.1/+7.8/+8.8/-14.9; lift x1.21; placebo (goalie leg paired with another game's skaters) -11.5% sd 2.0, so the correlation is real (~16 pts). Only pays if Hard Rock's same-game parlay pays >= 0.95x the product of the singles, which no API shows (SGP engines usually price this link). No lockbox look: price unverifiable and lockbox has only ~56 saves games (no power) | structural lead, not a candidate |
| P6 | 2026-10-19 | 3-leg same-team shots OVERS (every triple) | shots45 | n75,722 triples -13.9%; lift x1.06 | failed |
| S6 | 2026-10-19 | **Schedule spots on the moneyline (free data).** Walk-forward L2 logistic on late-price games: logit P(home win) = a + b*logit(consensus fair) + c*home on 2nd night of a back-to-back + d*away on a back-to-back + e*(home rest days - away rest days, capped +-3), all from the NHL schedule before the game. Bet Hard Rock side with p - BE >= T, T in {.01,.02,.03} (3 variants). Registered after S1-S3 and P1-P6 were run | featured h2h pull + NHL schedule | T=.01 -3.8% n364 [-13.7,+5.5]; .02 -2.5% n272; .03 -3.5% n202; Feb -32 to -65% | failed |
| S7-probe | 2026-10-19 | **Saves: Hard Rock vs other books (prices only).** 15 random Nov-Feb games that have Hard Rock saves at -45: re-pull player_total_saves at the same -45 timestamp with 9 other books. Count Hard Rock sides whose EV vs the other books' de-vigged consensus (same point only) >= 0. If >= 10% of sides, a full test is queued; else saves joins R1 (no stale prices). NOTE: a script error meant this row was committed just AFTER the pull ran, but before any of the pulled prices were looked at | new pull, 140 credits (14 games) | 22 Hard Rock goalie lines vs 2-5 books (Pinnacle, DK, MGM, ESPN, FD): every one of 44 sides EV < 0 (mean -6.6%, best -5.0%) | dropped (no stale prices; saves joins R1) |

Run 3 count: 26 variants tested (S1 6, S1e 6, S2 2, S3 3, P1-P6 6, S6 3) + 1 price-only probe (S7). Expected false positives at 5%: ~1.3.
Positives seen: S1/S1e n <= 5, S3 T=.03 n22, P5 +4.6% (CI spans 0, unbettable price). Cumulative variants all runs: 207. Lockbox looks: still 1.
Raw pulls: research/data/hist_addon_2026-10-19_h2h_saves.tgz (featured h2h 10 books 22:30Z x 167 game days + 2 featured probes + 14 saves games; no key).

## Run 4 (Researcher, 2026-10-19 PM). SHOTS ON GOAL ONLY. Registered before any of these were tested.
Note (CEO, 2:40 PM): written ~12:55-1:15 PM by run 4, which was cut off by a session restart at 2:34 PM before committing or producing any result file; committed now, unchanged, before the resumed run tests anything.
Matt: "Use the historical to try different ideas, not different markets." No new historical odds pulls. Free NHL data fetched to
scratch (code: research/code/r4/fetch_rest.py): team per-game logs 2024-25 + 2025-26, skater per-game SOG/TOI 2024-25, skater
realtime (missed + blocked attempts) and TOI/PP TOI 2025-26, plus the cached 2025-26 boxscores. Every feature for a line dated d
uses only games dated < d (2024-25 always allowed: it is all before). Moneyline = run 3's 10-book h2h pull (consensus = mean
proportional de-vig of the 9 non-Hard Rock books), using the latest snapshot taken at or before that game's shots -45 snapshot.
Common: shots45_lines, every two-way Hard Rock line (all points), proportional de-vig fair = f, side price >= -200, 1u flat,
regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic tests (L2 = 2, Newton as R3):
logit P(over) = a + a15*[line 1.5] + a35*[line >= 3.5] + b*logit(f) + feature terms; fit on all months before the test month;
bet a side when p - BE >= T, T in {.01, .02, .03} (3 variants). Folds Nov, Dec, Jan, Feb reported; lockbox (Mar 1+) untouched
unless a frozen variant is positive Nov-Feb with n >= 300 (look #2 would need one-sided p < 0.05/2 = 0.025). Placebo for any
positive variant with n >= 300: shuffle the feature(s) within date x line, rerun, 200 times.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| K1 | 2026-10-19 | **Arena scorekeeper factor.** For arena = home team H: ratio = mean total SOG (both teams) in H's prior home games / mean in H's prior road games (2024-25 + 2025-26 before d); logA = n/(n+30) x log(ratio), n = H's prior home games. Logistic terms c1*logA + c2*logA*[player on the road team] (3 variants). Plus K1r rules (2 variants): road players' OVER in the 5 arenas with the highest prior logA (>= 0); road players' UNDER in the 5 lowest (<= 0). Descriptive: corr of 2024-25 vs 2025-26 arena ratio | free NHL team logs + shots45 | T=.01 -13.7% n153 [-25.2,-2.7]; .02 -9.4% n59; .03 n9 (bets Nov only). K1r-over -1.7% n747 [-6.8,+3.5] folds -5.6/-10.2/+8.0/+12.4 (n35); K1r-under -5.8% n832 [-12.3,+0.5]. Arena ratio 2024-25 vs 2025-26 corr 0.11 (not persistent) | failed |
| K2 | 2026-10-19 | **Market-implied game script.** pw = consensus win prob of the player's team. Terms c1*(pw - .5) + c2*(pw - .5)*[D]. Lines with no moneyline snapshot before the shots snapshot are dropped (3 variants) | h2h addon + shots45 | 0 bets at every T: max p - BE per fold +0.008/-0.018/-0.015/-0.004; weights ~0 (game script already in the price) | failed |
| K3 | 2026-10-19 | **Player-level persistent mispricing.** For each player, prior Hard Rock lines (date < d, OK): res = [actual > line] - f. Term c1*sum(res)/(n + 10) + c2*same*[D] (3 variants) | shots45 | T=.01 -12.6% n240 [-22.7,-3.1]; .02 -14.0% n58; .03 n8 (Nov only); weight flips sign by fold | failed |
| K4 | 2026-10-19 | **Distribution shape.** Player VMR (var/mean of SOG per game, 2024-25 + prior 2025-26, shrunk 20 games toward his position's VMR from the training months). Market assumed to use the position VMR: solve mean m so NB(m, var = m x VMR_pos) gives P(X > line) = f; p_shape = P(X > line) under NB(m, var = m x VMR_player) (Poisson if VMR <= 1.01). Term c*(logit p_shape - logit f) (3 variants) | NHL logs + shots45 | T=.01 -10.2% n287 [-19.5,-1.8]; .02 -2.1% n135; .03 -2.5% n31 (Nov only); shape weight negative every fold (-0.02..-0.07) | failed |
| K5 | 2026-10-19 | **Last-game overreaction.** z = (last game SOG - mean of his earlier prior games) / sqrt(that mean); dl = line - his previous Hard Rock line (0 if none). Terms c1*z + c2*dl (3 variants). K5r rules (2 variants): UNDER when last game SOG >= line + 3; OVER when last game SOG = 0 and his prior mean >= line | NHL logs + shots45 | T=.01 +0.0% n246 [-8.7,+9.0] (Nov -0.5 n176, Dec +1.4 n70); .02 -3.8% n55; .03 -0.2% n49. K5r-under -9.1% n616 [-15.3,-2.3]; K5r-over -2.8% n1024 [-7.5,+1.9] folds -6.0/-2.7/+0.8/-6.9 | failed |
| K6 | 2026-10-19 | **Price selection, fixed rules (no fit).** Lines 1.5 + 2.5 only: a overs >= +100; b overs >= +110; c overs >= +120; d unders >= +100; e unders >= +110; f 2.5 overs >= +110; g walk-forward selector = whichever of a-f had the best ROI on all months before the test month (n >= 50). 7 variants. NOTE a-c contain R8's 1.5 overs, already seen in Nov-Feb (not clean); only the lockbox is clean for them | shots45 | a -6.7% n2855; b -7.4% n2008; c -8.9% n1390; d -9.1% n4563; e -10.6% n3471; f -9.7% n1739; g (picked d,d,d,a) -8.9% n4408. every fold of every rule negative | failed |
| K7 | 2026-10-19 | **Gradient boosting on the market + rich prior-only features.** LightGBM binary, init_score = logit(f) (learns the residual from the book), features: logit f, line, D, home, logA, pw (NaN if none), K3 residual, K4 shape term, K5 z and dl, L5/L10/season SOG minus line, TOI L5 minus season, PP TOI per game L10, team SF L10, opp SA L10, rest days team/opp, B2B team/opp, travel (previous game in another arena), K9 attempts term, n prior. Params: 7 leaves, min 200 per leaf, lr .03, L2 10, feature fraction .8, rounds by early stopping on the last 25% (by date) of the training rows (max 400), then refit on all training rows. EV-threshold variant K7s: T chosen in {.01, .02, .03, .05} by ROI on that inner 25% split (n >= 30, else .03). Plus fixed T in {.01, .02, .03, .05} for transparency. 5 variants | all above | Log loss vs book by fold: Nov 0.6831 vs 0.6817 (worse), Dec/Jan/Feb equal (early stopping 1-17 rounds = nothing learned). T=.01 -11.0% n76; .02 -36.9% n12; .03 n2; .05 n0; K7s -11.0% n76 (Nov only) | failed |
| K8 | 2026-10-19 | **Selection: top-k per night** from K7: each date, the k highest-EV (p x decimal - 1) K7 sides with EV > 0, k in {1, 3, 5} (3 variants) | K7 | top1 -9.0% n29; top3 -7.8% n86; top5 -7.9% n138 (EV > 0 sides only in Nov) | failed |
| K9 | 2026-10-19 | **Shot attempts surplus (own idea).** From 2025-26 realtime logs before d: att = SOG + missed + blocked attempts per game (last 20 games), conv_pos = position SOG/attempt from training months; term c*(att x conv_pos - SOG per game, same 20 games) (expected SOG from attempts minus his real SOG; book may price from SOG only). 3 variants | NHL realtime + shots45 | T=.01 -14.3% n237 [-24.3,-4.8]; .02 -18.5% n150; .03 -13.8% n107 (Nov-heavy). Weight positive every fold (+0.04..+0.08 std) = real but far too small to beat the hold | failed |
| K10 | 2026-10-19 | **PP1 deployment change (resumed run, own idea; registered after K1-K9 were run, before K10 was built).** From 2025-26 NHL time-on-ice logs before d: pp_l3 = his mean PP TOI (min) over his last 3 games; pp_base = mean over his games 4-20 back (needs >= 5, else term 0). dPP = pp_l3 - pp_base. Terms c1*dPP + c2*dPP*[D] (3 variants) | NHL toi logs + shots45 | T=.01 -7.7% n534 [-14.4,-0.8] folds -7.7 (n457)/+2.0 (n46)/-22.8 (n31)/none; .02 -6.5% n314; .03 -11.8% n180 | failed |
| K11 | 2026-10-19 | **Opponent shot-blocking rate (own idea; same timing).** From 2025-26 skater realtime logs before d: per team-game, team blocks = sum of its skaters' blockedShots, attempts faced = sum of the opposing skaters' totalShotAttempts; opp_blk = the opponent's blocks / attempts faced over its last 20 games (>= 5, else the training-row mean lg). lg = mean opp_blk over training rows. Terms c1*att20*(lg - opp_blk) + c2*same*[D], att20 as K9 (0 if n20 < 5) (3 variants) | NHL realtime + shots45 | T=.01 -13.2% n235 [-23.4,-3.5]; .02 -11.0% n133; .03 -20.4% n84 (Nov-heavy); weight shrinks to ~0 | failed |
| K12 | 2026-10-19 | **Linemate quality from shift charts (own idea; same timing).** Free NHL shift charts (api.nhle.com/stats/rest/en/shiftcharts, 2025-26 games before Mar 1). For each skater-game: shared seconds with each teammate skater (overlapping shifts, all strengths). Teammate rate = his SOG per 60 over his last 40 games before d (2024-25 + 2025-26 logs; >= 5 games, else skipped). LQ(game) = shared-time-weighted mean teammate rate. dLQ = LQ of his last game before d minus mean LQ over his previous 10 games before that (>= 3, else 0). Terms c1*dLQ + c2*dLQ*[D] (3 variants) | NHL shift charts + logs + shots45 | T=.01 -7.2% n369 [-15.7,+0.6] (Nov n367); .02 -5.9% n206; .03 -2.3% n101 [-17.9,+13.5]; weight +0.08 Nov then ~0.01 | failed |


Run 4 count: 46 variants tested (K1 5, K2 3, K3 3, K4 3, K5 5, K6 7, K7 5, K8 3, K9 3, K10 3, K11 3, K12 3). Expected false
positives at 5%: ~2.3. Positives seen: none with n >= 300 (best K5 T=.01 +0.0% n246). No placebo needed (rule: positive with n >= 300);
no lockbox look. Cumulative variants all runs: 253. Lockbox looks: still 1.
Why the logistic tests bet almost only in November: trained on October alone the fit is noisy; from December on, the book's
own price (b ~ 1.0) plus any of these features never moves P(over) the ~3.5+ pts needed to clear Hard Rock's hold on a side.

## Run 5 (Researcher, 2026-10-19 night, extra run). FORWARD tests on the live feed. Registered before any EV or result was looked at.
Shots on goal only (scope). Looked at before registering: file layouts only (data/odds fetch keys, one saves shadow row, lineup_history
and goalies.json shapes, git history counts). No Hard Rock-vs-consensus EV and no shots result was seen before this commit.
Scored by `research/code/fwd/score_fwd.py`, which re-scores every registered forward variant on ALL nights to date (2026-10-19 on) each
run; output `research/fwd/scores.json` + `research/fwd/scores.md`. Grading as the Record: 1u flat at the frozen read's Hard Rock price,
result = shadow `result.actual` vs line (regulation + OT as the shadow log grades), no ice time / no result = void, tie impossible (x.5).
Game-clustered bootstrap (2,000 resamples) for CI and one-sided p.
**Forward bar (fixed now, never lowered):** a variant is a CANDIDATE FOR SHARP only when n >= 300 graded bets AND ROI > 0 AND
game-clustered one-sided p < 0.05 / 15 (= 0.0033; Bonferroni over the 15 Q1 + Q2 variants below) AND CLV (bet EV vs the consensus at the
line's last pre-puck read) mean > 0. Until n >= 300 every result is reported as "too small to judge".

Common Q1 definitions. Universe: every read in `data/odds/<date>.json` that carries `others`, market `shots`, every matched player and
line where Hard Rock posts both sides; side bet only if its Hard Rock price is -200 or better. Consensus at that read, mirroring
scripts/shadow.py: each other book with both sides at the same pid + line, its own last_update < 60 min before the read, hold 0-15%;
proportional de-vig; fair = MEDIAN over those books (even count: mean of the middle two). EV(side) = consensus fair(side) x Hard Rock
decimal - 1 (unrounded). Books = number of books in that median. A line+side is bet at most once: at the FIRST read (time order) where it
qualifies, price frozen there (like the product). CLV = consensus fair(side) at the last read of that line before puck x frozen decimal - 1.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q1a-e | 2026-10-19 | **Bet Hard Rock when it beats consensus fair, >= 1 book.** EV >= X with books >= 1, any read (A, B, C). X = 0.00 / 0.01 / 0.02 / 0.03 / 0.05 (5 variants: a b c d e) | data/odds + data/shadow, 2026-10-19 on | night 1: X=0 13 bets, 10 graded 6-4 +1.7u (+17%); X=.01 7 graded +8%; X=.02 6 graded +26%; X=.03 3 graded -39%; X=.05 1 graded L. Too small to judge. **2026-10-30 (run 15): Q1b met its bar, n312 +13.4% p .0011 CLV +3.4%; to the Sharp** | forward, open (Q1b: candidate) |
| Q1f-j | 2026-10-19 | Same with books >= 4. X = 0.00 / 0.01 / 0.02 / 0.03 / 0.05 (5 variants: f g h i j) | same | night 1: 8 / 5 / 4 / 2 / 1 graded; +27% / +19% / +48% / -8% / -100%. Too small | forward, open |
| Q1k-l | 2026-10-19 | **Pinnacle alone as fair** (Pinnacle with both sides, fresh, hold 0-15%). EV vs Pinnacle fair >= X, X = 0.00 / 0.02 (2 variants) | same | night 1: X=0 11 graded 7-4 +3.0u (+28%), X=.02 6 graded +33%. Too small (p .04 is 4 games, far from .0033 and n 300) | forward, open |
| Q1m | 2026-10-19 | **Gap step 1 lookalike (no guard).** B and C reads only, books >= 4 incl. Pinnacle with Pinnacle-fair EV >= 0, median EV >= 0.03, price -200..+120 (1 variant; the product's guard and caps are NOT applied; that is the DS's Gap + Guard job, not this test) | same | night 1: 2 graded 1-1 (Killorn O1.5 +100 L, Michkov O1.5 -120 W) | forward, open |
| Q2a | 2026-10-19 | **Lineup promotion, Hard Rock unchanged -> OVER.** Lineup checks = every commit of data/state/lineups.json (git history, time = the team's `tried_at`, else commit time) on the slate date before puck. Event: a skater whose group improves between consecutive checks of his team (f3/f4/none -> f1/f2, or not pp1 -> pp1). At the first Hard Rock read after the event: if his Hard Rock over and under prices on that line are identical to his last Hard Rock read BEFORE the event, bet the OVER at that read's price (-200 or better). One bet per player per slate | data/state/lineups.json git history + data/odds + data/shadow | night 1: 2 promotions, neither had a Hard Rock line; 0 bets | forward, open |
| Q2b | 2026-10-19 | **Lineup demotion or teammate news, Hard Rock unchanged.** Same, two triggers: (i) his group worsens (f1/f2 -> f3/f4/none, or pp1 -> not pp1) -> UNDER; (ii) a teammate in his f-line or pp1 group at the previous check is listed `out` -> OVER for him. Same unchanged-price condition and pricing (1 variant, both triggers pooled) | same | night 1: 2 demotions (1 with a line: Rakell, news 8:50 PM, no Hard Rock read after it before puck); 0 bets | forward, open |
| Q2-desc | 2026-10-19 | Descriptive, no bets: for every lineup event and every stale event (shadow `stale_events`: Hard Rock unchanged while the consensus median moved >= 0.03), minutes from the news to Hard Rock's first price change and to the consensus's first move | same + goalies.json git history | night 1: 0 stale events; 4 lineup events, none followed by a read before puck, so no latency measurable; all 8 goalies confirmed by the 2 PM check (between read A and B) | forward, descriptive |

Run 5 count: 15 forward variants (Q1 13, Q2 2; Bonferroni over 15). (Fixed typo 'Q1 13 + Q2 2 = 14' after scoring; the bar was always 0.05/15.) Historical cumulative unchanged at 253. Lockbox looks: 1.

## Run 6 (Researcher, 2026-10-20 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST per-game logs fetched to scratch (research/code/r6/fetch6.py): skater summary
2024-25 + 2025-26 (SOG, team, home/road), team summary 2024-25 + 2025-26 (shots for/against), goalie summary 2024-25 + 2025-26 (starts,
saves, shots against). Every feature for a line dated d uses only games dated < d, except N2's starter identity (see N2).
Common (as run 4): shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT,
VOID = no bet, game-clustered bootstrap. Walk-forward L2 logistic (L2 = 2, extra terms standardised on the training rows):
logit P(over) = a + a15*[line 1.5] + a35*[line >= 3.5] + b*logit(f) + terms; fit on all months before the test month (Oct included);
bet the side with p - BE >= T, T in {.01, .02, .03} (3 variants each). Folds Nov, Dec, Jan, Feb reported. Placebo (shuffle the
feature(s) within date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen
variant, once, needing one-sided p < 0.05/2 = 0.025 (look #2).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| N1 | 2026-10-20 | **Team coherence of Hard Rock's player lines.** For each (game, team) at -45: m_i = Poisson mean solving P(X > line_i) = f_i for each listed player (one line per player: the line with f nearest 0.5); S = sum m_i; k = number of listed players (need k >= 4, else row dropped). E = 0.5 x (team SOG for per game over its last 20 games + opponent SOG against per game over its last 20; 2024-25 + 2025-26 before d, >= 5 each). Terms c1*(log E - log S) + c2*k. Idea: when Hard Rock's lines add up to fewer team shots than the matchup implies, its overs are cheap (and vice versa) | team logs + shots45 | T=.01 -5.4% n259 [-14.2,+3.3]; .02 +0.7% n110 [-12.8,+13.8]; .03 -1.8% n59; bets Nov-Dec only. Gap weight positive every fold (+0.07..+0.21 std) but too small to clear the hold | failed |
| N1b | 2026-10-20 | **Within-team share.** Same groups. h_i = player's SOG / his team's SOG over his last 20 games before d (2024-25 + 2025-26, games with the same team abbrev, >= 5 games, else row dropped); hs_i = h_i / sum_j h_j over the listed players; is_i = m_i / S. Term c*log(hs_i / is_i) (Hard Rock gives him a smaller share of the team total than his history -> over) | skater + team logs + shots45 | T=.01 -4.4% n109 (Nov only); .02 +34.7% n11; .03 n0. Weight ~0 and flips sign | failed |
| N2 | 2026-10-20 | **Starting goalies.** Starter = the goalie with gamesStarted = 1 in that game's goalie log (ASSUMPTION: starters are confirmed by the -45 read; this is the only same-game input and is stated as such). sv_dev = opp starter's save % over his prior games (2024-25 + 2025-26 before d), shrunk 300 shots to the training-row mean, minus that mean; opp_backup = 1 if the opp starter started < 40% of his team's 2025-26 games before d (team >= 5 games, else 0); own_backup = same for the player's own starter. Terms c1*sv_dev + c2*opp_backup + c3*own_backup | goalie logs + shots45 | T=.01 -6.1% n519 [-12.7,+0.5]; .02 +3.2% n230 [-5.7,+11.4] (Nov +1.6 n213, Dec +23.8 n17); .03 -1.9% n108. Weights small (opp sv +0.03..+0.06, own backup -0.04..-0.06) | failed |
| N3 | 2026-10-20 | **Where Hard Rock puts its vig.** hold = BE(over) + BE(under) - 1; skew = (BE(over) - f) - (BE(under) - (1 - f)) (vig loaded on the over vs the under beyond proportional). Terms c1*skew + c2*hold (does a better de-vig than proportional leave a side under-priced?) | shots45 | T=.01 -9.6% n204; .02 -19.3% n79; .03 -14.9% n13. Skew weight large and stable (+0.16..+0.34 std: proportional de-vig is slightly off) but the correction still never beats the hold | failed |
| N4 | 2026-10-20 | **Player home/road split.** From his prior games (2024-25 + 2025-26 before d): diff = SOG/g at home - SOG/g on the road (needs >= 3 of each, else 0), shrunk: diff x w/(w + 10), w = nh x nr/(nh + nr). Term c*diff x (+1 if he is home, -1 if road) | skater logs + shots45 | T=.01 -9.9% n211 (Nov only); .02 +8.8% n8; .03 n0. Weight ~0 | failed |
| N5 | 2026-10-20 | **Close game -> overtime -> more shots.** pw = consensus win prob of the player's team (run 3 h2h pull, latest snapshot at or before the shots -45 snapshot, as K2); close = 0.5 - abs(pw - 0.5). Term c1*close (K2 used pw - 0.5 linearly; this is the symmetric shape, a new variant). Lines with no moneyline snapshot dropped | h2h addon + shots45 | 0 bets at every T; weight ~0 (-0.02..+0.01) | failed |

Run 6 count: 18 variants tested (N1, N1b, N2, N3, N4, N5 x 3 T). Expected false positives at 5%: ~0.9. Positives seen: N1 T.02 +0.7% n110,
N1b T.02 n11, N2 T.02 +3.2% n230, N4 T.02 n8: all n < 300, CIs span 0. No placebo needed, no lockbox look. Cumulative historical: 271.
Forward variants unchanged at 15. Lockbox looks: still 1. Output: research/code/r6/n6_results.txt.
Script note (before scoring): N1b normalises both shares over the listed players that HAVE a history share (players with < 5 games dropped from the
group, not the whole group), as the registered 'else row dropped' reads.

## Run 7 (Researcher, 2026-10-21 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST per-game logs refetched to scratch with research/code/r6/fetch6.py (skater,
team, goalie; 2024-25 + 2025-26 through Feb 28; lockbox never fetched). Every feature for a line dated d uses only games dated < d.
Common (as runs 4 and 6): shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat,
regulation + OT, VOID = no bet, game-clustered bootstrap. Fixed rules (no fit) report all bets Nov-Feb with folds. Logistic tests:
research/code/wf.py (logit P(over) = a + a15*[1.5] + a35*[>=3.5] + b*logit(f) + standardised terms, L2 = 2, fit on all months before
the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Placebo (shuffle the feature within date x line, 200 times) for
any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/2 = 0.025.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| T1 | 2026-10-21 | **Return from absence.** missed = number of his current team's 2025-26 games (before d) played after his own last 2025-26 game for that team (0 if he played the team's last game; 0 if he has no 2025-26 game for that team, e.g. a trade or season debut). Fixed rules: T1a UNDER when missed >= 1; T1b UNDER when missed >= 3. Logistic T1c: terms c1*[missed >= 1] + c2*log(1 + missed) (3 T). 5 variants. Idea: rust and eased-in minutes after a layoff, priced off his usual line | skater + team logs + shots45 | T1a UNDER missed>=1 -13.0% n161 [-26.1,+0.0]; T1b >=3 -21.8% n95 [-38.0,-6.2]. T1c T=.01 -1.7% n322 [-10.3,+6.9]; .02 +9.8% n124 [-3.2,+24.4]; .03 +23.3% n84 [+6.6,+40.0] folds +27.6/+10.3/+23.3/+32.8 (p .0085 in-sample, ~0.18 after 21 variants; n < 300). Weight on log(1+missed) POSITIVE: returning players go OVER, the opposite of the registered idea | failed (lead: returners' overs, see queue Q7) |
| T2 | 2026-10-21 | **Star tax (retail book shades popular overs).** pts = his 2024-25 regular-season points (sum of the per-game log). Fixed rules: T2a UNDER on players in the league top 25 by pts; T2b top 50. Logistic T2c: term c*log(1 + pts + his 2025-26 points before d) (3 T). 5 variants | skater logs + shots45 | T2a top-25 UNDER -5.5% n1038 [-10.5,-0.6]; T2b top-50 -7.7% n2077; T2c T=.01 -6.4% n385, .02 -3.8% n222, .03 -2.7% n137 (Nov only). No star tax: stars' unders lose about the hold | failed |
| T3 | 2026-10-21 | **Time-zone travel.** tz of each arena (home team: ET 0, CT -1, MT -2, PT -3; UTA MT). For his team: prev = its last game before d; if it was <= 2 days before d, shift = tz(this arena) - tz(prev arena), else 0. Fixed rules: T3a UNDER when abs(shift) >= 2; T3b UNDER when shift >= 2 (flew east, lost hours). Logistic T3c: terms c1*abs(shift) + c2*shift (3 T). 5 variants | team logs + shots45 | T3a abs shift>=2 UNDER +1.5% n498 [-5.8,+8.0] (p .36); T3b east>=2 +0.5% n256; T3c T=.01 -9.4% n208, .02 -39% n20, .03 n0; weights ~0 | failed |
| T4 | 2026-10-21 | **Big-slate calibration (book attention).** slate = number of NHL games on date d (team logs, known in advance). big = [slate >= 10]. Logistic terms c1*big + c2*big*logit(f) (is Hard Rock less calibrated on crowded nights?) (3 T) | team logs + shots45 | T=.01 -11.1% n363; .02 -16.1% n274; .03 -16.8% n175 (Nov only; Oct-only fit of the slope term). Dec-Feb big-night terms ~0 | failed |
| T5 | 2026-10-21 | **New team.** new = his 2024-25 last team != r.team. g = his 2025-26 games for r.team before d. If new and g >= 3: dn = (his SOG/g with r.team this season - his 2024-25 SOG/g) x g/(g + 10), else 0. Terms c1*new*[g < 20] + c2*dn (does the book anchor to last season's role for movers?) (3 T) | skater logs + shots45 | T=.01 +1.8% n405 [-5.8,+9.3] folds -10.3/+25.2/+6.8/+22.7 (p .36); .02 +15.9% n148 [+2.4,+29.2] (p .025); .03 +16.2% n79. dn weight negative (movers who out-shoot their old rate are over-priced by the book). Placebo for T=.01: 0 of 200 shuffles >= real (mean -8.5% sd 3.1). Lockbox: see LB2 | failed (lockbox) |

Run 7 count: 21 variants tested (T1 5, T2 5, T3 5, T4 3, T5 3). Expected false positives at 5%: ~1.05. Positives seen: T1c T=.02/.03
(n124/n84), T3a/b (CIs span 0), T5 T=.01/.02/.03. Only T5 T=.01 had n >= 300 -> placebo -> frozen -> lockbox look #2: failed.
Cumulative historical variants: 292. Lockbox looks: 2 (the next look needs one-sided p < 0.05/3 = 0.0167). Output: research/code/r7/t7_results.txt.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| LB2 | 2026-10-21 | **Lockbox look #2, FROZEN before looking: T5 at T = .01** (the only run-7 variant positive Nov-Feb with n >= 300: +1.8% n405, 90% [-5.8, +9.3]; placebo 0 of 200 shuffles >= real, shuffled mean -8.5% sd 3.1). Exact rule unchanged: wf.py logistic with terms new*[g < 20] and dn, L2 2, standardised on training rows; walk-forward test months 2026-03 (train Oct-Feb) and 2026-04 (train Oct-Mar); bet side with p - BE >= .01, price >= -200. Pass = one-sided game-clustered bootstrap p < 0.05/2 = 0.025 on all lockbox bets (and ROI > 0). Lockbox logs fetched with research/code/r7/fetch_lb.py | shots45 Mar-Apr + logs | **-7.5% n179 [-18.6,+4.3], one-sided p 0.85** (Mar -7.8% n145, Apr -6.1% n34) | failed (lockbox look #2) |

## Run 8 (Researcher, 2026-10-22 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST per-game logs refetched to scratch with research/code/r6/fetch6.py (skater,
team, goalie; 2024-25 + 2025-26 through Feb 28; lockbox not fetched). Every feature for a line dated d uses only games dated < d
(start time and opponent/division are schedule facts known in advance). Common as runs 4/6/7: shots45_lines, every two-way Hard Rock
line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap.
Logistic = research/code/wf.py (a + a15 + a35 + b*logit(f) + standardised terms, L2 2, fit on all months before the test month), bet
the side with p - BE >= T, T in {.01, .02, .03} (3 variants). Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle the
feature(s) within date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen
variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| U1 | 2026-10-22 | **Template prices (untouched lines).** For each test month, count (line, over price, under price) triples over all training rows (months before); tmpl = 1 if the row's triple is one of the 3 most frequent triples for its line in training. Idea: a line posted at a default price pair was not worked by a trader, so its fair carries less information. Terms c1*tmpl + c2*tmpl*logit(f) (3 T) | shots45 | T=.01 -15.3% n147 [-26.5,-3.8]; .02/.03 -19.4% n45 (Nov only). ~15% of lines carry a top-3 triple; weights ~0 and flip sign; log loss = book Dec-Feb | failed |
| U2 | 2026-10-22 | **Start time.** et = puck time in US Eastern (from `start`). matinee = [et hour < 17]; late = [et hour >= 21] (West-coast late games). Logistic terms c1*matinee + c2*late (3 T). Fixed rule U2r: UNDER on every matinee line (1 variant). 4 variants | shots45 | T=.01 -9.0% n119; .02 -10.0% n108; .03 n0 (Nov only); weights small (+0.02..+0.05). U2r matinee UNDER -6.8% n1,141 [-12.1,-1.5] folds -2.5/-11.8/-12.7/+29.3 | failed |
| U3 | 2026-10-22 | **Opponent positional allowance.** From skater logs (2024-25 + 2025-26 before d): for the opponent O, dsh = share of the SOG its opponents' DEFENSEMEN took, over O's last 20 games (>= 5, else training-row mean); dev = dsh - mean dsh over training rows. Terms c1*dev*[D] + c2*dev*[F] (does Hard Rock price the opponent only by total shots allowed, not by who gets them?) (3 T) | skater logs + shots45 | T=.01 -10.6% n194 [-20.8,+0.5]; .02 +16.5% n31; .03 n0 (Nov only); weights ~0, sign flips | failed |
| U4 | 2026-10-22 | **Division game.** div = both teams in the same 2025-26 division (Atlantic BOS BUF DET FLA MTL OTT TBL TOR; Metro CAR CBJ NJD NYI NYR PHI PIT WSH; Central CHI COL DAL MIN NSH STL UTA WPG; Pacific ANA CGY EDM LAK SEA SJS VAN VGK). Terms c1*div + c2*div*[D] (3 T) | shots45 | T=.01 -13.0% n178 [-24.5,-2.2]; .02 -12.8% n145; .03 n3. div weight +0.04..+0.07 every fold (division games lean over) but far below the hold | failed |
| U5 | 2026-10-22 | **Player vs this opponent (retail "history vs team").** From his prior games (2024-25 + 2025-26 before d): k = games vs this opponent, m_o = his SOG/g in them, m = his SOG/g in all prior games; dev = (m_o - m) x k/(k + 5) (0 if k = 0). Terms c1*dev + c2*[k >= 3] (3 T). Fixed rule U5r: UNDER when dev >= +1.0 (the public backs a player who "owns" this team) (1 variant). 4 variants | skater logs + shots45 | T=.01 -7.3% n171; .02 -18.1% n87; .03 -18.0% n31 (Nov only); dev weight ~0, [k >= 3] +0.05..+0.06. U5r UNDER when dev >= 1: +8.5% n50 [-12.5,+29.8] (only 50 bets: almost no one 'owns' a team after shrinkage) | failed |

Run 8 count: 17 variants tested (U1 3, U2 4, U3 3, U4 3, U5 4). Expected false positives at 5%: ~0.85. Positives seen: U3 T=.02 +16.5% n31,
U5r +8.5% n50: n < 300, CIs span 0. No variant positive with n >= 300, so no placebo and no lockbox look. Cumulative historical: 309.
Forward variants unchanged at 15. Lockbox looks: still 2. Output: research/code/r8/u8_results.txt. Forward (3 nights, Oct 19-21): Q1a +7.4% n90
[-8,+24] p .23, Q1f +13.8% n70 p .14, Q1k +3.0% n74, Q2a/b 0 bets: too small to judge.

## Run 9 (Researcher, 2026-10-23 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST per-game logs fetched to scratch with research/code/r9/fetch9.py (team summary,
skater summary, team powerplay: 2024-25 + 2025-26 through Feb 28; skater timeonice + realtime 2025-26 through Feb 28; lockbox not fetched).
Every feature for a line dated d uses only games dated < d (schedule facts known in advance). Common as runs 4/6/7/8: shots45_lines, every
two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap.
Logistic = research/code/wf.py (a + a15 + a35 + b*logit(f) + standardised terms, L2 2, fit on all months before the test month), bet the
side with p - BE >= T, T in {.01, .02, .03} (3 variants). Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle the feature(s)
within date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once,
needing one-sided p < 0.05/3 = 0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| W1 | 2026-10-23 | **Penalty environment x PP role.** pps = his PP TOI per game over his last 10 games (2025-26 timeonice, >= 3 games, else 0) / his team's PP TOI per game over its last 10 games (team powerplay ppTimeOnIcePerGame, 2025-26; 0 if team PP TOI 0). opp_give = mean ppOpportunities of the opponent O's opponents over O's last 20 games (2024-25 + 2025-26, >= 5, else training mean); own_draw = mean ppOpportunities of his own team over its last 20. dev = value - training-row mean. Terms c1*pps*opp_dev + c2*pps*own_dev (does Hard Rock price PP specialists for how much PP time this matchup will bring?) (3 T) | team powerplay + timeonice + shots45 | T=.01 -6.1% n493 [-12.6,+0.6] folds -4.9/-10.7/-52.6 (n8)/none; .02 -3.4% n301 [-11.4,+4.4] (Nov n289); .03 -4.8% n184. Weight on pps*opp_give NEGATIVE and shrinking (-0.08 -> -0.03), own-draw ~0; log loss = book | failed |
| W2 | 2026-10-23 | **Hot shooter (public chases goals, book shades the over).** From skater logs (2024-25 + 2025-26 before d): g5 = goals in his last 5 games; luck = (goals/shots over last 10 games) - (goals + 0.1*100)/(shots + 100) over all his prior games (shrunk shooting %; 0 if < 5 prior games or 0 shots in last 10). Terms c1*g5 + c2*luck (3 T). Fixed rule W2r: UNDER when goals in his last 3 games >= 3 (1 variant). 4 variants | skater logs + shots45 | T=.01 -13.1% n190; .02 -36.4% n27; .03 n1 (Nov only); g5 and luck weights ~0, sign flips. W2r UNDER after 3+ goals in 3 games -4.8% n714 [-11.0,+1.3] folds -0.3/-13.6/-3.8/+3.9. No hot-hand shading | failed |
| W3 | 2026-10-23 | **New to the league (book has least information).** rook = no 2024-25 regular-season game in the skater logs (approximation: also catches vets who missed all of 2024-25 or came from Europe). g = his 2025-26 games before d. Terms c1*rook + c2*rook*[g < 20] + c3*rook*logit(f) (is Hard Rock's price less calibrated on new players?) (3 T) | skater logs + shots45 | 374 rookie lines Nov-Feb. T=.01 -9.6% n419 [-17.4,-2.1]; .02 -4.2% n195; .03 -3.5% n128 [-16.9,+10.2]. Rookie terms small (+-0.05) and unstable; Hard Rock prices new players as well as vets | failed |
| W4 | 2026-10-23 | **Rematch (home-and-home / same opponent within 3 days).** rem = his team's previous game was vs this same opponent, dated 1-3 days before d. last = his SOG in that previous game (if he played it) minus his prior mean SOG/g (all prior games before that game). Terms c1*rem + c2*rem*last (3 T). Fixed rule W4r: UNDER on rematch lines where his SOG in the first game >= line + 2 (book/public anchoring to the game everyone just saw) (1 variant). 4 variants | team + skater logs + shots45 | 139 rematch lines. T=.01 -15.1% n240; .02 -27.1% n29; .03 -28.8% n27. W4r -21.3% n21. Weights ~0 | failed |
| W5 | 2026-10-23 | **Frozen stack of already-seen small stable weights (stated: features seen before, so walk-forward here is NOT clean and only the lockbox could confirm).** Terms together: N3 skew and hold (exact run-6 definitions), U4 div and div*[D] (run 8), K9 attempts surplus att20*conv_pos - SOG per game over the same last 20 (run 4; conv_pos from training rows; 0 if < 5 games). One fit, L2 2 (3 T) | shots45 + realtime 2025-26 + skater logs | T=.01 -4.6% n615 [-10.8,+1.2] folds -11.0/-6.4/-7.8/+18.7 (n108); .02 -8.0% n262; .03 -13.3% n157. Log loss BETTER than the book Dec-Feb (0.6788 vs 0.6796, 0.6805 vs 0.6817, 0.6786 vs 0.6804): the stack is a real calibration fix (mostly the skew/de-vig term) but still loses to the hold | failed |

Forward (registered now, scored only on nights dated 2026-10-23 or later; nothing from those nights exists yet):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q6a | 2026-10-23 | Q1a bets (exact run-5 definition, as in research/fwd/scores.json) whose frozen read is pull A, nights >= 2026-10-23 | score_fwd output | | forward, open |
| Q6b | 2026-10-23 | Q1a bets whose frozen read is pull B or C, nights >= 2026-10-23 | same | | forward, open |
| Q6c | 2026-10-23 | Q1a bets on the UNDER side (any read), nights >= 2026-10-23 | same | | forward, open |
Q6 bar: as the run-5 forward bar (n >= 300 graded, ROI > 0, mean CLV > 0) with one-sided p < 0.05/18 = 0.0028 (15 + 3 forward variants).
Scored by research/code/r9/score_q6.py (reads research/fwd/scores.json after score_fwd.py runs).

Run 9 count: 17 variants tested (W1 3, W2 4, W3 3, W4 4, W5 3). Expected false positives at 5%: ~0.85. Positives seen: none (best W1 T=.02 -3.4% n301).
No placebo needed, no lockbox look. Cumulative historical: 326. Forward variants: 18 (Q6a-c added, 0 nights yet). Lockbox looks: still 2.
Output: research/code/r9/w9_results.txt. Forward (4 nights, Oct 19-22): Q1a +7.4% n153 [-5,+20] p .16; Q1k Pinnacle +11.8% n118 p .08: too small.

## Run 10 (Researcher, 2026-10-25 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST skater per-game logs fetched to scratch with research/code/r10/fetch10.py
(skater summary 2024-25 + 2025-26 through Feb 28; lockbox not fetched). Every feature for a line dated d uses only data dated < d
(day of week is a schedule fact). Common as runs 4/6-9: shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side
price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py (a + a15 + a35 +
b*logit(f) + standardised terms, L2 2, fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}.
Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle the feature(s) within date x line, 200 times) for any variant
positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| X1 | 2026-10-25 | **Book chasing its own number.** For each Hard Rock -45 line (player, date d): m = Poisson mean solving P(X > line) = f, using the player's line with f nearest 0.5 that game (as N1). prev = his most recent earlier Hard Rock game in shots45_lines (date < d, within 14 days, else no prev -> terms 0). dm = log(m_now / m_prev); z = (his SOG in that prev game - m_prev) / sqrt(m_prev). Terms c1*dm + c2*dm*z (does Hard Rock move its number too far after a big/small game?) (3 T). Fixed rule X1r: UNDER when dm >= log(1.15) and z >= 1.5 (book raised the number after a big game) (1 variant). 4 variants | shots45 | 9,867 of 10,405 lines have a prev game. T=.01 -6.2% n199 [-16.8,+4.1]; .02 +2.1% n96 [-13.9,+18.2]; .03 +9.5% n36 (Nov-Dec only). dm weight small negative every fold (-0.06..-0.02 std: Hard Rock's moves slightly overshoot) but far below the hold. X1r -1.9% n99 [-18.5,+14.9] | failed |
| X2 | 2026-10-25 | **Public nights (day of week).** sat = [date d is a Saturday]; fs = [Friday or Sunday]. Logistic terms c1*sat + c2*fs + c3*sat*logit(f) (3 T). Fixed rule X2r: UNDER on every Saturday line (retail money on overs on the big TV night) (1 variant). 4 variants | shots45 | T=.01 -8.2% n732 [-13.7,-2.5]; .02 -2.7% n99; .03 -6.1% n41 (Nov only); weights ~0. X2r Saturday UNDERS -9.9% n2,588 [-13.2,-6.9], every fold negative. No Saturday over shading | failed |
| X3 | 2026-10-25 | **Prior-season anchor (book over-trusts the current season early).** r24 = his 2024-25 SOG/g (needs >= 20 games, else terms 0); g = his 2025-26 games before d, r25 = his 2025-26 SOG/g before d (needs g >= 3, else terms 0). anc = (r24 - r25) x 20/(20 + g). Terms c1*anc + c2*anc*[D] (3 T) | skater logs + shots45 | T=.01 -15.5% n163 [-26.5,-3.7]; .02 -13.5% n75; .03 -12.4% n34 (Nov only). anc weight +0.05 stable every fold (last season still carries a little information) but nowhere near the hold | failed |

Forward (registered now, scored only on nights dated 2026-10-25 or later; Q1a has NOT been looked at by book count before this commit):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q8a | 2026-10-25 | Q1a bets (exact run-5 definition, research/fwd/scores.json) whose frozen read had books 1-3 (thin market), nights >= 2026-10-25 | score_fwd output | | forward, open |
| Q8b | 2026-10-25 | Q1a bets with books 4-5, nights >= 2026-10-25 | same | | forward, open |
| Q8c | 2026-10-25 | Q1a bets with books >= 6, nights >= 2026-10-25 | same | | forward, open |
Q8 bar: run-5 forward bar (n >= 300 graded, ROI > 0, mean CLV > 0) with one-sided p < 0.05/21 = 0.0024 (18 + 3 forward variants).
Scored by research/code/r10/score_q8.py (reads research/fwd/scores.json after score_fwd.py runs).

Run 10 count: 11 variants tested (X1 4, X2 4, X3 3). Expected false positives at 5%: ~0.55. Positives seen: X1 T=.02 +2.1% n96, T=.03 +9.5% n36:
n < 300, CIs span 0. No placebo needed, no lockbox look. Cumulative historical: 337. Forward variants: 21 (Q8a-c added, 0 nights yet).
Lockbox looks: still 2. Output: research/code/r10/x10_results.txt. Forward (6 nights, Oct 19-24): Q1a +7.3% n237 [-2,+18] p .12; Q1c +13.4% n124 p .048: too small.

## Run 11 (Researcher, 2026-10-26 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST skater per-game logs fetched to scratch with research/code/r11/fetch11.py
(skater summary 2024-25 + 2025-26 through Feb 28; lockbox not fetched). Every feature for a line dated d uses only data dated < d.
Common as runs 4/6-10: shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat,
regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py (a + a15 + a35 + b*logit(f) + standardised
terms, L2 2, fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules report every
Nov-Feb bet with folds. Placebo (shuffle the feature(s) within date x line, 200 times) for any variant positive Nov-Feb with n >= 300;
lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Y1 | 2026-10-26 | **Opponent's missing regulars (injury proxy).** For the opponent O on date d: regulars = O skaters (2025-26 logs, team = O) who played >= 5 of O's last 10 games before d but NOT O's last game before d. missD = sum of the missing defensemen's 2025-26 TOI per game (minutes, their games for O before d); missF = same for forwards. Terms c1*missD + c2*missF (does Hard Rock price a shorthanded opponent D corps?) (3 T). Fixed rule Y1r: OVER when missD >= 20 (about one top-4 D out) (1 variant). 4 variants | skater logs + shots45 | T=.01 -10.2% n210 [-19.8,-0.4]; .02 -6.7% n149; .03 -28.9% n48 (Nov only). Weights ~0 (+-0.02 std). Y1r OVER when opp missD >= 20: -3.0% n2,025 [-6.3,+0.7] folds -4.1/-4.8/-3.6/+11.5 (n153), p .92 | failed |
| Y2 | 2026-10-26 | **Schedule-strength-adjusted form.** oppf(T) = team T's shots against per game over its 2025-26 games before d (from summed skater SOG of its opponents; >= 5 games, else 1.0 after dividing) / league mean of the same. For his last 10 games before d (2024-25 + 2025-26 logs; 2024-25 games use oppf 1.0): adj = mean(SOG / oppf(opponent)) - mean(SOG) (positive = his recent raw numbers were deflated by tough defenses). Needs >= 5 games, else 0. Terms c1*adj + c2*adj*[D] (3 T) | skater logs + shots45 | T=.01 -11.6% n230 [-20.9,-1.8]; .02 -16.8% n137; .03 -23.5% n74 (Nov only). Weight ~0, sign flips; log loss worse than book in Nov | failed |
| Y3 | 2026-10-26 | **First Hard Rock postings (book attention).** nHR = number of distinct earlier dates (date < d, 2025-26) on which the player had a Hard Rock -45 shots line in shots45_lines. Terms c1*[nHR = 0] + c2*[1 <= nHR <= 4] (3 T). Fixed rule Y3r: UNDER on a player's first Hard Rock line (nHR = 0), test months only (1 variant). 4 variants | shots45 | 93 first postings in Nov-Feb. T=.01 and .02 -9.9% n209 [-20.0,+0.5]; .03 +7.8% n13 (Nov only). Y3r UNDER first line -16.1% n93 [-30.9,-1.3]. First-timers lean slightly OVER (weight +0.01..+0.05), not enough | failed |
| Y4 | 2026-10-26 | **Line-specific calibration of the book's fair.** Terms c1*[1.5]*logit(f) + c2*[>= 3.5]*logit(f) + c3*logit(f)^2 (is Hard Rock's fair too steep or too flat at the tails of a given line, e.g. heavily juiced 1.5 overs?) (3 T) | shots45 | T=.01 -8.0% n145 [-19.4,+2.8]; .02 -11.1% n125; .03 -14.3% n116 (Nov only). Squared term small negative every fold (-0.01..-0.04: book's fair a touch too extreme at the tails); log loss better than book only in Feb | failed |

Forward (registered now, scored only on nights dated 2026-10-26 or later; Q1a has NOT been looked at by line before this commit):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q9a | 2026-10-26 | Q1a bets (exact run-5 definition, research/fwd/scores.json) on line 1.5, nights >= 2026-10-26 | score_fwd output | | forward, open |
| Q9b | 2026-10-26 | Q1a bets on line 2.5, nights >= 2026-10-26 | same | | forward, open |
| Q9c | 2026-10-26 | Q1a bets on line 3.5, nights >= 2026-10-26 | same | | forward, open |
Q9 bar: run-5 forward bar (n >= 300 graded, ROI > 0, mean CLV > 0) with one-sided p < 0.05/24 = 0.0021 (21 + 3 forward variants).
Scored by research/code/r11/score_q9.py (reads research/fwd/scores.json after score_fwd.py runs).

Run 11 count: 14 variants tested (Y1 4, Y2 3, Y3 4, Y4 3). Expected false positives at 5%: ~0.7. Positives seen: Y3 T=.03 +7.8% n13 only.
No variant positive with n >= 300, so no placebo and no lockbox look. Cumulative historical: 351. Forward variants: 24 (Q9a-c added, 0 nights yet).
Lockbox looks: still 2. Output: research/code/r11/y11_results.txt (10,413 graded Nov-Feb lines; run 10 counted 10,405, its rows dropped 8 lines
with a void previous game for X1 only). Forward (7 nights, Oct 19-25): Q1a +7.3% n252 [-2,+17] p .10; Q1c +15.9% n132 p .03: too small.

## Run 12 (Researcher, 2026-10-27 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST skater per-game logs fetched to scratch with research/code/r12/fetch12.py
(skater summary + skater realtime, 2024-25 + 2025-26 through Feb 28; lockbox not fetched). Every feature for a line dated d uses only
data dated < d. Common as runs 4/6-11: shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side price >= -200,
1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py (a + a15 + a35 + b*logit(f) +
standardised terms, L2 2, fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules
report every Nov-Feb bet with folds. Placebo (shuffle the feature(s) within date x line, 200 times) for any variant positive Nov-Feb
with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Z1 | 2026-10-27 | **Team-level shot form (book adjusts players one by one, not the team).** Team SOG for a game = sum of its skaters' shots (2025-26 logs). tsf5 = his team's SOG/g over its last 5 games before d minus its SOG/g over all its 2025-26 games before d; osa5 = the opponent's shots-against/g over its last 5 games minus its season shots-against/g. Each needs >= 10 team games before d, else 0. Terms c1*tsf5 + c2*osa5 (3 T). Fixed rule Z1r: OVER when tsf5 + osa5 >= +5 (1 variant). 4 variants | skater logs + shots45 | T=.01 -14.9% n738 [-20.3,-9.4]; .02 -14.5% n452; .03 -12.4% n247 (bets almost all Nov). Weights ~0 (+-0.04 std), signs flip by fold. Z1r OVER when team + opponent recent shot form >= +5: -3.8% n758 [-9.6,+1.8] folds +9.1/-10.6/-4.0/-5.1, p .87 | failed |
| Z2 | 2026-10-27 | **Accuracy luck (on-target rate regresses).** From skater summary (shots) + realtime (missedShots), 2024-25 + 2025-26 before d: acc10 = SOG/(SOG + missed) over his last 10 games (needs >= 10 unblocked attempts in them, else dev 0); accL = same over ALL his prior games in both seasons; dev = acc10 - accL; att10 = unblocked attempts per game over the last 10. luck = dev x att10 (SOG per game his recent accuracy added beyond his norm). Terms c1*luck + c2*dev (3 T). Fixed rule Z2r: UNDER when luck >= +0.4 (1 variant). 4 variants. (Different from K9, which used position on-target rates, not his own.) | skater summary + realtime + shots45 | T=.01 -10.4% n229 [-20.1,-0.4]; .02 -2.8% n90; .03 +34.8% n9. luck weight +0.04..+0.11, dev -0.06..-0.12 every fold (recent accuracy carries a little, raw rate regresses; they cancel). Z2r UNDER when luck >= +0.4: -4.3% n505 [-11.2,+3.0] folds -4.3/-7.8/-5.8/+13.8, p .83 | failed |
| Z3 | 2026-10-27 | **Role instability (TOI volatility).** cv = sd / mean of his TOI over his last 10 2025-26 games before d (>= 5 games, else the training-row mean). Terms c1*cv + c2*cv*logit(f) (is the book's fair less reliable, too extreme or too flat, for players whose ice time swings?) (3 T). 3 variants | skater summary + shots45 | T=.01 -9.7% n353 [-17.7,-1.6]; .02 -11.7% n168; .03 -11.3% n103 (all Nov; Dec-Feb no bets). Weights ~0 after Nov; log loss worse than book in Nov/Feb | failed |
| Z4 | 2026-10-27 | **Stuck line (book keeps the same integer line while his volume drifts).** prior = his Hard Rock lines on earlier dates (date < d, one per date: the line with f nearest 0.5); k = number of his most recent consecutive prior dates whose line equals today's line (0 if none). gap = his SOG/g over his last 10 games before d (both seasons) - today's line. Terms c1*gap*[k >= 4] + c2*[k >= 4] + c3*gap (3 T). Fixed rule Z4r: when k >= 4, OVER if gap >= +0.7, UNDER if gap <= -0.7 (1 variant). 4 variants | shots45 + skater logs | 68% of lines are 'stuck' (k >= 4). T=.01 -11.0% n223 [-20.7,-1.6]; .02 -13.8% n103; .03 +1.1% n42. gap x stuck weight -0.04..-0.09 every fold (when the line is stuck, his recent volume matters LESS than the book's price implies, i.e. the book already moved the price). Z4r -9.6% n1,716 [-13.0,-6.2], every fold -8..-11 | failed |

Forward (registered now; scored on every shadow night in data/shadow, Oct 12 onward; no outcome of these rows has been looked at):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q10 | 2026-10-27 | **Q7 returners' overs, forward.** Every data/shadow shots row with ctx.missed_last = true (missed his team's last game; known pre-game): OVER at the row's `close` read price (last pre-game Hard Rock read), over price >= -200; graded on row.result.over (W/L/P; VOID or no result = no bet). 1 variant | data/shadow | first score (nights Oct 12-26, 15 nights): 27 bets, 26 graded, 17 W, +20.3% [-9,+49] p .14. Too small (~2 per night; bar n >= 300) | forward, open |
Q10 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/25 = 0.0020 (24 + 1 forward variants). Scored by research/code/r12/score_q10.py.

Run 12 count: 15 variants tested (Z1 4, Z2 4, Z3 3, Z4 4). Expected false positives at 5%: ~0.75. Positives seen: Z2 T=.03 +34.8% n9, Z4 T=.03
+1.1% n42 only. No variant positive with n >= 300, so no placebo and no lockbox look. Cumulative historical: 366. Forward variants: 25 (Q10 added).
Lockbox looks: still 2. Output: research/code/r12/z12_results.txt (10,413 graded Nov-Feb lines). Forward (8 nights, Oct 19-26): Q1a +8.8%
n269 [-1,+19] p .07; Q1b +12.7% n192 p .024; Q1c +15.6% n140 [+4,+27] p .022: too small for the bar (n >= 300, p < .0020).

## Run 13 (Researcher, 2026-10-28 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST per-game logs fetched to scratch with research/code/r13/fetch13.py
(skater summary + goalie summary, 2024-25 + 2025-26 through Feb 28; lockbox not fetched). Every feature for a line dated d uses only
data dated < d, except AA3's identity of tonight's starting goalie (actual starter from the log, as N2 did: starters are normally
confirmed by -45; stated as a mild timing assumption). Common as runs 4/6-12: shots45_lines, every two-way Hard Rock line, proportional
de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py
(a + a15 + a35 + b*logit(f) + standardised terms, L2 2, fit on all months before the test month), bet the side with p - BE >= T,
T in {.01, .02, .03}. Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle the feature(s) within date x line, 200 times)
for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 =
0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| AA1 | 2026-10-28 | **Player fatigue load (player level, not team B2B).** From his 2025-26 skater logs before d (needs >= 5 prior games, else all terms 0): avg = his mean TOI (min); g4 = his games dated d-3..d-1; load = TOI summed over those games - g4 x avg; lastx = TOI of his last game - avg if that game was d-1, else 0. Terms c1*load + c2*[g4 >= 2] + c3*lastx (3 T). Fixed rule AA1r: UNDER when g4 >= 2 (his 3rd game in 4 nights) (1 variant). 4 variants | skater logs + shots45 | T=.01 -12.6% n378 [-22.1,-3.2]; .02 -12.0% n269; .03 -11.8% n238 (all Nov). Weights ~0 after Nov (g4 +.05..+.08 std, i.e. 3-in-4 leans OVER if anything). AA1r UNDER on 3rd game in 4 nights -7.3% n2,116 [-10.7,-3.8], every fold -4.6..-10.1 | failed |
| AA2 | 2026-10-28 | **Board depth = trader attention.** At the -45 snapshot: nT = distinct players with a Hard Rock shots line for his team in this game; nG = same for the game; rel = nT - mean nT of his team over its earlier dates (date < d; 0 if none). Terms c1*nG + c2*rel + c3*rel*logit(f) (is the fair less sharp, too extreme or too flat, on thin or unusually thin boards?) (3 T). 3 variants | shots45 | T=.01 -14.1% n211 [-23.9,-4.0]; .02 -24.0% n121; .03 -25.9% n71 (all Nov). Weights ~0 and sign-flipping; log loss = book Dec-Feb | failed |
| AA3 | 2026-10-28 | **Own goalie -> score effects.** Own starter = his team's goalie with gamesStarted 1 in this game. osv = that goalie's save % over his 2024-25 + 2025-26 games before d (shots-weighted; < 300 shots against -> league mean of the training rows) minus the league mean; obk = 1 if he started < 40% of his team's 2025-26 games before d (needs >= 10 team games, else 0). A weak/backup own goalie means his team trails more and shoots more. Terms c1*osv + c2*obk (3 T). Fixed rule AA3r: OVER when obk = 1 (1 variant). 4 variants. (N2 used the OPPONENT's goalie only.) | goalie + skater logs + shots45 | T=.01 -4.0% n1,204 [-8.8,+0.8]; .02 -3.3% n1,094; .03 -3.4% n1,083 (all Nov; Dec-Feb no bets). obk weight -0.02..-0.06 (backup own goalie leans UNDER, opposite of the idea), osv +0.01..+0.06. AA3r OVER own backup -7.6% n4,036 [-9.9,-5.3], every fold negative | failed |
| AA4 | 2026-10-28 | **Position-specific calibration.** isD = 1 for defensemen (shots45 pos). Terms c1*isD + c2*isD*logit(f) + c3*isD*[line >= 2.5] (does Hard Rock price D shots too extreme / too flat, separately from forwards?) (3 T). (R3/K7 had D as a main effect only.) 3 variants | shots45 | T=.01 -8.8% n274 [-18.0,-0.1]; .02 -13.5% n41; .03 +28.4% n11. isD x logit(f) weight -0.03..-0.05 every fold (Hard Rock a touch too extreme on D), far below the hold | failed |

Forward (registered now; no split of these rows by goalie status has been looked at):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q11a | 2026-10-28 | **Q1c split by goalie status at read time: both confirmed.** Every Q1c bet exactly as score_fwd.py makes it (all nights with `others`), kept when, in the latest version of data/state/goalies.json committed at or before the read's `at` (git history, same date), BOTH teams of that game have status "confirmed". 1 variant | score_fwd.py bets + goalies.json git history | first score (Oct 19-27, 9 nights): 56 bets, 53 graded, +10.6% [-10,+28] p .20, CLV .034. Too small | forward, open |
| Q11b | 2026-10-28 | **Same, NOT both confirmed** (either team expected/unknown/missing, or no goalies.json version that day before the read). 1 variant | same | first score: 124 bets, 124 graded, +24.6% [+13,+37] p .002, CLV .045 (78 of them from read A, 1 PM). Too small (bar n >= 300) | forward, open |
Q11 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/27 = 0.00185 (25 + 2 forward variants). Scored by research/code/r13/score_q11.py.

Run 13 count: 14 variants tested (AA1 4, AA2 3, AA3 4, AA4 3). Expected false positives at 5%: ~0.7. Positives seen: AA4 T=.03 +28.4% n11
only. No variant positive with n >= 300, so no placebo and no lockbox look. Cumulative historical: 380. Forward variants: 27 (Q11a-b added).
Lockbox looks: still 2. Output: research/code/r13/aa13_results.txt (10,413 graded Nov-Feb lines). Forward (9 nights, Oct 19-27): Q1a +9.0%
n332 p .053; Q1b +15.3% n241 p .0025; Q1c +20.4% n177 [+11,+30] p < .001: Q1c still short of n >= 300.

## Run 14 (Researcher, 2026-10-29 AM, daily). SHOTS ON GOAL ONLY. Registered before any of these were tested.
No odds key, no historical odds pull. Free NHL stats REST skater summary per-game logs (2025-26 through Feb 28; lockbox not fetched),
fetched to scratch with research/code/r14/fetch14.py. Team game table = per (gameId, team): goals and SOG summed over its skaters,
home/road from the logs; opponent's from the other team of the same gameId. Every feature for a line dated d uses only games dated < d,
except tonight's home/road flag (known from the schedule). Common as runs 4/6-13: shots45_lines, every two-way Hard Rock line,
proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic =
research/code/wf.py (a + a15 + a35 + b*logit(f) + standardised terms, L2 2, fit on all months before the test month), bet the side with
p - BE >= T, T in {.01, .02, .03}. Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for
any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167
(look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| BB1 | 2026-10-29 | **Team bounce-back after a bad game (coach demands more shots; book prices players off season form).** Team's last 2025-26 game before d, only if dated d-4..d-1 (else all terms 0): gd = team goals - opponent goals (capped +-5); sdf = team SOG - opponent SOG (capped +-25); L3 = 1 if gd <= -3. Terms c1*gd + c2*sdf + c3*L3 (3 T). Fixed rule BB1r: OVER when L3 = 1 (1 variant). 4 variants | skater logs + shots45 | T=.01 -15.0% n144 [-26.8,-3.3]; .02 -14.7% n92; .03 -17.0% n66 (all Nov; Dec-Feb no bets). sdf weight +0.05..+0.08 every fold after Nov (a team that outshot its last opponent leans OVER: shot dominance persists a hair), gd and L3 ~0. BB1r OVER after losing by 3+: -3.0% n1,953 [-6.6,+0.4] folds -4.9/-0.4/-5.2/+5.1, p .92 | failed |
| BB2 | 2026-10-29 | **Streak vs his own Hard Rock number (public chases streaks, book follows).** His earlier Hard Rock dates in shots45 (date < d; one line per date: f nearest 0.5; VOID dates skipped); outcome +1 over / -1 under; s = signed length of the run of equal outcomes ending at his most recent earlier date (capped +-6; 0 if none). Terms c1*s + c2*sign(s)*[abs(s) >= 3] (3 T). Fixed rule BB2r: UNDER when s >= +3 (fade a 3+ over streak) (1 variant). 4 variants. (X1/K5 used one last game, not a streak vs the posted line.) | shots45 | T=.01 -19.4% n120 [-32.5,-6.1]; .02 -31.8% n83; .03 -60.3% n16 (all Nov). Weights ~0 and sign-flipping. BB2r UNDER after 3+ straight overs: -3.7% n1,401 [-8.4,+0.9] folds +4.2/-7.9/-8.5/+3.5, p .90 | failed |
| BB3 | 2026-10-29 | **Road trip / homecoming.** From the team game table: rt = if tonight is a road game, the number of consecutive road games ending with tonight (1 = trip opener), else 0; hc = 1 if tonight is home and the team's previous 3 games were all road. Terms c1*min(rt, 6) + c2*hc + c3*[rt = 1] (3 T). Fixed rule BB3r: UNDER when rt >= 4 (4th+ straight road game) (1 variant). 4 variants. (T3 = time zones, WF1 = rest days; neither used trip length.) | skater logs + shots45 | T=.01 -8.5% n133 [-21.1,+4.2]; .02 -4.7% n98; .03 -22.3% n23 (all Nov). Weights ~0 (rt -0.00..-0.04, hc ~0). BB3r UNDER on 4th+ straight road game: -9.3% n963 [-14.5,-4.1], every fold negative | failed |

Forward (registered now, scored only on slates from 2026-10-29 onward; none of those nights exist yet):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q15a | 2026-10-29 | **Q1c at the 1 PM read only.** Every Q1c bet exactly as score_fwd.py makes it with pull = "A", nights >= 2026-10-29. (Q11b hinted the gap lives before goalie news; Q6a is Q1a, not Q1c, and its nights are seen.) 1 variant | research/fwd/scores.json | first score: 0 bets (starts tonight, Oct 29 slate) | forward, open |
| Q15b | 2026-10-29 | **Q1c at the B/C reads only** (pull "B" or "C"; what the product can bet today), nights >= 2026-10-29. 1 variant | same | first score: 0 bets (starts tonight, Oct 29 slate) | forward, open |
Q15 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/29 = 0.0017 (27 + 2 forward variants), mean CLV > 0. Scored by research/code/r14/score_q15.py.

Run 14 count: 12 variants tested (BB1 4, BB2 4, BB3 4). Expected false positives at 5%: ~0.6. Positives seen: none. No variant positive
with n >= 300, so no placebo and no lockbox look. Cumulative historical: 392. Forward variants: 29 (Q15a-b added). Lockbox looks: still 2.
Output: research/code/r14/bb14_results.txt (10,413 graded Nov-Feb lines). Forward (10 nights, Oct 19-28): Q1a +9.6% n354 [+1,+18] p .025
(bar p < .0033, not met); Q1b +14.8% n258 p .001; Q1c +18.2% n188 [+9,+28] p .001: Q1b/Q1c still short of n >= 300.

## Run 15 (Researcher, 2026-10-30). Registered before any of these were tested.
No key used, no historical odds pull. Free NHL stats REST skater summary per-game logs 2025-26 through Feb 28 (lockbox not fetched),
fetched to scratch with research/code/r14/fetch14.py (unchanged). Common as runs 4/6-14: shots45_lines, every two-way Hard Rock line,
proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic =
research/code/wf.py (fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules report
every Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox
(Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| CC1 | 2026-10-30 | **Slate size = trader attention across the whole night.** nG = number of distinct games dated d in shots45 (a schedule fact). Terms c1*log(nG) + c2*log(nG)*logit(f) (is Hard Rock's fair too extreme or too flat on big nights?) (3 T). Fixed rule CC1r: UNDER on every line on dates with nG >= 11 (1 variant). 4 variants. (AA2 = per-team board depth, not the slate.) | shots45 | T=.01 -10.7% n204 [-20.3,-0.5]; .02 -11.3% n81; .03 -20.0% n14 (mostly Nov). log(nG) x logit(f) weight +0.12..+0.19 every fold (Hard Rock's fair is a bit too flat on big slates) but log loss never beats the book. CC1r UNDER on 11+ game slates -9.5% n4,086 [-12.1,-7.0], every fold negative | failed |
| CC2 | 2026-10-30 | **Last slate's surprise (book or bettors chase yesterday).** prev = the most recent earlier date in shots45 (d-3..d-1, else all terms 0). surprise = (share of prev's graded lines that went over) - (mean f of those lines); tsur = same over his own team's prev-date lines only (needs >= 3 lines, else 0). Terms c1*surprise + c2*tsur (3 T). Fixed rule CC2r: UNDER when surprise >= +0.08 (1 variant). 4 variants. (BB2 = his own streak; this is league/team level.) | shots45 | T=.01 -9.3% n206 [-19.0,+0.3]; .02 +6.4% n35; .03 n0 (all Nov). Weights ~0 and sign-flipping. CC2r UNDER after an over-heavy slate -11.3% n740 [-17.7,-4.9] | failed |
| CC3 | 2026-10-30 | **Team PDO luck.** From the skater logs' team game table (BB1 construction), team's last 20 games before d (>= 5, else 0): pdo = team goals/team SOG + (1 - opp goals/opp SOG) - 1; same for tonight's opponent. Terms c1*pdo_own + c2*pdo_opp (do public/book discount the players of an unlucky team, or inflate the players facing a hot goalie team?) (3 T). Fixed rule CC3r: OVER when pdo_own <= -0.03 (1 variant). 4 variants. (Z2 = his own shooting luck, not team PDO.) | skater logs + shots45 | T=.01 -11.7% n149; .02 -1.8% n66; .03 -12.5% n28 (all Nov). Weights ~0 (own +0.03..-0.00, opp +0.00..+0.07). CC3r OVER on unlucky (low-PDO) teams -9.3% n1,184 [-13.8,-4.3], every fold negative | failed |

Forward (registered now, AFTER seeing the Oct 19-29 Q1b split by read and side, so scored only on slates from 2026-10-30 onward):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q16a | 2026-10-30 | **Q1b unders at the 1 PM read.** Every Q1b bet exactly as score_fwd.py makes it with pull = "A" and side = under, nights >= 2026-10-30 (Oct 19-29 split, seen: A +20.2% n188, unders +16.3% n260). 1 variant | research/fwd/scores.json | first score: 0 bets (starts tonight, Oct 30 slate) | forward, open |
| Q16b | 2026-10-30 | **Flag at 1 PM, bet at 90 min (what the product could do today).** Every side that is a Q1b bet at an A read, bet instead at the same side's price on the first B read of that game (any EV; price >= -200; skipped if no B read or the line is gone), nights >= 2026-10-30. (Oct 19-29 seen: B/C-only Q1b +3.2% n124.) 1 variant | data/odds + data/shadow | first score: 0 bets (starts tonight, Oct 30 slate) | forward, open |
Q16 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/31 = 0.0016 (29 + 2 forward variants), mean CLV > 0. Scored by research/code/r15/score_q16.py.
First score: 0 bets (starts tonight). Code check on the SEEN nights Oct 19-29 (descriptive only, not a result): Q16a +23.1% n166, Q16b +12.6% n173 p .021.

Run 15 count: 12 variants tested (CC1 4, CC2 4, CC3 4). Expected false positives at 5%: ~0.6. Positives with n >= 300: none, so no placebo
and no lockbox look. Cumulative historical: 404. Forward variants: 31 (Q16a-b added). Lockbox looks: still 2. Output: research/code/r15/cc15_results.txt.
**Forward Q1b MET ITS REGISTERED BAR on 2026-10-30** (11 nights Oct 19-29): n 312 graded, +13.4%, 90% CI +6.2..+20.5, p .0011 (20k game-clustered
bootstrap; also < .05/29), mean CLV +3.4%, placebos 0/2000 (research/code/r15/check_q1b.txt). Caveats: A (1 PM) read +20.2% n188 vs B/C +3.2% n124
(p .35); unders +16.3% n260 vs overs -1.3% n52; realised ROI is ~4x mean EV (+3.45%). Sent to the Sharp as a forward-bar candidate (LOG run 15).

## Run 16 (Researcher, 2026-10-31). Registered before any of these were tested.
No key used, no historical odds pull. Free NHL api-web play-by-play + right-rail (referees, head coaches) for every 2025-26 regular-season
game dated Oct 7 - Feb 28 (lockbox games not fetched), to scratch with research/code/r16/fetch16.py. Common as runs 4/6-15: shots45_lines, every
two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap.
Logistic = research/code/wf.py (fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules
report every Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any variant positive Nov-Feb with n >= 300;
lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3). All features use games dated
strictly before d. Referees and head coaches for game d itself are public before puck (NHL officials' assignments are published the morning
of the game; a coaching change is announced before the team's next game), so they count as known at -45.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| DD1 | 2026-10-31 | **Referee crew x power-play role.** crew = mean over game d's two referees of (penalty events per game in that referee's 2025-26 games before d; a referee with < 5 prior games takes the league mean); cdev = crew - league mean penalties/game before d. pps = his share of his team's power-play shots on goal (situationCode: his team has more skaters, both goalies in) over the team's last 15 games before d (>= 5 games and >= 10 team PP SOG, else 0). Terms c1*cdev + c2*cdev*pps (does Hard Rock price PP specialists for a whistle-happy crew?) (3 T). Fixed rule DD1r: OVER when pps >= 0.20 and cdev >= +1.0 (1 variant). 4 variants. (W1 = team penalty draw/give rates, not referees.) | pbp + right-rail + shots45 | T=.01 -7.0% n400 [-15.1,+1.6]; .02 -5.9% n253; .03 -2.4% n178 (mostly Nov). Weights: crew +0.03..+0.05, crew x PP share -0.06..-0.12 every fold (the wrong way: PP specialists do NOT gain with a whistle-happy crew at Hard Rock's price); log loss ~ book. DD1r OVER, PP share >= .20 + crew >= +1.0 -31.2% n64 | failed |
| DD2 | 2026-10-31 | **Score-state sensitivity x expected game script.** Over the team's last 20 games before d (>= 5, else 0): sens = (his SOG while his team trails / team SOG while trailing) - (his SOG while tied or leading / team SOG while tied or leading), regulation, all strengths; each state needs >= 15 team SOG else 0. pw = no-vig consensus win prob of his team from the h2h addon's daily snapshot taken before puck (latest snapshot <= start; none -> 0.5). Terms c1*sens + c2*sens*(0.5 - pw) (do players who carry the trailing push get priced for the game script? K2 was team-level pw only) (3 T). Fixed rule DD2r: OVER when sens >= +0.03 and pw <= 0.42 (1 variant). 4 variants | pbp + h2h addon + shots45 | T=.01 -7.6% n145; .02 -19.6% n66; .03 -23.8% n32 (all Nov). Weights ~0 (sens -0.03..-0.04, sens x (0.5-pw) +0.01..+0.03). DD2r OVER (sens >= .03, pw <= .42) +3.3% n269 [-5.6,+12.1] p .26, folds -12.5/+17.5/+5.5/+24.2: below n 300 and p far from any bar, so no placebo/lockbox; a lead at most | failed |
| DD3 | 2026-10-31 | **Rebound environment.** Rebound SOG = a shot on goal within 3 s after a shot attempt (SOG, missed or blocked) by the same team in the same period. reb_opp = rebound SOG per game allowed by tonight's opponent over its last 20 games before d (>= 5, else league mean); reb_own = rebound SOG per game by his team over its last 20; dev = minus the league mean before d. Terms c1*opp_dev + c2*own_dev (3 T). Fixed rule DD3r: OVER when opp_dev >= +0.6 rebound SOG/game (1 variant). 4 variants. (N2 = starting goalie quality; this is the team's rebound control, no goalie identity.) | pbp + shots45 | T=.01 -10.5% n180; .02 +0.1% n87; .03 -2.3% n16 (all Nov). Weights ~0 (opp -0.01..-0.02, own -0.04..+0.03). DD3r OVER vs high-rebound-allowed opponents -10.8% n1,213 [-15.3,-6.0], every fold negative | failed |
| DD4 | 2026-10-31 | **New head coach.** newc = 1 if game d's head coach of his team (right-rail) differs from the coach in any of the team's previous 10 games dated 2025-10-07 or later, else 0; also newc_opp for the opponent. Terms c1*newc + c2*newc_opp (book slow on a system change?) (3 T). Fixed rule DD4r: OVER on players of a team inside its first 10 games under a new coach (1 variant). 4 variants (n small: only mid-season changes count) | right-rail + shots45 | Only one mid-season change in Oct 7-Feb 28 (CBJ, Bowness -> Evason), 72 lines; no training rows before Feb, weights 0 until Feb. T=.01 -9.5% n221 (all from the base terms, Nov); .02 -9.6% n16; .03 -68% n5. DD4r OVER, CBJ's first 10 games under Evason -11.8% n72 | failed (n too small to say anything) |

Run 16 count: 16 variants tested (DD1-DD4 4 each). Expected false positives at 5%: ~0.8. Positives with n >= 300: none (best DD2r +3.3% n269), so
no placebo and no lockbox look. Cumulative historical: 420. Forward variants: 31 (unchanged). Lockbox looks: still 2. Output: research/code/r16/dd16_results.txt.
Forward re-score (12 nights Oct 19-30): Q1b n322 graded +13.1% [+6,+20] p < .001 CLV +3.4%, still over its bar.

## Run 17 (Researcher, 2026-11-01). Registered before any of these were tested.
No key used, no historical odds pull. Free NHL api-web play-by-play for every 2025-26 regular-season game dated Oct 7 - Feb 28 (lockbox games
not fetched), to scratch with research/code/r17/fetch17.py (fetch16 + faceoff events kept). Common as runs 4/6-16: shots45_lines, every two-way
Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic =
research/code/wf.py (fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules report every
Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only
for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3). All features use games dated strictly before d.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| EE1 | 2026-11-01 | **Faceoff possession.** From pbp faceoff events (winner = eventOwnerTeamId), team FO% over its last 20 games before d (>= 5, else 0.5). fo = own FO% - .5; fo_opp = opponent FO% - .5. Terms c1*fo + c2*fo_opp (does Hard Rock miss puck-possession edges?) (3 T). Fixed EE1r: OVER when fo - fo_opp >= +0.04 (1 variant). 4 variants | pbp + shots45 | T=.01 -20.7% n261 [-28,-13]; .02 -16.3% n121; .03 -31.6% n57 (all Nov). Weights ~0 (own fo -0.02..-0.04, opp -0.07..+0.03). EE1r OVER on faceoff-advantage teams -7.1% n1,697 [-10.9,-3.6], folds -7.9/-11.3/-1.8/+4.7 | failed |
| EE2 | 2026-11-01 | **Team-level residual vs Hard Rock's own number.** res = [actual > line] - f on shots45 lines. tres = mean res over lines of his team's players in the team's last 10 game dates before d (>= 20 lines, else 0); ores = mean res over lines of players FACING tonight's opponent in the opponent's last 10 game dates before d (>= 20 lines, else 0). Terms c1*tres + c2*ores (book slow to re-rate a whole team / a whole defence?) (3 T). Fixed EE2r: OVER when ores >= +0.08 (1 variant). 4 variants. (K3 = player-level residual; Z1 = team SOG form, not vs the book) | shots45 | T=.01 -9.8% n187 [-20,+0]; .02 -8.4% n127; .03 -16.8% n53 (all Nov). Weights small, opp +0.07 Nov then ~0. EE2r OVER vs defences whose opponents beat Hard Rock lately -5.4% n1,161 [-9.8,-0.9], every fold negative | failed |
| EE3 | 2026-11-01 | **Opponent miss-inducement.** Unblocked attempts = SOG + goals + missed shots (no shootout). For the opponent O: mrate = missed / unblocked attempts by O's opponents over O's last 20 games before d (>= 5, else league mean); dev = mrate - league mean before d. att20 = his unblocked attempts in his team's last 20 games before d / 20 (team games, 0 if absent). Terms c1*dev + c2*dev*att20 (3 T). Fixed EE3r: UNDER when dev >= +0.02 and att20 >= 3.5 (1 variant). 4 variants. (K11 = blocks, not misses) | pbp + shots45 | T=.01 -9.1% n425 [-16.8,-1.5]; .02 -7.8% n228; .03 -12.1% n137. Interaction weight +0.06..+0.11 every fold (volume shooters vs miss-inducing defences lean OVER, the opposite of the idea), far below the hold. EE3r UNDER -6.2% n471 [-13.6,+1.5] | failed |

Forward (registered now; nights >= 2026-11-01 only, none seen):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q17a | 2026-11-01 | **Q1b by minutes to the game's first goalie confirmation.** For every Q1b bet (exactly as score_fwd.py makes it): conf = time of the first data/state/goalies.json version (git history, commit time) on that date in which either team of the game has status "confirmed"; lead = conf - read time in minutes (if no confirmation before puck, lead = puck - read). Q17a: lead >= 60. 1 variant | research/fwd/scores.json + goalies.json history | first score: 0 bets (starts tonight). Code check on SEEN nights (not a result): +19.0% n63 | forward, open |
| Q17b | 2026-11-01 | Same, 0 < lead < 60. 1 variant | same | 0 bets. Seen-night code check +22.9% n41 | forward, open |
| Q17c | 2026-11-01 | Same, lead <= 0 (read after the first confirmation). 1 variant | same | 0 bets. Seen-night code check +8.4% n263 | forward, open |
Q17 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/34 = 0.0015 (31 + 3 forward variants), mean CLV > 0. Scored by research/code/r17/score_q17.py.

Run 17 count: 12 variants tested (EE1-EE3 4 each). Expected false positives at 5%: ~0.6. Positives with n >= 300: none, so no placebo and
no lockbox look. Cumulative historical: 432. Forward variants: 34 (Q17a-c added). Lockbox looks: still 2. Output: research/code/r17/ee17_results.txt.
Forward re-score (13 nights Oct 19-31): Q1b n367 graded +11.9% [+6,+19] p .0015 CLV +3.5%, still under its bar (.0033); Oct 31 alone +2.8% n45.

## Run 18 (Researcher, 2026-11-02). Registered before any of these were tested.
No key used, no historical odds pull. Free data to scratch with research/code/r18/fetch18.py: NHL stats REST skater/timeonice and team/powerplay
per-game logs 2025-26 (Oct 1 - Feb 28) and api-web daily schedules (tvBroadcasts) Oct 7 - Feb 28 (lockbox not fetched). Common as runs 4/6-17:
shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet,
game-clustered bootstrap. Logistic = research/code/wf.py (fit on all months before the test month), bet the side with p - BE >= T,
T in {.01, .02, .03}. Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any variant
positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).
All features use games dated strictly before d (TV listings and the line's own etoi are known before puck).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| FF1 | 2026-11-02 | **Florida local bias, shots.** Hard Rock is a Florida book; retail money may lean on Panthers/Lightning overs. own = [his team is FLA or TBL]; oppfl = [opponent is FLA or TBL]. Terms c1*own + c2*oppfl (3 T). Fixed FF1r: UNDER on every FLA/TBL player's line (1 variant). 4 variants | shots45 | T=.01 -7.0% n274; .02 +25.1% n19; .03 +33.2% n10 (tiny n, Nov only). FF1r UNDER on FLA/TBL players -8.3% n679 [-14.7,-2.0], folds +2.1/-12.9/-6.5/-29.0. own weight -0.02..-0.04 (FLA/TBL lean under a hair), far below the hold | failed |
| FF2 | 2026-11-02 | **National TV game.** From api-web schedule tvBroadcasts for game d: natus = [any broadcast with market "N", countryCode "US", network not "NHLN"] (ESPN/ABC/TNT/TBS/truTV-type showcase); natca = [any market "N", countryCode "CA"]. Terms c1*natus + c2*natca (3 T). Fixed FF2r: UNDER on every line in a US national-TV game (public-heavy showcase, overs shaded?) (1 variant). 4 variants | schedule + shots45 | T=.01 -11.0% n118; .02 -8.9% n97; .03 -4.6% n20. FF2r UNDER in US national-TV games -10.5% n1,184 [-15.4,-5.3], every fold negative. Weights ~0 | failed |
| FF3 | 2026-11-02 | **Penalty-kill burden.** shs = his SH TOI per game (minutes) over his last 10 games before d (skater/timeonice, >= 3 games, else 0). odraw = opponent's PP opportunities per game over its last 10 games before d (team/powerplay, >= 3, else league mean) minus the league mean PP opportunities per team-game before d (the opponent's PP-heavy nights put PK forwards/D on the bench-side of shot volume). Terms c1*shs + c2*shs*odraw (3 T). Fixed FF3r: UNDER when shs >= 1.5 and odraw >= +0.4 (1 variant). 4 variants | REST + shots45 | T=.01 -9.8% n221; .02 -23.1% n46; .03 n2. FF3r UNDER (PK-heavy vs PP-drawing opponent) -14.3% n391 [-22.4,-6.0], every fold negative | failed |
| FF4 | 2026-11-02 | **Last-change matchup.** The home coach gets the last change and hunts the road team's top forwards with his shutdown pair. For forwards only: tf = etoi/60 - 16 (minutes; etoi = the production model's prior-only expected TOI on the line row), 0 for D. Terms c1*tf*[away] + c2*tf*[home] (3 T). Fixed FF4r: UNDER on road forwards with etoi >= 19 min (1 variant). 4 variants | shots45 | T=.01 -9.1% n246; .02 -13.0% n124; .03 -16.4% n60. FF4r UNDER on road forwards etoi >= 19 -2.5% n1,059 [-7.3,+2.4], p .80, folds +4.1/-7.0/-5.9/+3.6. Road weight ~0; home top forwards lean over (+0.02..0.08) | failed |

Forward (registered now; nights >= 2026-11-02 only, none seen):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q18a | 2026-11-02 | **Q1b unders on line 1.5 at the 1 PM read (A).** Every Q1b bet (exactly as score_fwd.py makes it) with side under, line 1.5, read A. 1 variant | data/shadow + data/odds | 0 bets (start tonight) | forward, open |
| Q18b | 2026-11-02 | Same at reads B or C. 1 variant | same | 0 bets (start tonight) | forward, open |
Q18 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/36 = 0.0014 (34 + 2 forward variants), mean CLV > 0.

Run 18 count: 16 variants tested (FF1-FF4 4 each). Expected false positives at 5%: ~0.8. Positives with n >= 300: none (best FF4r -2.5% n1,059;
FF1 T=.02/.03 positive on n19/n10 only), so no placebo and no lockbox look. Cumulative historical: 448. Forward variants: 36 (Q18a-b added).
Lockbox looks: still 2. Output: research/code/r18/ff18_results.txt.
Forward re-score (14 nights Oct 19 - Nov 1): Q1b n381 +12.0% [+5,+18] p .0012 (20k) CLV +3.4%, still over its registered bar (.0033); Q1g
(>= 4 books, EV >= 1%) n326 +14.3% [+6,+23] p .0029 (20k) CLV +3.4%, placebo 0/2000: meets its registered forward bar for the first time
(not the strict .05/36 = .0014). Both: read A +19..23%, reads B/C +2..3% (p .34-.40). research/code/r18/check_q1.txt.


## Run 19 (Researcher, 2026-11-03). Registered before any of these were tested.
No key used, no historical odds pull. Free data to scratch: api-web play-by-play (research/code/r17/fetch17.py, Oct 7 - Feb 28, lockbox not
fetched), api-web player landing (birth dates, research/code/r19/fetch19.py), stats REST team list. Moneyline pw = median proportional no-vig
h2h fair over the books in the h2h addon tgz, latest snapshot at or before puck - 45 min (0.5 if none). Common as runs 4/6-18: shots45_lines,
every two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered
bootstrap. Logistic = research/code/wf.py (fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}.
Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any variant positive Nov-Feb with
n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).
SOG from pbp = shot-on-goal + goal events, shootout excluded. situationCode digits = [away goalie, away skaters, home skaters, home goalie].
All features use games dated strictly before d.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| GG1 | 2026-11-03 | **Extra-attacker shooter x chance of trailing late.** ea = his SOG taken with his own net empty (own goalie digit 0) over his team's last 40 games before d; eaT = the team's SOG with own net empty in those games; share = ea/eaT if eaT >= 10 else 0. trail = 0.5 - pw. Terms c1*share + c2*share*trail (6-on-5 shots are a late bonus only for the players the coach sends out, and only when the team trails; does the book price who gets them?) (3 T). Fixed GG1r: OVER when share >= 0.15 and pw <= 0.40 (1 variant). 4 variants | shots45 + pbp + h2h | T=.01 -14.9% n287; .02 -10.6% n129; .03 -10.0% n83 (bets almost all Nov). Weights ~0 (share -0.01..-0.03, share x trail +0.00..+0.04 std); log loss worse than the book in Nov, equal after. GG1r OVER -3.9% n283 [-13.6,+5.8] p .75, folds -20.7/+1.8/+2.8/-0.5 | failed |
| GG2 | 2026-11-03 | **Overtime role x chance of overtime.** ot = his SOG in OT periods over his team's 2025-26 games before d; otT = team OT SOG in those games; share = ot/otT if otT >= 8 else 0. close = 0.5 - abs(pw - 0.5). Terms c1*share + c2*share*close (3-on-3 OT is a shot bonus for the 4-6 players used; N5 tested closeness alone, not who plays OT) (3 T). Fixed GG2r: OVER when share >= 0.20 and abs(pw - 0.5) <= 0.06 (1 variant). 4 variants | same | T=.01 -5.7% n534; .02 -2.2% n267; .03 -10.0% n148. OT share weight +0.12..+0.24 std but share x closeness -0.14..-0.27 (they cancel; log loss = book). GG2r OVER -11.4% n716 [-17.3,-5.5], every fold negative | failed |
| GG3 | 2026-11-03 | **Age x back-to-back.** age = years from his birth date (api-web landing) to d; b2b = his team played on d - 1 (pbp schedule). Terms c1*b2b*(age - 28) + c2*(age - 28) (older legs lose more on the second night; WF1 tested team B2B, not by age) (3 T). Fixed GG3r: UNDER on every player aged >= 33 whose team is on a B2B (1 variant). 4 variants | shots45 + pbp + landing | T=.01 -8.4% n448; .02 -0.1% n147; .03 +10.6% n38 (Nov only). B2B x age weight +0.06 in Nov then ~-0.03: no stable sign. GG3r UNDER (33+ on B2B) +3.2% n294 [-7.1,+13.3] p .30, folds +9.7/+9.3/-2.2/-10.6: under n 300, fading, not a candidate | failed |

Forward (registered now; nights >= 2026-11-03 only, none seen):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q20a | 2026-11-03 | **Q1b at the 1 PM read with the product's own guard.** Every Q1b bet (exactly as score_fwd.py makes it) with read A, whose line's data/shadow row has open.pull == "A" and open.model_p_over not null. fair_side = (ev + 1) / decimal(price) (the median consensus fair Q1b used); model_side = model_p_over + offset[line] (config ops.gap_guard offsets: 1.5 .0179, 2.5 .0158, 3.5 .017) for the over, 1 - that for the under; final = 0.8*fair_side + 0.2*model_side; Q20a = bets with final*decimal(price) - 1 >= +0.02 (guard passes). 1 variant | data/odds + data/shadow | | forward, open |
| Q20b | 2026-11-03 | Same, guard vetoes (final EV < +0.02). 1 variant | same | | forward, open |
Q20 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/38 = 0.0013 (36 + 2 forward variants), mean CLV > 0. Scored by research/code/r19/score_q20.py. Seen-night code check (Oct 19 - Nov 2, descriptive, not a result): A + guard passes +21.8% n167,
A guard-vetoed +11.8% n52.

Run 19 count: 12 variants tested (GG1-GG3 4 each). Expected false positives at 5%: ~0.6. Positives with n >= 300: none (GG3r +3.2% n294,
GG3 T=.03 +10.6% n38), so no placebo and no lockbox look. Cumulative historical: 460. Forward variants: 38 (Q20a-b added). Lockbox looks:
still 2. Output: research/code/r19/gg19_results.txt.
Forward re-score (15 nights Oct 19 - Nov 2): Q1b n389 +11.0% [+5,+18] p .0035 CLV +3.4%: now just MISSES its registered bar (.0033) after
Nov 2; Q1g n331 +13.2% p .0045: also misses again. Q1b read A +19.4% n219, reads B/C +0.2% n170.

## Run 20 (Researcher, 2026-11-04). Registered before any of these were tested.
No key used, no historical odds pull. Free data to scratch: api-web play-by-play (research/code/r20/fetch20.py = r17/fetch17.py plus
blockingPlayerId, Oct 7 - Feb 28, lockbox not fetched) and NHL stats REST skater summary per-game logs 2025-26 (research/code/r14/fetch14.py,
Feb 28 cut-off). Common as runs 4/6-19: shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side price >= -200, 1u flat,
regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py (fit on all months before the test month), bet the side
with p - BE >= T, T in {.01, .02, .03}. Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any
variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3).
All features use games dated strictly before d. Attempts from pbp = shot-on-goal + goal + missed-shot + blocked-shot by the shooter, shootout
excluded, all strengths.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| HH1 | 2026-11-04 | **Short last game (left early / benched).** From his skater per-game logs before d: last = his most recent game, required to be his team's most recent game (else lt = 1: returns are T1/Q10's job); avg10 = mean TOI of his up-to-10 games before `last` (>= 5, else lt = 1); lt = TOI(last) / avg10. Terms c1*[lt < 0.6] + c2*(min(lt, 1.5) - 1) (a player who left his last game hurt or was benched and dresses tonight plays normal minutes; does the book shade him down off that game? K5 used last-game SOG, AA1 only a d-1 TOI excess) (3 T). Fixed HH1r: OVER when lt < 0.6 and avg10 >= 12 min (1 variant). 4 variants | REST + shots45 | T=.01 -7.1% n295; .02 -17.5% n153; .03 -23.1% n94 (bets almost all Nov). Only 8 graded lines had lt < .6 (players who leave early mostly miss the next game or get no Hard Rock line); weights ~0 after Nov. HH1r OVER -52.3% n8 | failed |
| HH2 | 2026-11-04 | **Shooting lanes: his blocked share x the opponent's blocking.** From pbp before d: bs = his blocked attempts / his attempts over his team's last 20 games (>= 20 attempts, else bs = league mean of eligible players before d); bsc = bs - that league mean. ob = the opponent's blocks / attempts it faced over its last 20 games (>= 5 games) minus the league team mean before d (0 if < 5). Terms c1*bsc + c2*bsc*ob (a shooter whose attempts get blocked a lot gains SOG vs a team that doesn't block and loses vs one that does; K11 tested opponent blocking x his volume, not his own blocked share) (3 T). Fixed HH2r: OVER when bs >= 0.30 and ob <= -0.03 (1 variant). 4 variants | pbp + shots45 | T=.01 -14.0% n203; .02 -22.8% n65; .03 +23.6% n16 (all Nov). bsc weight +0.01..+0.05 std, bsc x ob -0.04..+0.01 (no stable sign); log loss = book after Nov. HH2r OVER -6.7% n285 [-15.8,+2.1] p .90, folds -25.9/+15.6/-4.3/-16.4 | failed |
| HH3 | 2026-11-04 | **Opponent tightens after a blowout.** From pbp final scores (goals, shootout excluded) before d: oblow = [the opponent's most recent game, within 4 days before d, was a loss by 3+ goals]; osog = [the opponent allowed >= 35 SOG in that game]. Terms c1*oblow + c2*osog (the beaten coach demands defence next game; BB1 tested the player's OWN team after a bad loss) (3 T). Fixed HH3r: UNDER on every line vs an opponent coming off a 3+ goal loss (1 variant). 4 variants | pbp + shots45 | T=.01 -8.3% n194; .02 -9.7% n128; .03 n0 (all Nov). Weights ~0 after Nov. HH3r UNDER vs an opponent off a 3+ goal loss -6.2% n1,973 [-9.8,-2.3], every fold negative | failed |

Forward (registered now; nights >= 2026-11-04 only, none seen):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q21a | 2026-11-04 | **Q1b at the 1 PM read, long lead.** Every Q1b bet (exactly as score_fwd.py makes it) with read A whose game's puck (shadow ctx.start) is >= 6.5 h after the read's `at` (a 1 PM read to a 7 PM ET puck is ~6 h, so this splits 7:30 PM-and-later games from the 7 PM-and-earlier block). 1 variant | data/odds + data/shadow | | forward, open |
| Q21b | 2026-11-04 | Same, puck < 6.5 h after the read. 1 variant | same | | forward, open |
Q21 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/40 = 0.00125 (38 + 2 forward variants), mean CLV > 0. Scored by research/code/r20/score_q21.py
(added to run_all.sh). Seen-night code check (Oct 19 - Nov 3, descriptive, registered before it was run, not a result): A puck >= 6.5 h
+26.4% n148, A puck < 6.5 h +2.9% n117.

Run 20 count: 12 variants tested (HH1-HH3 4 each). Expected false positives at 5%: ~0.6. Positives with n >= 300: none (best HH2r -6.7% n285),
so no placebo and no lockbox look. Cumulative historical: 472. Forward variants: 40 (Q21a-b added). Lockbox looks: still 2.
Output: research/code/r20/hh20_results.txt.
Forward re-score (16 nights Oct 19 - Nov 3): Q1b n461 +8.8% [+3,+15] p .010 CLV +3.4% (bar .0033 missed); Q1g n390 +11.6% p .0045 (missed);
Q1b read A +16.0% n265 vs B/C -0.8% n196; unders +11.8% n375, overs -4.1% n86.

## Run 21 (Researcher, 2026-11-05). Registered before any of these were tested.
No key used, no historical odds pull. Free data to scratch: NHL stats REST skater summary per-game logs 2025-26 (research/code/r14/fetch14.py,
Feb 28 cut-off; lockbox not fetched). Common as runs 4/6-20: shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side
price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py (fit on all months before the
test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle within
date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided
p < 0.05/3 = 0.0167 (look #3). Features use games dated strictly before d, except tonight's dressed lineup (II1 returner dresses, II3 11F/7D),
which is treated as known at -45 exactly as R7/Y1 did (morning-skate/line-rush reports; stated look-ahead risk, small).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| II1 | 2026-11-05 | **Teammate return (his recent form was inflated by an absence).** Returner j = a teammate (same team in game d) who dresses in game d, missed his team's two most recent games before d, and had >= 10 earlier 2025-26 games for the team with SOG/game >= 2.0. ret = sum of returners' SOG/game. shb = his SOG/game in the team's games during j's current absence run (games his team played that j missed, most recent run, up to 10, he played >= 2) minus his SOG/game in his other 2025-26 games for the team before d (>= 5). Terms c1*ret + c2*ret*clip(shb, -2, 2) (R7 priced current absences; this is the reverse: the book may still price the inflated recent form when the shooter comes back) (3 T). Fixed II1r: UNDER when ret >= 2.0, shb >= +0.5 and the absence run >= 3 games (1 variant). 4 variants | REST + shots45 | T=.01 -10.4% n290; .02 -14.7% n45; .03 -2.2% n26. 500 graded lines had a returner; weights ~0 (ret -0.04..+0.01, ret x shb +0.02..+0.03 std); log loss = book. II1r UNDER -12.1% n124 [-25.5,+3.1], folds -9/+8/-31/-4 | failed |
| II2 | 2026-11-05 | **Streakiness x recent form.** From his 2025-26 per-game SOG before d (>= 15 games): ac = lag-1 autocorrelation of his game SOG (demeaned by his own prior mean); fm = mean SOG of his last 5 games minus his prior 2025-26 mean. Terms c1*fm + c2*ac*fm (K5 and K7 used form unconditionally; streaky shooters' form may persist and non-streaky shooters' may revert, more than the book assumes) (3 T). Fixed II2r: OVER when ac >= 0.15 and fm >= +0.8 (1 variant). 4 variants | REST + shots45 | T=.01 -10.5% n222 (Nov/Dec only); .02 +19.0% n13; .03 n2. Weights ~0 after Nov (fm -0.03..+0.02, ac x fm ~0). II2r OVER on streaky hot shooters -14.0% n260 [-23.9,-3.9], folds +5/-19/-22/-16 | failed |
| II3 | 2026-11-05 | **11 forwards / 7 defencemen.** nF, nD = forwards (C/L/R) and defencemen dressed by his team in game d (skater logs of game d). el = [nF == 11 and nD == 7]. Terms c1*el*[forward] + c2*el*[defenceman] (with 11F the top forwards double-shift and the D share minutes; Hard Rock may post the usual numbers) (3 T). Fixed II3r: OVER on forwards whose mean TOI over his last 10 games before d >= 16 min when el = 1 (1 variant). 4 variants | REST + shots45 | 394 of 10,413 graded lines are 11F/7D (3.8%). T=.01 -6.6% n379; .02 -6.2% n210; .03 -15.3% n77. Forward weight small and positive every fold (+0.02..+0.05 std), D weight -0.005..-0.03, log loss = book. II3r OVER on 16+ min forwards with 11F/7D +4.0% n244 [-4.3,+12.6] p .22, folds +3.6/-15.0/+13.0/+24.8: under n 300, not a candidate, no placebo, no lockbox look | failed (watch) |

Forward (registered now; nights >= 2026-11-05 only, none seen):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q22a | 2026-11-05 | **Q1b at the 1 PM read, Pinnacle agrees.** Every Q1b bet (exactly as score_fwd.py makes it) with read A where Pinnacle has both sides of the same player/line in that A fetch (data/odds `others.pinnacle`), and the Hard Rock side's EV vs Pinnacle's proportional no-vig fair is >= 0. 1 variant | data/odds + research/fwd/scores.json | | forward, open |
| Q22b | 2026-11-05 | Same, Pinnacle two-sided and EV vs Pinnacle < 0 (Pinnacle disagrees with the median). 1 variant | same | | forward, open |
Q22 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/42 = 0.0012 (40 + 2 forward variants), mean CLV > 0. Scored by research/code/r21/score_q22.py
(added to run_all.sh). Seen nights (Oct 19 - Nov 4) are printed as a descriptive code check, not a result.
Note: the queued "Hard Rock line age at A" idea (run 20) is not measurable: the feed's `last_update` is the API's poll time (median 0.5 min
before the read at every A fetch, 164 fetches), so it was dropped before registration.
Seen-night code check (Oct 19 - Nov 4, descriptive, registered before it was run, not a result): A, Pinnacle agrees +20.2% n143;
A, Pinnacle disagrees +29.5% n27; 105 A bets had no two-sided Pinnacle.

Run 21 count: 12 variants tested (II1-II3 4 each). Expected false positives at 5%: ~0.6. Positives with n >= 300: none (best II3r +4.0% n244),
so no placebo and no lockbox look. Cumulative historical: 484. Forward variants: 42 (Q22a-b added). Lockbox looks: still 2.
Output: research/code/r21/ii21_results.txt.
Forward re-score (17 nights Oct 19 - Nov 4): Q1b n474 +7.9% [+2,+14] p .0135 CLV +3.5% (bar .0033 missed, Nov 4 -3.4u n13); Q1g n400
+10.8% p .008 (missed); Q1b read A +15.7% n274 vs B/C -2.8% n200; unders +10.5% n386, overs -3.6% n88.

## Run 22 (Researcher, 2026-11-06). Registered before any of these were tested.
No key used, no historical odds pull. Free data to scratch: NHL stats REST skater summary per-game logs 2025-26 (research/code/r14/fetch14.py,
Feb 28 cut-off; lockbox not fetched). Common as runs 4/6-21: shots45_lines, every two-way Hard Rock line, proportional de-vig fair f, side
price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic = research/code/wf.py (fit on all months before the
test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules report every Nov-Feb bet with folds. Placebo (shuffle within
date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only for such a frozen variant, once, needing one-sided
p < 0.05/3 = 0.0167 (look #3). Every feature uses games dated strictly before d (no tonight's-lineup inputs this run).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| JJ1 | 2026-11-06 | **Outlier-inflated average (mean vs median).** From his 2025-26 per-game SOG before d (>= 10 games, else terms 0): last 20 games; mm = mean - median; mx = (max - mean) / sqrt(max(mean, 0.5)). Terms c1*mm + c2*mx (a book or public anchored on the average over-rates a shooter whose average is held up by one or two big nights; K4 used variance, not skew) (3 T). Fixed JJ1r: UNDER when mm >= 0.5 (1 variant). 4 variants | REST + shots45 | Tested run 23. T=.01 -12.2% n343; .02 -13.0% n192; .03 -17.5% n108 (all Nov; weights ~0 after). JJ1r UNDER on skewed averages -9.7% n1,978 [-13.4,-6.2], every fold negative | failed |
| JJ2 | 2026-11-06 | **Opponent possession (its shots FOR, not against).** Team SOG for a game = sum of its skaters' SOG (skater logs). opf = opponent's SOG-for/game over its last 20 games before d (>= 5, else 0) minus the league mean SOG-for/game over all team-games before d; tpf = same for his own team. Terms c1*opf + c2*opf*isD + c3*tpf (a high-possession opponent keeps the puck, so fewer shots for him; WF1/Z1/U3 used the opponent's shots AGAINST) (3 T). Fixed JJ2r: UNDER when opf >= +3.0 (1 variant). 4 variants | REST + shots45 | Tested run 23. T=.01 -13.6% n404; .02 -17.7% n271; .03 -15.0% n172 (almost all Nov). JJ2r UNDER vs high-possession opponents -11.3% n843 [-16.8,-5.5], folds -1/-20/-19/+4 | failed |
| JJ3 | 2026-11-06 | **Retail "hit rate" vs tonight's line.** hr10 = share of his last 10 2025-26 games before d (>= 10, else terms 0) with SOG > tonight's line; dh = hr10 - f. Terms c1*dh + c2*dh*[hr10 >= 0.8 or hr10 <= 0.2] (prop apps show "8 of last 10"; the public may push overs on high hit rates and the book shade them; BB2 used runs vs his posted Hard Rock number, W2 goals) (3 T). Fixed JJ3r: UNDER when hr10 >= 0.8 (1 variant). 4 variants | REST + shots45 | Tested run 23. T=.01 -7.5% n734; .02 -11.3% n443; .03 -12.5% n274. JJ3r UNDER when 8+ of last 10 cleared the line -2.0% n785 [-8.5,+4.8] p .69, folds -6/+4/-2/-9 | failed |

Forward (registered now; nights >= 2026-11-06 only, none seen):
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q23a | 2026-11-06 | **II3r forward: 11F/7D teams' big-minute forwards OVER.** Every data/shadow shots row with ctx.pos F and ctx.toi_last5 >= 16.0 whose team's lineup in data/state/lineup_history as known at the row's `close` read (the `last` page if last_at <= close.at, else `first_today` if first_today_at <= close.at, else no bet) has groups f1-f4 with 11 players and d1-d4 with 7, the player among the forwards; OVER at the `close` Hard Rock price, over >= -200, graded on result.over. 1 variant | data/shadow + lineup_history | | forward, open |
| Q23b | 2026-11-06 | Same, every forward on those teams (no TOI filter). 1 variant | same | | forward, open |
Q23 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/44 = 0.0011 (42 + 2 forward variants). Scored by research/code/r22/score_q23.py
(added to run_all.sh). Seen nights (Oct 12 - Nov 5) are printed as a descriptive code check, not a result.

## Run 23 (Researcher, 2026-11-08). Registered before any of these were tested.
Run 22 (2026-11-06) registered JJ1-JJ3 and Q23a-b but logged no test; JJ1-JJ3 are tested in this run exactly as registered (their 12 variants
count here). No key used, no historical odds pull. Free data to scratch: NHL stats REST skater summary AND skater realtime per-game logs 2025-26
(research/code/r23/fetch23.py, Feb 28 cut-off; lockbox not fetched). Common as runs 4/6-22: shots45_lines, every two-way Hard Rock line,
proportional de-vig fair f, side price >= -200, 1u flat, regulation + OT, VOID = no bet, game-clustered bootstrap. Logistic =
research/code/wf.py (fit on all months before the test month), bet the side with p - BE >= T, T in {.01, .02, .03}. Fixed rules report every
Nov-Feb bet with folds. Placebo (shuffle within date x line, 200 times) for any variant positive Nov-Feb with n >= 300; lockbox (Mar 1+) only
for such a frozen variant, once, needing one-sided p < 0.05/3 = 0.0167 (look #3). Every feature uses games dated strictly before d.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| KK1 | 2026-11-08 | **Point streak (retail bias toward overs on players who are "on a heater" in points, not shots).** ps = his consecutive 2025-26 games with >= 1 point ending at his most recent game before d (0 if < 5 prior games); pf = his points in his last 5 games minus 5 x his prior 2025-26 points/game; sf = his SOG/game over the last 5 minus his prior SOG/game. Terms c1*min(ps, 8) + c2*(pf - sf) (the public sees a point streak and bets overs; if his shots did not rise with his points, the book may still shade his shots line up; W2 used goals, II2 shots form) (3 T). Fixed KK1r: UNDER when ps >= 4 and sf <= 0 (1 variant). 4 variants | REST summary + shots45 | T=.01 -7.0% n308; .02 -7.0% n165; .03 -12.6% n91. KK1r UNDER on point streaks without shot form -1.4% n407 [-9.4,+6.5] p .61, folds +5.5/-1.4/-6.5/-10.3 | failed |
| KK2 | 2026-11-08 | **Opponent's venue split in shots allowed.** Team SOG for a game = sum of its skaters' SOG. For the opponent O: osv = O's SOG-against/game over its last 10 games at tonight's venue type (O at home tonight -> O's home games; O on the road -> its road games; >= 5 such games, else 0) minus O's SOG-against/game over its last 20 games (any venue, >= 5). h = his share of his team's SOG over his last 20 games (>= 5, else 0). Terms c1*osv + c2*osv*h (books price opponent defence off the overall number; some teams defend very differently home vs road; U3/WF1/Z1 used overall shots against) (3 T). Fixed KK2r: OVER when osv >= +2.5 and h >= 0.08 (1 variant). 4 variants | REST summary + shots45 | T=.01 -12.3% n293; .02 -19.8% n168; .03 -15.5% n109; log loss worse than the book in Nov and Jan. KK2r OVER -5.7% n383 [-14.3,+3.1] p .87, every fold negative | failed |
| KK3 | 2026-11-08 | **Opponent puck security (giveaways).** From skater realtime logs: team giveaways for a game = sum of its skaters' giveaways. ogv = opponent's giveaways/game over its last 20 games before d (>= 5, else 0) minus the league team mean over all team-games before d; otk = same for the opponent's takeaways. Terms c1*ogv + c2*ogv*[forward] + c3*otk (a team that coughs the puck up gives more transition shots, a team that strips it gives fewer; JJ2 used the opponent's shots for, EE1 faceoffs) (3 T). Fixed KK3r: OVER on forwards when ogv >= +3.0 (1 variant). 4 variants | REST realtime + summary + shots45 | T=.01 -16.5% n175; .02 -14.9% n55; .03 n2 (all Nov). ogv sd is only 1.06/game, so KK3r (>= +3) is rare: OVER -45.2% n23 | failed |

Run 22 note: run 22 registered JJ1-JJ3 and Q23a-b and wrote the Q23 scorer but logged no test; JJ1-JJ3 were tested in run 23 above.
Run 23 count: 24 variants tested (JJ1-JJ3 and KK1-KK3, 4 each). Expected false positives at 5%: ~1.2. Positives with n >= 300: none (best
KK1r -1.4% n407), so no placebo and no lockbox look. Cumulative historical: 508. Forward variants: 44 (Q23a-b from run 22). Lockbox looks: still 2.
Output: research/code/r23/kk23_results.txt.
Forward re-score (20 nights Oct 19 - Nov 7): Q1b n590 +5.8% [-0,+12] p .051 CLV +3.6% (bar missed, still fading); Q1g n500 +8.5% p .026
(missed); Q1b read A +14.3% n342 vs B/C -5.9% n248; Q6a (Q1a at A) +6.7% n365 p .085; Q16a +11.2% n136; Q21a +13.1% n53; Q22a +21.0% n27.

## Forward Q24 (CEO for Matt, 2026-11-09: "track 1 PM picks as a test"). Registered before any night >= 2026-11-09 was seen.
| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| Q24 | 2026-11-09 | **Q1b at the 1 PM read, clean forward.** Every Q1b bet (exactly as score_fwd.py makes it) with read A, nights >= 2026-11-09, graded at the A price, 1u flat. Research only: never a pick, the Record, the page or Discord. 1 variant | data/odds + research/fwd/scores.json | | forward, open |
Q24 bar: n >= 300 graded, ROI > 0, one-sided p < 0.05/45 = 0.0011 (44 + 1 forward variants), mean CLV > 0. Scored by research/code/r24/score_q24.py
(added to run_all.sh). Why: the 1 PM slice is +14.3% n342 on Oct 19 - Nov 7, but that split was found after looking; Q24 is its first clean test.
Passing it only brings 1 PM picks back to Matt (he ruled them out on 2026-11-03); nothing goes live without his say.

## Run 24 (Researcher, 2026-11-09). BOOKS, NOT PLAYERS (Matt's focus). Registered before any of these were tested.
Looked at before registering: file layouts only (data/odds fetch keys and `others` book list; history work/shots13_lines and shots45_lines
fields; counts of 1 PM lines matched to -45 lines and how many changed price, no results). No new prices x results seen. No key used.
Common history rules (LL1-LL2): work/shots45_lines (the -45 read), every two-way Hard Rock line, side price >= -200, 1u flat, regulation + OT,
VOID = no bet; only dates Nov 1 2025 - Feb 28 2026 (lockbox Mar 1+ never read unless a frozen variant earns a look); folds = calendar months;
game-clustered bootstrap (2,000); placebo = random side on the same lines (200 shuffles) for any variant positive with n >= 300; lockbox look
#3 (p < 0.05/3) only for a frozen variant positive Nov-Feb with n >= 300. Fair = proportional de-vig.
Common forward rules (LL1f, LL3-LL6): data/odds reads with `others`, books fresh (< 60 min) and hold 0-15% as in score_fwd.py, graded on
data/shadow result like Q1 (void = no bet), first qualifying read per (game, player, line, side), price frozen there, -200 or better, before
puck (shadow ctx.start). **Judged nights >= 2026-11-09 only**; Oct 19 - Nov 8 printed as a labelled descriptive check, never a result.
Forward bar for each: n >= 300 graded, ROI > 0, game-clustered one-sided p < 0.05/53 = 0.00094 (45 + 8 forward variants), mean CLV > 0
(CLV as Q1: consensus median at the line's last pre-puck read). Scorer research/code/r24/score_ll.py, added to run_all.sh today.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| LL1 | 2026-11-09 | **Hard Rock's own move, 1 PM -> 45 min (history).** Lines in shots13 (1 PM read) and shots45 with the same game, player and line. d = Hard Rock fair over at -45 minus at 1 PM. FOLLOW: bet the side d moved toward (d > 0 -> over) at the -45 price; FADE: bet the other side. Event |d| >= 0.01 or >= 0.03. 4 variants (follow/fade x 2 cuts) | history shots13 + shots45 | Nov-Feb 1,103 same-line pairs. follow >= .01 -12.3% n105; fade >= .01 -2.7% n106; follow >= .03 -37.5% n20; fade >= .03 +19.4% n21 [-15,+54] p .18 (11 of 21 in Nov) | failed (n far below 300) |
| LL1f | 2026-11-09 | **Same, forward.** First A read vs the last C read before puck for the same game/player/line in data/odds (Hard Rock `markets.shots`); |d| >= 0.01; FOLLOW and FADE at the C price. 2 variants (no consensus condition) | data/odds + data/shadow | judged 0 (starts tonight). Seen Oct 19-Nov 8 (descriptive): follow -9.0% n1,022, fade -7.7% n1,044 | forward, open |
| LL2 | 2026-11-09 | **Hold shape (history).** h = Hard Rock overround on the line (1/dec over + 1/dec under - 1). Cuts are quantiles of h over all shots45 lines dated before the test month (Oct 2025 onward, walk-forward). LL2a UNDER when h >= prior 80th pct (extra margin loaded on the popular over); LL2b UNDER when h >= prior 90th pct; LL2c OVER when h <= prior 20th pct (tight, competitive line); LL2d UNDER when h <= prior 20th pct. 4 variants | history shots45 | Hold is a template: p10 6.5%, p50 6.9%, p90 7.5%. LL2a -9.2% n2,424; LL2b -11.0% n1,171; LL2c -7.2% n2,174; LL2d -5.5% n2,174; every fold negative except LL2d Feb +3.5% n158 | failed |
| LL3 | 2026-11-09 | **Book disagreement (forward).** B or C read, >= 4 books, Hard Rock EV vs the median fair >= +1% (Q1g-style gap). LL3a: the other books' fair over spread (max - min) <= 0.04 (books agree, the median is trustworthy); LL3b: spread > 0.04. 2 variants | data/odds + data/shadow | judged 0. Seen (descriptive): tight +0.3% n167, loose +5.4% n187 | forward, open |
| LL4 | 2026-11-09 | **Hard Rock moves alone (forward).** Consecutive reads of the same game (A->B or B->C), same player and line on Hard Rock both times, >= 4 books with a fair on both reads. dHR = Hard Rock fair over change; dM = median fair over change. Event: abs(dHR) >= 0.02 and dM x sign(dHR) < 0.005 (the books did not follow). LL4a FADE: bet the side Hard Rock moved away from at the later read's price; LL4b FOLLOW: bet the side it moved toward. 2 variants | data/odds + data/shadow | judged 0. Seen (descriptive): fade -12.8% n284, follow -6.5% n280 | forward, open |
| LL5 | 2026-11-09 | **Exchanges as the fair (forward).** B or C read; exchange fair = mean of novig and prophetx fair over (each fresh, both sides, hold 0-15%; at least one present); bet the Hard Rock side with EV vs the exchange fair >= +2%. 1 variant | data/odds + data/shadow | judged 0. Seen (descriptive): +0.7% n348 | forward, open |
| LL6 | 2026-11-09 | **Line disagreement (forward).** B or C read. Each other book's main line for the player = its two-sided line (fresh, hold 0-15%) whose fair over is closest to 0.5. If >= 3 books have a main line and a strict majority of them sit on a line ABOVE Hard Rock's line, bet Hard Rock's OVER (books expect more shots); a strict majority BELOW -> Hard Rock's UNDER. For a player with several Hard Rock lines, Hard Rock's line = its two-sided line with fair over closest to 0.5. 1 variant (both directions pooled) | data/odds + data/shadow | judged 0. Seen (descriptive): -2.3% n149 (94 W, short prices) | forward, open |
Run 24 count: history 8 variants (LL1 4, LL2 4; all-time 516); forward 8 (LL1f 2, LL3 2, LL4 2, LL5 1, LL6 1; total 53). Lockbox looks so far: 2.
Run 24 result: no history variant positive with n >= 300 (no placebo, no lockbox look). Forward judged from Nov 9; seen-night prints are a code check only.
Output: research/code/r24/ll_hist_results.txt, research/fwd/ll.md.

## Run 25 (Researcher, 2026-11-10). BOOKS, NOT PLAYERS (Matt's focus). Registered before any of these were tested.
Looked at before registering: file layouts only (history: one Hard Rock line per player per game, one read per game, 123 distinct price
pairs; only 17 of 1,964 1 PM/-45 player pairs changed line, so a history line-shift test was dropped as untestable; data/featured snap
layout). No prices x results seen for any rule below. No key used.
Common history rules (MM1): as run 24 (work/shots45_lines, two-way lines, side price >= -200, 1u flat, regulation + OT, VOID = no bet,
Nov 1 2025 - Feb 28 2026 scored, Oct 2025 onward used only as prior months; folds = calendar months; game-clustered bootstrap 2,000; placebo
200 random-side shuffles for any variant positive with n >= 300; lockbox look #3 at p < 0.05/3 only for a frozen variant positive Nov-Feb
with n >= 300). Fair = proportional de-vig.
Common forward rules (MM2-MM5): as run 24 (data/odds reads with `others`, books fresh < 60 min, hold 0-15%, first qualifying read per
(game, player, line, side), price frozen, -200 or better, before puck, graded on data/shadow result, void = no bet). **Judged nights >=
2026-11-10 only**; earlier nights printed as a labelled descriptive check, never a result. Bar for each: n >= 300 graded, ROI > 0,
game-clustered one-sided p < 0.05/60 = 0.00083 (53 + 7 forward variants), mean CLV > 0 (CLV as Q1). Scorer research/code/r25/score_mm.py,
added to run_all.sh today.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| MM1 | 2026-11-10 | **Team-wide shading (history).** m(L) = mean Hard Rock fair over of all prior-month lines at line L (L with >= 50 prior lines, else the line is dropped). Per game-team with >= 4 such lines: s = mean over its lines of (fair over - m(L)) (Hard Rock leaning a whole team over or under). q20/q80 = quantiles of s over prior-month game-teams. MM1a FADE: s >= q80 -> UNDER on every line of that team; s <= q20 -> OVER on every line. MM1b FOLLOW: the opposite sides. 2 variants (both directions pooled each) | history shots45 | MM1a fade -5.1% n4,293 [-7.7,-2.8], folds -10.8/-4.7/-1.3/-5.5; MM1b follow -8.0% n4,291, every fold negative | failed |
| MM2 | 2026-11-10 | **Sharp vs soft split (forward).** B/C read. SHARP = pinnacle, novig, prophetx, lowvig; SOFT = draftkings, fanduel, betmgm, espnbet, betonlineag. Needs >= 2 sharp and >= 3 soft books (fresh, two-sided, hold 0-15%). sf = mean sharp fair over, tf = median soft fair over. Event abs(sf - tf) >= 0.03; side = over if sf > tf else under. MM2a: bet that Hard Rock side if EV vs sf >= 0; MM2b: EV vs sf >= +0.02. 2 variants | data/odds + data/shadow | judged 0 (starts tonight). Seen Oct 19-Nov 9 (descriptive): a +20.1% n31, b +23.3% n20 (rare: ~1.5 a night) | forward, open |
| MM3 | 2026-11-10 | **Gap persistence B -> C (forward).** Same game/player/line at the last B read and the first C read, >= 4 books at both, Hard Rock over AND under price identical at both. MM3a: EV vs the median fair >= +1% on the same side at B and at C -> bet it at C. MM3b: EV >= +1% at B and the median fair of that side rose >= 0.01 from B to C (books moved toward it) -> bet it at C. 2 variants | data/odds + data/shadow | judged 0. Seen (descriptive): a -9.1% n141; b 0-1 n1 (books almost never move toward a B gap by C) | forward, open |
| MM4 | 2026-11-10 | **Game total moves, props don't (forward).** data/featured: the game's snap taken with its A read (`pulls` has gid:A) and with its C read (gid:C); if missing, the game's earliest / latest snap before puck. Per book other than Hard Rock with a two-sided total (hold 0-15%): lam = Poisson mean with P(N > pt) / (1 - P(N = pt)) = proportional fair over (P(N > pt) for half points). G = median lam, >= 3 books at both snaps. dG = G(C) - G(A). Event abs(dG) >= 0.15 goals. Then every Hard Rock shots line of that game (both teams) at the first A read and the last C read with identical over and under prices: bet OVER if dG > 0 else UNDER at the C price. 1 variant | data/featured + data/odds + data/shadow | judged 0. Seen Nov 3-9 (descriptive): +16.7% n13 | forward, open |
| MM5 | 2026-11-10 | **Hard Rock line shift A -> C (forward).** Hard Rock main line for a player = his two-sided line with fair over closest to 0.5; La at the first A read, Lc at the last C read. Event Lc != La. MM5a FOLLOW: line raised -> OVER Lc, lowered -> UNDER Lc, at the C price; MM5b FADE: the other side. 2 variants | data/odds + data/shadow | judged 0. Seen (descriptive): follow -15.6% n136, fade -3.2% n124 | forward, open |
Run 25 count: history 2 variants (MM1; all-time 518); forward 7 (MM2 2, MM3 2, MM4 1, MM5 2; total 60). Lockbox looks so far: 2.
Run 25 result: MM1 failed (both variants negative, n > 4,000; no placebo, no lockbox look). Forward judged from Nov 10; seen-night prints are a code check only.
Output: research/code/r25/mm_hist_results.txt, research/fwd/mm.md.

## Run 26 (Researcher, 2026-11-11). BOOKS, NOT PLAYERS (Matt's focus). Registered before any of these were tested.
Looked at before registering: file layouts only (history: Hard Rock -45 price pairs are a strict 5-cent ladder, 112 distinct pairs, so a
"rare / off-ladder price" test was dropped as a repeat of the price-band and hold tests; the h2h addon `hist_addon_2026-10-19_h2h_saves.tgz`
holds one multi-book moneyline snapshot per day at 5:30 PM ET for 167 days Oct 2025 - Apr 2026, 9 books incl. hardrockbet and pinnacle,
totals on only 2 days so no total test; data/featured snap layout). No prices x results seen for any rule below. No key used.
Common history rules (NN1-NN2): as runs 24-25 (work/shots45_lines, two-way lines, side price >= -200, 1u flat, regulation + OT, VOID = no bet,
Nov 1 2025 - Feb 28 2026 scored, Oct 2025 onward used only as prior months; folds = calendar months; game-clustered bootstrap 2,000; placebo
200 random-side shuffles for any variant positive with n >= 300; lockbox look #3 at p < 0.05/3 only for a frozen variant positive Nov-Feb
with n >= 300). Moneyline: the addon snapshot of the line's date whose game matches (home, away, commence = shots45 start) and whose timestamp
is strictly before the line's -45 read `at` (else the game is dropped: no leakage). Book h2h fair = proportional de-vig, hold 0-15%.
Market p(team) = median over books other than hardrockbet (>= 4 books).
Common forward rules (NN2f, NN4-NN6): as runs 24-25 (data/odds reads with `others`, books fresh < 60 min, hold 0-15%, first qualifying read
per (game, player, line, side), price frozen, -200 or better, before puck, graded on data/shadow result, void = no bet). "Consecutive reads"
= two reads of the same game next to each other in time (any pulls). **Judged nights >= 2026-11-11 only**; earlier nights printed as a
labelled descriptive check, never a result. Bar for each: n >= 300 graded, ROI > 0, game-clustered one-sided p < 0.05/65 = 0.00077
(60 + 5 forward variants), mean CLV > 0 (CLV as Q1). Scorer research/code/r26/score_nn.py, added to run_all.sh today.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| NN1 | 2026-11-11 | **Props desk vs sides market (history).** s(team) = Hard Rock team shots lean exactly as MM1 (mean over the game-team's lines of fair over - m(L), m(L) from prior months, >= 4 lines). p = market p(team) to win (addon moneyline, rule above). In prior months fit OLS s = a + b x (p - 0.5) over game-teams; r = s - fit; q20/q80 = quantiles of prior r. NN1a FADE: r >= q80 -> UNDER every line of that team, r <= q20 -> OVER (Hard Rock's props lean more than the sides market explains); NN1b FOLLOW: the opposite sides. 2 variants | history shots45 + h2h addon | 634 of 924 Nov-Feb games had a snapshot before the -45 read. NN1a fade -3.7% n3,254 [-6.6,-0.7], folds -8.6/-2.3/-0.7/-8.5; NN1b follow -8.8% n3,251, every fold negative | failed |
| NN2 | 2026-11-11 | **Hard Rock's own moneyline off the market (history).** Same snapshot: h = Hard Rock de-vigged p(team) (both sides, hold 0-15%), p = market p(team). d = h - p. Event abs(d) >= 0.02. NN2a FOLLOW MARKET: d <= -0.02 (Hard Rock rates the team lower than the market) -> OVER every Hard Rock shots line of that team; d >= +0.02 -> UNDER (the opponent gets the mirror automatically). NN2b FOLLOW HARD ROCK: the opposite sides. 2 variants | history shots45 + h2h addon | Hard Rock's moneyline is almost never 2 pts off the market: 41 lines. NN2a -10.2% n41, NN2b -4.2% n41 | failed (n far below 300) |
| NN2f | 2026-11-11 | **Same, forward.** B or C shots read; the game's latest data/featured snap taken at or before the read and before puck; h2h from hardrockbet and >= 4 other books, each fresh (< 60 min before the snap), hold 0-15%; d, event and sides exactly as NN2 (team from the Hard Rock outcome's `team`). NN2fa follow market, NN2fb follow Hard Rock. 2 variants | data/featured + data/odds + data/shadow | judged 0 (starts tonight). Seen Nov 3-10 (descriptive): fa -9.0% n42, fb -8.6% n42 | forward, open |
| NN4 | 2026-11-11 | **Exchange steam, Hard Rock still (forward).** Consecutive reads, same player and line on Hard Rock both times with over AND under prices identical. X = mean fair over of novig and prophetx, using only exchanges fresh and two-sided at BOTH reads (>= 1). dX = X(later) - X(earlier). Event abs(dX) >= 0.03. Bet the Hard Rock side dX moved toward at the later read if EV vs X(later) >= 0. 1 variant | data/odds + data/shadow | judged 0. Seen (descriptive): 3-8 n11 | forward, open |
| NN5 | 2026-11-11 | **Whole market moves, Hard Rock stale (forward).** Consecutive reads, same player and line, Hard Rock over and under identical at both. Books fresh and two-sided at BOTH reads; per book change c = fair over(later) - fair over(earlier). Event: >= 3 books with c >= +0.015 and none with c <= -0.015 (or the mirror), and the median c over those books >= 0.02 in that direction. Bet the Hard Rock side toward the move at the later read if EV vs the later median fair (all fresh books) >= 0. 1 variant | data/odds + data/shadow | judged 0. Seen (descriptive): 2-4 n6 | forward, open |
| NN6 | 2026-11-11 | **Soft books move alone, fade it (forward).** Consecutive reads, Hard Rock over and under identical. SOFT and SHARP lists as MM2; books fresh and two-sided at both reads, >= 3 soft and >= 2 sharp. dT = soft median fair over change, dS = sharp mean fair over change (same books both reads). Event: abs(dT) >= 0.02 and dS x sign(dT) < 0.005 (the sharp books did not follow). Bet the Hard Rock side AGAINST the soft move at the later read if EV vs the later sharp mean fair >= 0. 1 variant | data/odds + data/shadow | judged 0. Seen (descriptive): 1-0 n1 | forward, open |
Run 26 count: history 4 variants (NN1 2, NN2 2; all-time 522); forward 5 (NN2f 2, NN4 1, NN5 1, NN6 1; total 65). Lockbox looks so far: 2. (No NN3: the rare-price idea was dropped before registering.)
Run 26 result: no history variant positive with n >= 300 (no placebo, no lockbox look). Forward judged from Nov 11; seen-night prints are a code check only.
Output: research/code/r26/nn_hist_results.txt, research/fwd/nn.md.

## Queued (not yet tested)
| id | rule idea | data | status |
|---|---|---|---|
| Q1 | Multi-book live pulls at no extra credit (a `bookmakers=` list of up to 10 costs the same as Hard Rock alone): shadow-log Hard Rock vs consensus at every pull | live feed | live since 2026-10-19; registered as Q1a-m (run 5), re-scored on all nights by research/code/fwd/score_fwd.py |
| Q2 | Lineup-news latency (Daily Faceoff promotion/demotion or linemate out vs an unchanged Hard Rock price) | data/state/lineups.json git history + data/odds | registered as Q2a-b (run 5), scored by score_fwd.py. Note: news landing after the last read (C) can never be bet; most events so far land after it |
| Q3 | Hard Rock -45 price vs other books' close (-5 min): does the consensus keep moving after -45, and is the direction predictable from features at -45? | historical pull, 10 credits/game, sample 100 games | queued |
| Q4 | P5 price check: in the Hard Rock app, build a same-game parlay "goalie Under saves + an opposing skater Under shots" on 3-5 games and compare its price with the product of the two singles. If it pays >= 0.95x the product (decimal), register P5 as a forward shadow test (no history can price SGPs) | one in-app look (Matt or a CEO screenshot) | queued |
| Q5 | Market-vs-market on the LIVE feed (Q1 data): after ~2 weeks, count Hard Rock sides beating the other 9 books' consensus by read time (morning, 1 PM, B, C), especially within 30 min of goalie/lineup news. History says ~0.1-0.5% of sides at fixed times; only news windows can change that | data/shadow (free) | queued |
| Q7 | **Returners' overs (post-hoc from T1, Nov-Feb seen, so NOT clean in history).** OVER when missed >= 1 (T1 definition). Nov-Feb is contaminated and the lockbox is too small (n ~40); judge forward only: needs a live missed-games field per shadow line (shadow `context` or lineup_history), registered with a start date after the field exists. Note the product's eligibility rules hold these players out (missed last game waits for lineup; back from 3+ sits 2 games) | live shadow log | registered forward as Q10 (run 12, shadow ctx.missed_last) |
| Q6 | Read A (1 PM) vs consensus: on night 1, 6 of 13 Q1a bets came from the 1 PM read (before lineups and goalies). If after ~2 weeks A-read sides beat consensus more often than B/C sides, register an A-read variant (the product cannot pick at A today) | score_fwd.py output, split by pull | registered as Q6a-c (run 9), forward from 2026-10-23, scored by research/code/r9/score_q6.py |
| Q12 | **Pinnacle-only gap (registered 2026-10-28 AFTER seeing Oct 19-27, so forward-only).** Shots, 45-min read (C): bet the side where Hard Rock's price beats Pinnacle's proportional no-vig fair by >= 5% EV, price -200..+120. Backtest Oct 19-27 (cutoffs chosen after looking): >= 5% 18-7 +11.47u (n25), >= 3% 29-21 +7.83u (n51), >= 7% 10-2 (n12). Overlap with live Gap + Guard picks not yet checked | `research/code/pin_move.py`, `data/odds/` C reads + `data/shadow/` results; judge forward only, bar n >= 300 + p < .0033 like Q1 | registered; forward scorer `research/code/score_q12.py` -> research/fwd/q12.md from 2026-11-03 (Oct 28-Nov 2: >= 5% 3-4 -1.03u n7) |
| Q13 | **Pinnacle moves between reads (registered 2026-10-28, forward only).** A Pinnacle no-vig move >= 2 pts between consecutive reads with Hard Rock's price unchanged. Shots Oct 19-27: 37 of 1,257 intervals moved >= 2 pts (33 of them 1 PM -> 90 min); Hard Rock flat on 7: 5-2 +1.92u, but at >= 1 pt (n28) 14-13 -2.33u and Hard Rock's price was ~5% worse than Pinnacle's new fair even when flat: no edge shown. Saves: 28 goalies at both reads, 1 move >= 2 pts (Skinner U25.5 Oct 25, Pinnacle U -126 -> -160 on the same line, BetOnline moved with it, FanDuel/DraftKings did not, Hard Rock moved 26.5 -> 25.5 and posted U +100, won) | `research/code/pin_move.py` | registered; scored forward (from Oct 28, Pinnacle 2+, HR price unchanged) in research/fwd/q19.md by `q19_pin_steam.py --md` from 2026-11-03 (Oct 28-Nov 2: 1-6 -5.13u n7) |
| Q14 | **Points, model-side OVER on the 0.5 line (registered 2026-10-28 AFTER seeing Oct 12-17, so forward only).** Hard Rock points, model chance of the over above the book's proportional fair: Oct 12-17 overs went 171-156 +7.4% (n327), gap >= 6% 31-29 +19.4% (n60); unders on the same rule 261-198 -2.0%. Six nights, Hard Rock-only prices, no other books; a lead, not a result | forward data from the points watch track (`data/paper_watch/points/`, shadow market points) | registered |
| Q19 | **Matt's Pinnacle-steam rule (asked 2026-11-03 6:54 AM; run AFTER seeing Oct 19-Nov 2, so forward only from Nov 3).** Shots (saves untestable: no saves reads kept). Consecutive reads: Pinnacle proportional no-vig moves >= 2 pts toward a side; the other books' median move toward it < 2 pts with >= 4 other books two-sided on both reads (hold 0-15%); Hard Rock posts the same line on both reads, price -200..+200 and >= Pinnacle's new fair at read 2; first signal per player per market per night; graded at read-2 price. Oct 19-Nov 2: 2,159 intervals, 91 Pinnacle moves >= 2 pts, 15 picks 5-10 -5.11u (hit 33% vs 52% needed), 1 overlaps the Record. Variants (>= 3 books; +120 cap; 1-pt move) all negative. Every Pinnacle 2+ move, any price: move side hit 47.3% vs Pinnacle's new fair 52.3% (n91): the move itself carried no information here. 2025-26 history has no Pinnacle and one read per game, so untestable without a paid historical pull (~60 credits/game for 3 reads x shots+saves, ~79K for the season) | `research/code/q19_pin_steam.py`; judge forward, bar n >= 150 graded + units > 0 | registered, not live |

## Run 22-LIVE (Run in the combined Hot-Prop-Homies repo on Nov 10, separately from the old repo's runs 22-26. Its JJ1-JJ3 ids are NOT the old repo's JJ1-JJ3; read them as JJ1L-JJ3L.) (Researcher, 2026-11-10; owner's question: does the NBA live rule help NHL?). Registered before any of these were tested.
No key used, no historical odds pull. History (hist_2025-26_hardrock.tgz, addon tgz) checked first: Hard Rock only, one -45 read (+1 PM on
144 games), Pinnacle only in 2-3 probe files, so the rule cannot run on history. Forward data only: data/odds (Pinnacle from Oct 19) +
data/shadow results (actual SOG; void = no TOI). ALL nights Oct 19 - Nov 9 are already seen through Q13/Q19, so this is DISCOVERY ONLY, not a test.

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| JJ1 | 2026-11-10 | **NBA pin_solo v2.6 ported to NHL shots, faithfully.** Consecutive reads a -> b of one game (A->B, B->C). Hard Rock main line (both sides, closest to even) quoted at the same line on both reads; Pinnacle two-sided on that same line both reads, hold 0-15%; Pinnacle proportional no-vig over chance moves >= 2 pts; side = direction of the move; Hard Rock price on that side at b: EV vs Pinnacle's new fair >= 0, -200..+200, last_update < 60 min before b. Other books ignored. Flag reads B/C only (b in {B, C}). First qualifying read per player per night. 1u at Hard Rock's b price. CLV = EV of that price vs Pinnacle's fair on the same line at the game's last read. 1 variant | data/odds + data/shadow | 33 bets 13-20 -8.28u ROI -25.1% [90% CI -52,+3], CLV +3.9% (n33). Over 2-7 -5.49u n9, under 11-13 -2.79u n24; 1.5 7-12 n19, 2.5 6-5 -0.08u n11, 3.5 0-3; A->B 30 bets -5.28u, B->C 3 bets 0-3; Oct 19-31 -2.41u n18, Nov 1-9 -5.87u n15 | failed (discovery) |
| JJ2 | 2026-11-10 | JJ1 vs the NHL Record (data/record shots singles): same / opposite side / new; results of the NEW bets only; Record OR JJ1 per night. Descriptive, 1 variant | + data/record/events.jsonl | same 6 (2-4 -2.73u), opposite 0, new 27 (11-16 -5.55u, ROI -20.5%, CLV +3.2%). Record Oct 19+ 62 bets 33-29 +3.83u, 2.8/night; Record OR JJ1 89 bets 44-45 -1.72u, 4.0/night | failed (discovery) |
| JJ3 | 2026-11-10 | Frequency: every Pinnacle 2+ pt move on a Hard Rock main line (same line both reads, any price): count per read pair; Hard Rock lag = Hard Rock's own no-vig move toward the same side < 1 pt at b, and whether it catches up (>= 1 pt) by the next read. Descriptive | data/odds | 130 moves in 22 nights (~6/night): 120 at 1 PM->90 min, 10 at 90->45 min. Hard Rock lagged (< 1 pt) on 82 of 125 (66%); of 72 lagged A->B moves only 7 caught up by C | descriptive |
Run 22 count: 1 variant tested (JJ1; JJ2-3 descriptive), forward variants unchanged at 42, historical unchanged at 484, lockbox looks still 2.
Code research/code/r22/jj22.py, output jj22_results.txt.


## Run 27 (Researcher, 2026-11-13, daily). BOOKS, NOT PLAYERS: book agreement. Registered before any of these were tested.
Discovery only: every stored night through 2026-11-12 was already seen (Q1, Q13, Q19, JJ overlap), so nothing below can pass. Forward collection starts with the 2026-11-13 reads. Code research/code/run27/disp.py (output disp_results.txt).

| id | date | rule (exact) | data | result | status |
|---|---|---|---|---|---|
| DP1 | 2026-11-13 | **Book agreement (dispersion), shots, reads B and C (about 90 and 45 min before tip).** For each (game, player, line) where Hard Rock posts both sides on that line at price -200..+200 and at least 5 other books have both sides on that same line (hold 0-15%, last_update < 60 min before the read): each book's proportional no-vig over chance; spread = max minus min of those chances; consensus = median. DP1a TIGHT: bet the side where Hard Rock EV vs the consensus is >= 0 AND spread <= 2 pts. DP1b DISPUTED: same, spread >= 4 pts. First qualifying read per player per line per night. 1u flat at Hard Rock's price; graded from the shadow result (void if none). CLV = Hard Rock's frozen price vs the consensus fair at the last read. 2 variants | data/odds (reads B, C, `others`) + data/shadow (result) | DP1a 29 graded -4.8% (CI -33..+23, CLV +2.0%); DP1b 247 graded +4.6% (CI -6..+14, CLV +2.3%); no forward bets yet. Discovery: no edge shown | DISCOVERY, judged forward from 2026-11-13. Forward bar = rule 4 of RESEARCH.md: n >= 150 graded, ROI > 0, 90% game-clustered CI > 0, CLV > 0 |


## Run 28 (2026-11-21, Researcher). Ideas registered before any test. Forward only from 2026-11-21 reads. Pass bar: n >= need graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0. Stored data only (markets stored: points, shots; no assists, no saves).

- R28a Points gap (Q12 ported to points). C read. Bet the HR points side where HR EV vs Pinnacle no-vig fair >= +5%, price -200..+120, first read per player/line/night. Need 300. Data: data/odds points, data/shadow. Overlap: Q12 (shots only), Q14 (model side, different rule).
- R28b LVA ported to shots. HR shot line >= 5% below the player's rolling SOG average (prior games, min 5): Under. >= 5% above: Over. Need 300 per side. Data: state/stats/20262027 game logs, data/odds. Overlap: no NHL track; NBA under_avg_skip/LVA2 is the parent.
- R28c Skater rest. Shots sides split by days since last game: 0-1 days vs 3+ days. Pre-registered direction: 3+ rest -> Over, 0-1 -> Under, mirror tracked. Need 300. Data: schedule.json history, stats logs.
- R28d Backup goalie environment. Opposing starter confirmed in goalies.json is not the team's most-started goalie this season. Bet Over HR shots on the other team's skaters. Need 300. Data: goalies.json history, odds. Overlap: Q2 (lineup news) partly; different trigger.
- R28e Total-level shot gap. HR team shot line vs total-implied team shots (featured game total split by team strength from the stats file). Forward only. Need 300. Data: data/featured, data/odds. Overlap: MM1 (team shading, failed) and MM4 (total moves). This is a level test, not a move test.
- R28f Points line vs rolling average (LVA on points). Same rule as R28b on HR points lines. Need 300 per side. Data: stats logs, data/odds.
- R28g Points drift (LL1f ported to points). A read vs last C read, HR points fair moved >= 0.01; FOLLOW and FADE at C price. Need 300. Overlap: LL1f (shots).
- R28h Assists: NOT TESTABLE. Not stored. Proposal to CEO (credits are Matt's call).

## Run 29 (Researcher, 2026-11-21 run; registered 2026-11-25 run, before any of these were tested). POINTS MARKET, PRICE TIMING AND HOLD.
Discovery = stored shadow nights through 2026-11-25 (points rows in data/shadow). Forward = nights after this registration (first forward night 2026-11-26). Pass bar: n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0. Nothing here is a re-run of Q1-Q24, R28, LL, MM, NN, JJ or DP1; points rows only (shots already covered).

- R29a Points: open vs close price, same side (price timing). Base: points rows where the HR open read (open, pull A or B) and close read (close) both exist, line one per player/night, price -200..+120 at each read, consensus open fair EV >= 0 at the open read. Bet the side at its OPEN price, and separately at its CLOSE price. Metric: ROI at open price vs ROI at close price (paired by row), CLV = close fair minus open price implied. Question: is the early price better than the late price on points? Overlap: none on points.
- R29b Points low-hold lines. Base: points rows at the close read, HR close hold <= 0.06 (cheap overround), price -200..+120, the FAVORITE side (consensus fair over or under > 0.5) bet at its close price (no EV filter). Amended before any test ran: betting every side of a line would be two bets per line and built-in hold loss, so one side per line. Metric: ROI, 90% game-clustered CI, CLV. Mirror (hold >= 0.09) tracked for context only, not a pass.
- Placebo for both: shuffle results within night (500 draws); report the share of placebo ROIs >= actual.

Results (run 29, 2026-11-21 run; discovery through 2026-11-25; details in LOG.md):
- R29a: VOID as registered. The EV >= 0 gate selects 0 of 4,139 points rows (best open EV median -6.5%, max -4.6%). Descriptive deviation (post-hoc, not a pass test): highest-EV side, open -8.7% n2,596 vs close -8.8%, no timing edge. Status: failed (no timing edge); gate void.
- R29b: n 2 favorites at close hold <= 0.06 (1-1). Untestable on stored data (points hold median 7.0%). Mirror hold >= 0.09 favorites -9.2% n178 (context). Status: untestable; mirror noted.

## Run 30 (Researcher, 2026-11-24 daily run; registered before any of these were tested). POINTS: HARD ROCK VS THE CONSENSUS (new market for the book-comparison priority)
Discovery = every stored shadow night through 2026-11-25 (points rows with result). Forward = nights from 2026-11-26 on (none yet). Not a re-run of R29a/b (price timing and low hold) or of R28a (Pinnacle-only gap).
Population: data/shadow rows, market = points, with open.cons_fair_over_med present (median fair over of the other books on the same line, fresh, hold 0-15%) and Hard Rock over and under both posted at open. Each side s: consensus fair q_s (q_over = cons_fair_over_med, q_under = 1 - q_over), EV_s = q_s x decimal(HR price_s) - 1. One bet per row: the side with the higher EV, if that EV clears the variant bar and the HR price is -200..+200. Result W/L/P from the row's graded result for that side (push = P, no result = void). 1u flat at HR's open price.
- PT1 bar: EV >= +2%.
- PT2 bar: EV >= 0%.
CLV = HR's own no-vig fair for the side at the close read, times the open decimal price, minus 1 (proxy only: the close is Hard Rock's, not the consensus; flagged as such).
Metric: n, W-L, units, ROI, 90% game-clustered bootstrap (2,000 draws), CLV mean, shuffle placebo (results permuted within night, 500 draws, share of placebo ROI >= actual).
Pass bar: RESEARCH.md rule 4 (n >= 150 graded forward, ROI > 0, 90% lower bound > 0, CLV > 0). Discovery cannot pass. Expected false positives with 2 variants: about 0.1.
Code: research/code/r2026_11_24/pt_points.py.

## Run 31 (Researcher, 2026-11-25). POINTS LINE MAJORITY (LL6 ported to points). Registered before any of these were tested.
Discovery = every stored odds night with points through 2026-11-25 (points rows were already seen by Q14, R28 and R29/R30, but this rule is new, so discovery only). Forward = nights from 2026-11-26 on (none yet). Not a re-run of LL6 (shots line majority, forward since Nov 9), PT1/PT2 (points price vs consensus fair, same line), or R29a/b (price timing and hold).
Population: data/odds reads B and C with markets.points (Hard Rock) and `others` (fresh < 60 min at the read, two-sided, hold 0-15%).
Main line per book for a player = the two-sided line whose proportional no-vig over chance is closest to 0.5. Hard Rock's line = the same rule on Hard Rock.
Event: at least 3 other books have a main line for that player, and a strict majority of them sit ABOVE Hard Rock's line: bet Hard Rock OVER. A strict majority BELOW: bet Hard Rock UNDER. Price on Hard Rock -200..+120 (no EV filter). First qualifying read per (night, game, player). 1u flat, graded from the data/shadow points result (void = no bet).
- PL1 Points line majority (the rule above). 1 variant.
- PL1 forward from 2026-11-26 only. Discovery reported as a labelled check.
CLV = the median no-vig chance of the other books on the same Hard Rock line at the game's last read (fresh, two-sided, hold 0-15%), for the bet side, times the frozen Hard Rock decimal price, minus 1. Proxy for the close (the books' own last read, not a closing line).
Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0). Placebo: results shuffled within night, 500 draws, share of placebo ROI >= actual.
Code: sports/nhl/research/code/run31/pl1_points_line_majority.py (output pl1_results.txt).

## Run 31 (Researcher, 2026-11-25). POINTS LINE MAJORITY (LL6 ported to points). Registered before any of these were tested.
Discovery = every stored odds night with points through 2026-11-25 (seen by Q14, R28 and R29/R30 for points, so discovery only). Forward = nights from 2026-11-26 on. Not a re-run of LL6 (shots line majority, forward since Nov 9), PT1/PT2 (points price vs consensus fair, same line), or R29a/b (price timing and hold).
Population: data/odds reads B and C with markets.points (Hard Rock) and `others` (fresh < 60 min at the read, two-sided, hold 0-15%).
Main line per book for a player = the two-sided line whose proportional no-vig over chance is closest to 0.5. Hard Rock's line = the same rule on Hard Rock.
Event: at least 3 other books have a main line for that player, and a strict majority of them sit ABOVE Hard Rock's line: bet Hard Rock OVER. A strict majority BELOW: bet Hard Rock UNDER. Price on Hard Rock -200..+120 (no EV filter). First qualifying read per (night, game, player). 1u flat, graded from the data/shadow points result (void = no bet).
- PL1 Points line majority (the rule above). 1 variant.
CLV = the median no-vig chance of the other books on the same Hard Rock line at the game's last read (fresh, two-sided, hold 0-15%), for the bet side, times the frozen Hard Rock decimal price, minus 1. Proxy for the close (the books' own last read, not a closing line).
Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0). Placebo: results shuffled within night, 500 draws, share of placebo ROI >= actual.
Code: sports/nhl/research/code/run31/pl1_points_line_majority.py (output pl1_results.txt).
Result (2026-11-25 run): 3 graded bets in discovery (2-1, 0.00u). The rule almost never fires: other books rarely carry two-sided points lines in data/odds. NO RESULT. Forward from 2026-11-26 stays open but needs a points-coverage check before its count means anything.
## Run 31 (Researcher, 2026-11-25 daily). TWO-STEP PINNACLE TREND, NHL port of N31 (NBA). Registered before any of these were tested.
Ids T31a/T31b (T = trend; Run 29 and Run 30 ids are taken by other registrations). Discovery = every stored odds night (data/odds, 44 nights through 2026-11-25). Forward = nights from 2026-11-26 on. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, mean CLV > 0). Code: research/code/run31/trend_n31_nhl.py. Stored data only: data/odds fetches with pulls A, B, C, D; data/shadow rows for grading (result.actual, toi check as in r22/jj22.py).
Population: each game with pulls A, B and C in data/odds; markets shots and points (both as stored). Pinnacle two-sided on the same (player, line) at A, B and C (hold <= 15%, de-vigged fair over fA, fB, fC). Trend UP: fB - fA >= +1 pt, fC - fB >= +1 pt, fC - fA >= +3 pts, side OVER. Trend DOWN: mirror, side UNDER. Hard Rock two-sided on that line at C. Hard Rock price on the bet side -200..+200 at C. First per player/market/night.
- T31a FOLLOW the trend at Hard Rock's C price.
- T31b FADE the trend: bet the opposite side at Hard Rock's C price (-200..+200).
Metrics: as N31 (n, W-L, units, ROI, 90% game-clustered CI, CLV vs Pinnacle D-read fair, shuffle placebo within night). Split by market and side.

## Run 32 (Researcher, 2026-11-26 daily). SHOTS: HARD ROCK PRICE vs OTHER BOOKS' BEST RAW PRICE (book comparison, priority 2). Registered before any test.
Id S32a. Not a re-run of Q12 (vs Pinnacle fair), PT1/PT2 (points vs consensus fair) or DP1 (dispersion). Discovery = every stored odds night through 2026-11-25; forward from 2026-11-26. Pass bar: rule 4.
Population: data/odds reads B and C, market shots, HR two-sided on a line also two-sided on >= 3 other books (hold <= 15%) at that same line. Bet the side where HR's decimal price is >= 5% above the MEDIAN raw decimal price of the other books for that side (HR is the longest price in the room, a pure price-shop test, no de-vig), HR price -200..+200. First read per player/night. 1u flat, graded from data/shadow.
- S32a: the rule above. CLV vs the median of other books' no-vig for the side at the last read, on HR price.
Code: research/code/run32/price_shop_s32.py.

## Run 33 (Researcher, 2026-11-27 daily). HARD ROCK LAGS THE CONSENSUS MOVE (line movement + book comparison, priorities 1-2). Registered before any test.
Id H33a. Not a re-run of T31 (Pinnacle-only two-step trend), Q12, S32a (static price shop) or LL6 (line majority). It asks whether Hard Rock is slow when the OTHER books move. Discovery = every stored odds night through 2026-11-26; forward from 2026-11-27. Pass bar: rule 4.
Population: market shots, games with pulls A and C. Same (player, line) two-sided at HR and on >= 3 other books at BOTH A and C (hold <= 15%). Consensus fair = median over other books of the no-vig over chance. Event: consensus moves >= 2 pts toward a side from A to C AND HR's own no-vig moves < 0.5 pt that way. Bet that side at HR's C price, -200..+200. First per player/night. 1u flat, graded from data/shadow.
- H33a: rule above. CLV = median of other books' no-vig for the side at the last read after C, times HR price, minus 1. Over/under split is labelled post hoc.
Code: research/code/run33/hr_lag_h33.py.

## Run 34 (Researcher, 2026-11-28 daily). HR MOVES ALONE + EARLY-READ PRICE TIMING (priorities 1 and 3). Registered before any test.
Ids H34a, H34b, P34a, P34b. Not a re-run of H33a (others move, HR does not), T31 (Pinnacle two-step), S32a or Q1 (static gap at B/C). Discovery = every stored odds night through 2026-11-27; forward from 2026-11-28. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0).
- H34a/H34b HR solo move, shots. Same (player, line) two-sided at HR and >= 3 other books at A and C (hold <= 15%). Event: HR's own no-vig over chance moves >= 2 pts A->C toward side S while the other books' median moves < 0.5 pt toward S. H34a FOLLOW: bet S at HR's C price. H34b FADE: bet the opposite side at HR's C price. Price -200..+200, first per player/night. CLV = others' median no-vig at the last read after C, times HR price, minus 1.
- P34a/P34b Early read, shots. Read A, HR two-sided, >= 3 other books, side with EV vs others' median fair >= +3% at HR's A price (-200..+200), first per player/night. P34a bets at the A price. P34b = same rows, same side, at HR's C price if the line is unchanged (paired timing comparison; EV filter set at A only). CLV as above.
Code: research/code/run34/h34_p34.py.

## Run 35 (Researcher, 2026-11-29 daily). DOES THE EARLY HR EDGE PERSIST, OR DOES HR CORRECT BY C? (price timing + book comparison, priorities 2-3). Registered before any test.
Ids E35a, E35b. Splits the P34a population (shots, read A, EV >= +3% vs others' median fair at HR's A price, -200..+200, first per player/night, >= 3 other books) by what HR does by read C. Tests whether P34a's lead is a real stale-price edge (should persist, or HR corrects and the bet beats the C price) or noise. Not a re-run of P34a (the pooled rule). Discovery = every stored night through 2026-11-28; forward from 2026-11-29. Pass bar: rule 4.
- E35a PERSIST: same (player, line) still two-sided at C and EV >= +3% on the same side vs others' median at C (HR still stale). Bet at the A price.
- E35b CORRECTED: same line at C, EV < 0 on that side at C (HR repriced or others moved toward HR). Bet at the A price. Prediction if the A price is a real edge: E35b beats the C price by the most.
Metrics as P34. CLV = others' median no-vig at last read after C, times A price, minus 1. Code: research/code/run35/e35.py.

## Run 36 (Researcher, 2026-11-27 scheduled slot, run on the 2026-11-30 clock). CONSENSUS OVERREACTION: FADE THE OTHER BOOKS' MOVE WHEN HR STAYS PUT (book comparison, priority 2). Registered before any test.
Id H36a. Mirror of H33a (same population, same trigger, opposite side). H33a asked whether Hard Rock lags a consensus move (follow it, lost -14.3%). H36a asks the other way: when the other books move >= 2 pts and Hard Rock does not, is the consensus side already overpriced, so the opposite side at HR's C price wins? Not a re-run of H33a's bet: it is the opposite bet, so it is a separate test, but the rows are the same nights, so it is NOT independent of H33a and cannot pass on existing data alone.
Population: shots, games with pulls A and C, same (player, line) two-sided at HR and >= 3 other books at both reads (as H33a). Trigger: consensus moves >= 2 pts A->C toward side S AND HR's own no-vig moves < 0.5 pt that way. Bet the OPPOSITE side at HR's C price, -200..+200, first per player/night, 1u flat, graded from data/shadow.
Discovery = every stored odds night through 2026-11-29 (seen for H33a). Forward = games from 2026-11-30 onward. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% lower bound > 0, CLV > 0). Over/under split is post hoc.
Code: research/code/run36/h36_fade.py.

## Run 37 (Researcher, dated 2026-11-28 scheduled run; registered before any test). CROSS-MARKET STALE PRICE: SHOTS MOVE, SAME PLAYER'S POINTS STALE (priority 1 line movement, priority 4 new market pairing)
Ids X37a (follow), X37b (fade). New: no closed or active idea moves one market and bets a different market of the same player. Not a re-run of H33a/H36a (shots, others move, same market), H34 (same market, HR alone) or PL1/PT1/PT2 (points vs others only).
Population: reads B and C (AMENDED before any result was computed: NHL points are stored at reads B and C only, never at A; the 90->45 min window replaces A->C). Source market shots. Same (player, line) two-sided at HR at B and C (hold <= 15%); HR shots no-vig over moves >= 2 pts B->C toward side S (over: move >= +0.02; under: move <= -0.02). Target = points for the same player at HR: at C, the points line with fair over closest to 0.5 (two-sided, hold <= 15%), also two-sided at B on that same line, with HR points no-vig over unchanged (|move| < 0.5 pt).
- X37a FOLLOW: bet the points side S at HR's C price, -200..+200, first per player/night.
- X37b FADE: bet the opposite points side at HR's C price, same rows.
CLV = others' median no-vig of the points side at the last read after C (>= 3 other books), times HR price, minus 1. Over/under split labelled post hoc. Discovery = every stored odds night through 2026-11-27; forward = nights after this registration commit. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0).
Code: sports/nhl/research/code/run37/nhl_x37.py (output nhl_x37_results.txt).

## Run 37b (Researcher, 2026-11-30 daily). PINNACLE AS THE EARLY-READ JUDGE (book comparison + price timing, priorities 2-3). Registered before any test.
Ids H37a, H37b. P34a/E35 judged read A against the MEDIAN of other books; Q12 judged Pinnacle at B/C; Q22 only filtered Q1b at A. Nothing bets read A on Pinnacle alone. Not a re-run of P34a (median fair), Q12 (reads B/C) or Q22a/b (Q1b filter). Discovery = every stored odds night through 2026-11-29; forward from 2026-11-30. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0).
Population: shots, read A, Pinnacle two-sided on the same (player, line) as HR (hold <= 15%), HR two-sided. Bet the side with EV vs Pinnacle's no-vig fair >= +3% at HR's A price (-200..+200). First per player/night. 1u flat, graded from data/shadow.
- H37a: bet at HR's A price. CLV = Pinnacle no-vig at the last read after C (same line), times A price, minus 1.
- H37b: same rows and side at HR's C price if the line is unchanged and HR still two-sided (paired timing). Over/under split post hoc.
Code: research/code/run37/h37.py.

## Run 39 (Researcher, 2026-11-30 daily; date of the run, the 11-29 slot already has Run 35). EXCHANGES AS THE FAIR: POINTS PORT AND SHOTS PAIRED WITH PINNACLE. Registered before any test.
Ids L36a, L36b. Reference fair = mean of the no-vig over fairs of novig and prophetx on the same player, line and side (each passes the 0-15% hold check; at least one present). This is LL5 (forward, open since 2026-11-09) extended: L36a on points (LL5 was shots only), L36b on shots with a Pinnacle filter.
- L36a: points market, reads B or C (first qualifying read per player/market/night), Hard Rock two-sided on the line, bet the side with EV vs the reference >= +2% at HR's price, -200..+200. Points coverage in data/odds is thin, so an n below 30 graded is reported as untestable, not as a result.
- L36b: shots market, same reads and same reference, EV >= +2%, AND Pinnacle's no-vig fair on the bet side is at or above the HR implied probability (Pinnacle does not disagree with the price). Pre-registered filter. Not a re-run of LL5 (LL5 has no Pinnacle filter and is already forward).
- Discovery = every stored odds night through 2026-11-29; forward = nights dated 2026-11-30 and later. Stored data only: data/odds, data/shadow results, CLV_pin = Pinnacle's no-vig at the last later read. No odds pull.
- Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered lower bound > 0, CLV > 0).
Code: sports/nhl/research/code/run36/x36_exchange.py, output x36_results.txt.
Finding (2026-11-30, discovery only): L36a points n 223 graded, 103-120, ROI +0.7% [90% CI -13.4, +14.9], CLV +4.4% (n 131): no candidate. L36b shots + Pinnacle filter n 281 graded, 146-135, ROI +4.6% [-5.2, +14.0], CLV +3.4% (n 237): lead, CI crosses zero. Recommendation: forward from 2026-11-30 via an Engineer scorer; no Lab card (subset of LL5, already forward).

## Run 38 (Researcher, 2026-11-30 scheduled run; registered before any test). B-READ PERSISTENCE OF THE PINNACLE GAP (price timing + book comparison, priorities 2-3)
Honest note: this is the read-B version of E35a/E35b (read A, closed as lead only). It is a variant, not a new market, and is counted as one variant.
- H38 (NHL shots). Reads B and C. Judge: Pinnacle alone (two-sided, fresh < 60 min before the read, hold 0-15%), no-vig proportional, as H37. Bet at B: Hard Rock side with EV >= +3% vs Pinnacle fair at B, price -200..+200, first qualifying read per player per night, 1u flat, graded from the shadow result (void if no TOI).
- H38a PERSIST: that side still has EV >= 0 vs Pinnacle fair at C. Graded at the B price.
- H38b FLIP: EV < 0 at C. Same rows, B price.
- CLV: no read after C, so the C-read Pinnacle fair is reported as a proxy only.
- Discovery = all stored nights (through 2026-11-29). Forward from 2026-11-30 (none yet). Pass bar for any forward read: rule 4 (n >= 150 graded, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Stored data only, no key.
- Code: sports/nhl/research/code/run38/h38.py, output h38_results.txt.

## Run 40 (Researcher, 2026-12-01 daily; registered before any test). EXCHANGE-LED MOVE: NOVIG/PROPHETX MOVE, HARD ROCK STAYS PUT (line movement + book comparison, priorities 1-2)
Ids X40a (follow), X40b (fade). New: H33a/H36a used the median of all other books; no closed idea uses the two exchanges' (order-book, no-house) movement as the trigger. L36/LL5 use the exchanges as a static fair, not as a mover. Not a re-run of T31 (Pinnacle).
Population: shots (and points at reads B->C), same (player, line) two-sided at HR at both reads and at novig and/or prophetx at both reads (each hold 0-15%; exchange fair = mean of those present). Trigger: exchange no-vig over moves >= 2 pts toward side S (A->C for shots; B->C for points) AND HR's own no-vig moves < 0.5 pt toward S.
- X40a FOLLOW: bet S at HR's C price. X40b FADE: bet the opposite side, same rows. Price -200..+200, first per player/night, 1u flat, graded from data/shadow. CLV not computable in NHL (no read after C).
- Discovery = every stored odds night through 2026-11-30; forward from 2026-12-01. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% CI > 0, CLV > 0). Over/under split post hoc.
Code: sports/nhl/research/code/run40/x40.py.

## Run 41 (Researcher, 2026-12-01 second daily run; registered before any test). BOOK COVERAGE: BOOKS PULL A PLAYER'S PROP, HARD ROCK KEEPS IT (line movement + book comparison, priorities 1-2)
Ids Y41a, Y41b, Y41c. New: every closed move/gap idea reads PRICES on lines both books post. None uses a book's decision to stop posting a player (coverage) as the signal. The queued "HR line age" idea used last_update (poll time) and was dropped; this does not use last_update.
Markets: shots, points. Reads: early read E = A for shots, B for points (points are stored at B and C only); late read C (~45 min before start). "Lists the player" = the book has any outcome with that player id in that market (any line).
- Y41a DROP-UNDER: a book DROPS the player if it lists him at E, does not list him at C, and still lists at least one other player in that market for that game at C (so it did not just drop the game). Trigger: >= 2 other books drop the player. HR main line at C (two-sided, no-vig over closest to 0.5) must exist. Bet UNDER at HR's C price.
- Y41b DROP-OVER: same rows, bet OVER (the mirror; both cannot be the edge).
- Y41c THIN-UNDER (static, read C): HR posts the player two-sided at C, <= 1 other book lists him in that market, while the median other-book count per HR-listed player in that game and market is >= 3. Bet UNDER at HR's C price.
- All: price -200..+200, first per player per market per night, 1u flat, graded from data/shadow (DNP/no-TOI void). Baseline printed for context: every HR main-line UNDER at C (same filters), so an under-bias is not mistaken for a coverage signal. CLV: not computable (NHL has no read after C).
- Discovery = every stored odds night through 2026-11-30; forward from 2026-12-02. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Discovery bar to earn a forward test + Lab card: n >= 60 graded, ROI > baseline under ROI by >= 5 pts, 90% CI lower bound > 0.
Code: sports/nhl/research/code/run41/y41.py.
Finding (2026-12-01, discovery only): Y41a n 1 graded / Y41b n 2 (untestable, drops too rare); Y41c n 109 graded ROI +2.1% [-11.2, +15.5] vs baseline unders -4.8%. Recommendation: closed, no candidate, no Lab card.

## Run 42 (Researcher, 2026-12-02 daily; registered before any test). GAME-LEVEL HR SHADE + PINNACLE HOLD WIDENING (book comparison + line movement, priorities 1-2)
Ids Z42a, Z42b. New: every closed gap idea judges one player at a time, where HR's gap is mostly noise. Z42a uses the average HR-vs-consensus gap across a whole game's shots board as a noise-reduced read of HR's systematic shading. Z42b uses a change in Pinnacle's HOLD (not its price) as the signal; hold-as-signal was only tested on HR's own hold (Run 29), never Pinnacle's change.
- Z42a (shots, read C): per game, main HR line per player (no-vig over closest to 0.5) with >= 3 other books two-sided on the same line; need >= 5 such players. Shade = mean(HR no-vig over - median other books' no-vig over). Trigger |shade| >= 2 pts. shade > 0 (HR overs priced richer than market): bet UNDER on every such player at HR's C price; shade < 0: bet OVER. Mirror (the opposite side) printed as the control.
- Z42b (shots): same player/line rows; Pinnacle hold at C minus at A >= 3 pts (same line, two-sided both reads). Bet UNDER at HR's C price (hypothesis: widening = uncertainty/news, overs are the public side). Mirror OVER printed. Baseline: all unders on the same rows.
- Price -200..+200, one bet per player per night, 1u flat, graded from data/shadow (void without TOI). CLV not computable (NHL has no read after C).
- Discovery = every stored odds night through 2026-12-01; forward from 2026-12-02. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Discovery bar for a forward test + Lab card: n >= 60 graded, ROI > 0 and CI lower bound > 0. Over/under split post hoc.
Code: sports/nhl/research/code/run42/z42.py.

## Run 43 (Researcher, 2026-12-06 daily; registered before any test). PINNACLE CHALK/DOG CALIBRATION AT HARD ROCK (book comparison + price level, priority 2)
Ids Z43a (chalk), Z43b (dog). New: no closed idea buckets bets by the PRICE LEVEL of the sharp fair (favourite-longshot on props). S3 was moneylines; AA/CC/DP tests are attention or dispersion. Not a re-run of H37a/L36 (those bet an EV gap; this bets a probability bucket regardless of the gap).
- Population: shots, read C, HR main line per player (no-vig over closest to 0.5), Pinnacle two-sided on the SAME line (hold 0-15%). pP = Pinnacle no-vig prob of the side.
- Z43a CHALK: bet the side with pP >= 0.58 at HR's price (-200..+200). Z43b DOG: bet the side with pP <= 0.42. First per player/night, 1u flat, graded from data/shadow. Baseline printed: all main-line HR bets at C on both sides. Chalk/dog are mirrors of one line, so they cannot both be the edge; over/under split post hoc.
- CLV: not computable in NHL (no read after C). Discovery = every stored night through 2026-12-05; forward from 2026-12-06. Pass bar: rule 4 (n >= 150 graded forward, ROI > 0, 90% game-clustered CI > 0, CLV > 0). Discovery bar for a forward test + Lab card: n >= 150 graded, ROI > 0, CI lower bound > 0.
Code: sports/nhl/research/code/run43/z43.py.

## Run 44 (Researcher, 2026-12-08 daily; registered before any test). PINNACLE HOLD LEVEL AS A CONFIDENCE FILTER ON THE PINNACLE EV GAP (book comparison, priority 2)
Ids Z44a (low hold), Z44b (high hold). New: H37a/L36 bet the HR-vs-Pinnacle EV gap with no regard to how tight Pinnacle's own two-way is; Z42b tested hold CHANGE (untestable), not hold LEVEL. Hypothesis: a tight Pinnacle two-way (low overround) is a more confident fair, so the gap there is real and the wide-hold gap is noise.
- Population: shots, read C, HR main line per player, Pinnacle two-sided on same line (hold 0-15%). Side with EV >= +2% vs Pinnacle no-vig fair at HR's price (-200..+200). Pin hold = BE(over)+BE(under)-1. Z44a: Pinnacle hold <= median hold of the population; Z44b: above. First per player/night, 1u flat, graded from data/shadow. Baseline: all such EV>=+2% rows.
- CLV not computable in NHL. Discovery = every stored night through 2026-12-07; forward from 2026-12-08. Pass bar rule 4 (n >= 150, ROI > 0, 90% CI > 0, CLV > 0). Discovery bar for forward + Lab card: n >= 60, ROI > 0, CI lo > 0.
Code: sports/nhl/research/code/run44/z44.py.

## Run 45 (Researcher, 2026-12-10 daily; registered before any test). PUCK-TIME BUCKET OF THE PINNACLE GAP + HR RAW PRICE BEATS PINNACLE RAW PRICE (book comparison + price timing, priorities 2-3)
Ids Z45a (early C read), Z45b (late C read), Z45c (HR raw payout beats Pinnacle raw payout by >= 15 cents). New: Z44 split the EV gap by Pinnacle hold; nothing splits it by time of day (C read time as proxy for puck drop; early slate = fewer sharp eyes). Z45c uses RAW payouts (no de-vig): where HR's decimal price exceeds Pinnacle's same-side decimal price by >= 0.15 on the same line, ignoring holds (R32 compared the best of other books, not Pinnacle alone, and with de-vig).
- Population: shots, read C, HR main line per player (no-vig over closest to 0.5), Pinnacle two-sided on same line (hold 0-15%). Z45a/b: side with EV >= +2% vs Pinnacle no-vig fair at HR price (-200..+200); a = C read before 18:00 ET, b = at/after 18:00. Z45c: either side where dec(HR) - dec(Pin) >= 0.15, price -200..+200. First per player/night, 1u flat, graded from data/shadow.
- CLV not computable in NHL. Discovery = stored nights through 2026-12-09; forward from 2026-12-10. Pass bar rule 4 (n >= 150, ROI > 0, 90% CI > 0, CLV > 0). Discovery bar for forward + Lab card: n >= 60, ROI > 0, CI lo > 0.
Code: sports/nhl/research/code/run45/z45.py.

## Run 46 (Researcher, 2026-12-11 daily; registered before any test). TEAM-CLUSTERED PINNACLE GAP + PLAYER-LEVEL GAP PERSISTENCE (book comparison, priority 2)
Ids Z46a, Z46b. New: closed gap ideas judge each player alone (Z42a used HR vs the median, not Pinnacle, and both teams). Z46a asks whether a Pinnacle gap shared by several same-team players in one game (a team-level HR mispricing, not one-off noise) is real; Z46b asks whether the same player's HR-vs-Pinnacle gap repeats night to night.
- Population: read C, shots, HR main line per player, Pinnacle two-sided same line, price -200..+200, side with EV >= +2% vs Pinnacle no-vig at HR's price. First per player per night, 1u flat, graded from box. Baseline = all such EV >= +2% bets.
- Z46a: bet only when >= 3 players of the SAME team in the same game have a qualifying gap on the SAME side (side = over or under). Team from the odds fetch where present, else skipped.
- Z46b: bet only when the same player had a qualifying gap (EV >= +2%) on the same side on his previous stored night with a C read.
- CLV: not computable (NHL has no read after C). Discovery = all stored nights through 2026-12-10; forward from 2026-12-11. Pass bar rule 4 (n >= 150 fwd, ROI > 0, 90% CI > 0, CLV > 0). Discovery bar for forward + Lab card: n >= 60 graded, ROI > baseline by >= 5 pts, 90% CI lower bound > 0.
Code: sports/nhl/research/code/run46/z46.py.

## Run 48 (Researcher, 2026-12-13 daily; registered before any test). LINE-LEVEL x SIDE PRICING CELLS + PINNACLE GAP BY SIDE (book comparison / calibration, priority 2)
Ids Z47a, Z47b. New: Z43 bucketed by Pinnacle probability, not by the line number itself; no closed idea splits HR shots pricing by the line level (the book may shade a specific number, e.g. unders at 3.5).
- Population: read C, shots, HR main line per player (two-sided no-vig over closest to 0.5), price -200..+200, 1u flat, graded from box. One bet per player per night per side.
- Z47a: 6 cells = side (over/under) x line band (<= 2.5, 3.5, >= 4.5), bet EVERY HR main-line side in the cell at HR's price. Multiple-comparison control: 6 cells, a cell counts only if its 98.3% bootstrap CI (1 - 0.10/6) lower bound > 0 (reported as the 90% CI plus the 98.3% CI).
- Z47b: Pinnacle gap bets (EV >= +2% vs Pinnacle no-vig, same line) split by side: over, under (2 cells). Same CI rule with 2 cells (95%).
- CLV: not computable. Discovery = all stored nights through 2026-12-12; forward from 2026-12-13. Discovery bar for forward + Lab card: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nhl/research/code/run48/z47.py.

## Run 49 (Researcher, 2026-12-14 daily; registered before any test). HARD ROCK'S OWN HOLD AS A FILTER (book comparison / price cost, priority 2)
Ids Z48a, Z48b. New: Z44 split the Pinnacle gap by PINNACLE hold; nothing conditions on HR's own two-way hold. Hypothesis: a tight HR two-way means a small hold paid per bet and a more confident HR number, so HR-vs-Pinnacle gaps there are real; a wide HR hold may be where HR shades.
- Population: read C, shots, HR main line per player, price -200..+200, one bet per player per night, 1u flat, graded from box. HR hold = BE(over)+BE(under)-1.
- Z48a: Pinnacle gap bets (EV >= +2% vs Pinnacle no-vig, same line), split at the median HR hold of the discovery population: LOW vs HIGH (2 cells, 95% CI).
- Z48b: every HR main-line side (no gap needed) in the bottom third of HR hold, by side over/under (2 cells, 95% CI).
- CLV not computable (NHL has no read after C). Discovery = all stored nights through 2026-12-13; forward from 2026-12-14. Discovery bar for forward + Lab card: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nhl/research/code/run49/z48.py.

## Run 50 (Researcher, 2026-12-15 daily; registered before any test). GAP SIZE DOSE-RESPONSE + HR-VS-PINNACLE HOLD (book comparison, priority 2)
Ids Z49a, Z49b. New: closed gap ideas use one EV >= +2% threshold; none ask whether a bigger gap pays more (dose-response, a real mispricing should scale), and none compare HR's hold to Pinnacle's (if HR is tighter than the sharp book it is not charging for uncertainty, so a gap there is a stale number rather than a shaded one).
- Population: read C, shots, HR main line per player, Pinnacle two-sided same line, price -200..+200, one bet per player per night, 1u flat, graded from box.
- Z49a: Pinnacle gap bets with EV >= +5% (vs the baseline EV >= +2%).
- Z49b: EV >= +2% gap bets split by sign of (HR hold - Pinnacle hold): HR tighter (<= 0) vs HR wider (> 0). 2 cells, 95% CI.
- CLV not computable. Discovery = stored nights through 2026-12-14; forward from 2026-12-15. Bar for forward + Lab card: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nhl/research/code/run50/z49.py.

## Run 51 (Researcher, 2026-12-16 daily; registered before any test). HARD ROCK AS THE BEST OR WORST PRICE IN THE MARKET (book comparison, priority 2)
Ids Z50a, Z50b. New: closed gap ideas compare HR to Pinnacle or to a median fair. None rank HR's raw price against every other listed book on the same line (price-shopping position). Rationale: if HR is the single best price on a side, it is the outlier a stale or loose number would produce; if it is the single worst, the opposite side at HR is the relatively cheap one.
- Population: read C, shots, HR main line per player, price -200..+200, >= 4 other books (betmgm, betonlineag, draftkings, espnbet, fanduel, novig, pinnacle, prophetx) two-sided-or-one-sided on the SAME line, one bet per player per night, 1u flat, graded from box.
- Z50a BEST: HR price on side S strictly better (higher decimal) than the best of the other books on S. Bet S at HR.
- Z50b WORST: HR price on side S strictly worse than the worst of the other books on S. Bet the OPPOSITE side at HR.
- 95% CI (2 variants). CLV not computable (NHL has no read after C). Discovery = stored nights through 2026-12-15; forward from 2026-12-16. Bar for forward + Lab card: n >= 60, ROI > 0, controlled CI lo > 0.
Code: sports/nhl/research/code/run51/z50.py.

## Run 52 (Researcher, 2026-12-20 daily; registered before any test). HR MAIN LINE OFF PINNACLE'S MAIN LINE (line comparison, priority 2)
Ids Z51a, Z51b. New: Z50 compared prices on the same line; Z47 cut by line level. Here the LINE itself differs: HR's main line (no-vig over closest to 0.5) vs Pinnacle's main line for the same player, shots, read C, both two-sided.
- Z51a: HR line < Pinnacle line (HR is low): bet OVER at HR's line and price. Z51b: HR line > Pinnacle line: bet UNDER at HR's line. Price -200..+200, 1 bet per player/night, 1u flat, graded from box.
- Rationale: a lower HR number is an easier over; if it is stale rather than priced in (juice), it is an edge. Falsifier: ROI <= 0 or CI lo <= 0.
- Discovery through 2026-12-19, forward from 2026-12-20. Bar: n >= 60, ROI > 0, 95% CI lo > 0 (2 variants). CLV not computable (NHL).
Code: sports/nhl/research/code/run52/z51.py.

## Run 53 (Researcher, 2026-12-20 daily; registered before any test). CROSS-MARKET PROPAGATION: PINNACLE SHOTS MOVE, HARD ROCK POINTS STILL
Ids XM1a, XM1b. New: no closed idea moves one market of a player and grades a different market of the same player (R11 compared saves to shots without a move; X37a follows points, not a cross-market move).
- Rationale: shots are the leading input to points (goals plus assists come from shots and time on ice). If Pinnacle re-prices a player's shot line on news (role, linemate, PP time) and Hard Rock's points price for the same player does not move, the points price is stale. Falsifier: ROI <= 0 or CI lo <= 0.
- Trigger (read B to read C, same player): Pinnacle main shots line (fair closest to 0.5, two-sided, hold 0..0.15) on the SAME line at both reads, fair over moved by delta >= 0.04 (about 4 pts).
- XM1a FOLLOW: delta > 0 bets points OVER at Hard Rock's C price; delta < 0 bets points UNDER. XM1b FADE: the opposite side at the same price (companion, for context).
- Target condition: Hard Rock points line unchanged B to C (same line, two-sided both reads) and the bet side's Hard Rock price unchanged B to C (stale). Price -200..+200, first per player per night, 1u flat, graded from shadow results.
- Discovery = all stored nights through 2026-12-19. Forward from 2026-12-20. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV > 0. CLV not computable (NHL has no read after C), so the CLV clause cannot be met and stays open.
Code: sports/nhl/research/code/run53/xm1.py.

## Run 54 (Researcher, 2026-12-21 daily; registered before any test). CROSS-MARKET PROPAGATION, REVERSE: PINNACLE POINTS MOVE, HARD ROCK SHOTS STILL
Ids XM2a, XM2b. New: XM1 moved shots and graded points; XM2 moves the player's POINTS fair at Pinnacle (read B to C, same line, delta >= 0.04) and grades the Hard Rock SHOTS main line when its same-side price did not move B to C. Same rules, population and bar as XM1 (FOLLOW = XM2a, FADE = XM2b companion). Rationale: a points re-price signals news (role, PP time) that should also lift shots. Falsifier: ROI <= 0 or CI lo <= 0. Discovery through 2026-12-20, forward from 2026-12-21. CLV not computable (NHL).
Code: sports/nhl/research/code/run54/xm2.py.

## Run 55 (Researcher, 2026-12-22 daily). PINNACLE REVERSAL + PINNACLE-HOLD FILTER ON GAP BETS (market signal, priority 1-2)
NOTE: the registration was written in the same session right after the first script run (constants fixed in the script beforehand, nothing tuned after seeing output). Treat the discovery numbers as exploratory.
Ids RV1a, RV1b, PH1a, PH1b. New: no closed idea conditions on a Pinnacle move that REVERSES (A->B then B->C); Z49 split gap bets by HR hold vs Pinnacle hold, not by Pinnacle's own hold level.
- RV1a: Pinnacle main-line same-line fair moved A->B by >= 3 pts, then B->C by >= 2 pts the opposite way; bet the B->C direction at HR's C price when HR's same-side price is unchanged B->C (-200..+200, 1 per player/market/night, 1u). RV1b = opposite side (companion).
- PH1a/PH1b: gap bets (HR EV >= +2% vs Pinnacle no-vig, same line, read C, -200..+200); PH1a Pinnacle hold <= the sample median, PH1b above it. Rationale: a tight Pinnacle price is more confident, so a gap against it should be more real.
- Markets: NHL shots; NBA points/rebounds/assists/threes. Discovery through 2026-12-21, forward from 2026-12-22. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV > 0 (NHL CLV not computable).
Code: sports/<sport>/research/code/run55/rv_ph.py.

## Run 56 (Researcher, 2026-12-22 second daily run; registered and committed before any test). WHICH BOOK LEADS HARD ROCK (line movement + book comparison, priorities 1-2)
New: earlier lag ideas fix the leader in advance (Pinnacle Q12/T31, the median H33a, the exchanges X40/LL5). None measures which book Hard Rock actually follows and then bets that one.
- leader_book_chosen_blind: shots. On the first half of nights, using prices only, rank each other book b by how far HR's no-vig moves toward b by the next read (A->B, B->C) when b differs from HR by >= 2 pts on the same line (both two-sided, hold 0-15%); at least 100 rows; highest mean move = the leader. On the second half only: at the first read of A, B, C where HR's side has EV >= 0 vs the leader's no-vig, bet it at HR's price (-200..+200), one per player/night, 1u flat, graded from data/shadow. Companion, context only: the same bet with a >= 2 pt gap and no EV floor. The leader is chosen without looking at any bet result.
- CLV = median no-vig of the other books except the leader at the last later read (bets at A or B only; C has no later read).
- Discovery bar for a forward test + Lab card: n >= 60 graded, ROI > 0, 90% game-clustered CI lower bound > 0. Forward pass bar: rule 4. Discovery = stored nights through 2026-12-21; forward from 2026-12-22.
Code: sports/nhl/research/code/run56/leader.py.
Finding (2026-12-22, discovery only): leader DraftKings, n 1148 -2.3% [-7.0, +2.4], CLV +1.0%. Closed, no Lab card. Note: PH1a/PH1b (Run 55) repeat Z44a/Z44b (Run 44).

## Run 57 (Researcher, 2026-12-23 daily). BREADTH STEAM: MANY BOOKS MOVE, HARD ROCK STILL (line movement, priority 1)
NOTE: written in the same session right after the first script run; the constants (move 2 pts, >= 3 books, none opposite) were fixed in the script beforehand and nothing was tuned. Discovery numbers are exploratory.
Ids BR1a, BR1b. New: NN4 follows only the exchanges and Q19 only Pinnacle; no closed idea counts how many books moved together.
- Trigger (read to the next read, A->B and B->C, same player and line): >= 3 non-Hard-Rock books (two-sided, hold 0-15%) moved their no-vig fair >= 2 pts the same way and none moved >= 2 pts the other way; Hard Rock's same-side price unchanged and two-sided.
- BR1a FOLLOW at HR's later-read price (-200..+200, one per player/market/night, 1u). BR1b FADE (opposite side, companion). Rationale: when many books move together it is public news, not one book's noise, and a slow book should lag. Falsifier: ROI <= 0 or CI lo <= 0.
- CLV = median no-vig of those books at the last later read. Discovery through 2026-12-22, forward from 2026-12-23. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0, CLV > 0.
Code: sports/nhl/research/code/run57/br1.py (same file under nba).


## Run 30 (2026-12-23, Researcher). Registered before any forward bet. Forward only from 2026-12-23 reads. Pass bar: n >= 300 graded, ROI > 0, p < 0.05, CLV > 0. Paper only: no picks, no Discord.

- R30a Cross-book consensus gap, unders only (refines backtest idea 23, which was +3.7% over 1,624 bets on 2026-27 data to Dec 10, both sides, gap >= 3 pts, >= 3 books). Shots, open (A) read. Bet the Hard Rock under at its posted price when >= 5 books quote the line and the consensus median fair under minus Hard Rock's no-vig fair under >= 5 pts (fair_over - cons_fair_over_med), under priced -200 or better. First read per game/player/line/night. Need 300. Data: data/shadow. Scorer: research/code/r30/score_r30.py. Overlap: DP1 (dispersion filter, not the gap), Q12 (Pinnacle fair, not consensus).

## Run 58 (Researcher, 2026-12-24 daily). STALE FOR A FULL READ: PERSISTENT VS FRESH GAP (price timing, priority 3)
NOTE: registered before the first run. Constants (EV >= +2%, >= 3 other books, hold 0-15%) copied from the gap-bet definition, not tuned. Discovery is exploratory. New: Q-series bet the gap at one read; none splits it by whether Hard Rock already showed the same gap at the previous read.
Ids ST1a, ST1b (NBA has no ST1; NBA ran RT1 today).
- ST1a PERSISTENT: shots, read B or C. HR side has EV >= +2% vs the median no-vig of >= 3 other books at this read AND at the previous read with the same HR price and line (HR did not close the gap in a full interval). Bet at HR's price (-200..+200), one per player/night, 1u. ST1b FRESH: same EV at this read, but not at the previous read or the HR price changed. CLV = median fair of those books at the last later read (n/a at C).
- Discovery through 2026-12-23, forward from 2026-12-24. Bar: n >= 150 graded, ROI > 0, 90% CI lo > 0. Falsifier: ST1a ROI <= ST1b ROI or CI lo <= 0.
Code: sports/nhl/research/code/run58/rt_st.py.

## Run 59 (Researcher, 2026-12-24, second daily run). TEAMMATE SPILLOVER (priority 1) + EARLY GAP BY HOURS TO PUCK (priority 3)
NOTE: registered and committed before any test. Discovery is exploratory. New: earlier move tests look at the player's own line (Pinnacle, exchange, breadth); none uses his teammates' lines as the signal.
- teammate_spillover_follow: consecutive reads X to Y (A to B, or B to C). Shots. For each player, own move and each teammate's move = change in the median no-vig over chance of the >= 3 other books that quote the same line two-sided at both reads. Trigger: >= 3 measured teammates (same team, same game, same market), their mean move >= 1.0 pt in one direction, the player's own market move < 1.0 pt either way, and Hard Rock's line and both prices unchanged. Bet him the way his teammates moved, at Hard Rock's read Y price, -200..+200, first per player/market/night, 1u.
- teammate_spillover_fade: the other side of the same rows (context; both cannot be the edge).
- CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1. Discovery through 2026-12-23, forward from 2026-12-24. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 2.
- early_gap_long_runway: every Q1b bet exactly as score_fwd.py makes it with pull = "A" (Hard Rock 1%+ better than the other books' median), split by hours from the read to puck drop (shadow ctx.start): SHORT < 5 h, MID 5 to 6.5 h, LONG > 6.5 h. Hypothesis: the longer the runway, the softer Hard Rock's early price, so LONG beats the rest on ROI and CLV. Metric: ROI, CLV per band, and the bootstrap (by game) 90% CI of LONG minus the rest. The parent bets are already seen as positive, so only the difference is a test. Bar: difference CI low > 0 and LONG CLV > the rest. Falsifier: otherwise. Variants: 1.
Code: sports/nhl/research/code/run59/spill.py, runway.py.
Result (2026-12-24): teammate_spillover FAILED, follow n 42 -2.6% CLV -6.5%, fade -18.2%. early_gap_long_runway is a DUPLICATE of Q21a/Q21b (found after the run), closed as a re-run; Q21a stays the forward test.

## Run 60 (Researcher, 2026-12-25). LINE MISMATCH VS CONSENSUS LINE (priority 2)
NOTE: registered and committed before any test. Discovery is exploratory. New: gap bets compare prices on one shared line; Z51 compares Hard Rock's line to Pinnacle's alone. This uses the MEDIAN main line of >= 3 other books.
- line_mismatch_follow: shots, read B or C (NBA: any read A-D, same code). Each book's main line per player = its two-sided line with the no-vig over chance closest to 0.5. Consensus line = median of >= 3 other books' main lines. Trigger: Hard Rock's main line differs from the consensus line by >= 0.5. If Hard Rock's line is lower, bet OVER at Hard Rock's line and price; if higher, bet UNDER. -200..+200, first read per player/market/night, 1u.
- line_mismatch_fade: the other side of the same rows (context; both cannot be the edge).
- CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1 (n/a when no book quotes Hard Rock's line). Discovery through 2026-12-24, forward from 2026-12-25. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 2.
Code: sports/nhl/research/code/run60/lm.py.
Result (2026-12-25): FAILED, follow n 627 -1.6% CLV -2.1%, fade n 732 -16.9% CLV -15.2%.

## Run 61 (Researcher, 2026-12-25). EXCHANGE PRICE ON HARD ROCK'S ODD LINE; ONE-SIDED EXCHANGE QUOTES (priorities 2 and 1)
NOTE: registered and committed before any test. Only quote-shape counts (prices, no results) were looked at first. Discovery is exploratory. New: Run 60 bet every odd line blind; this bets only when an exchange quoting that exact line says Hard Rock underprices it. LL5 uses the exchanges as the fair on any line; this is only the odd-line subset, so it overlaps LL5. One-sided quotes were never tested.
- odd_line_exchange_value: shots, read B or C (as Run 60). Same trigger as line_mismatch (Hard Rock's main line >= 0.5 off the median main line of >= 3 other books). Exchange fair = mean of novig and prophetx no-vig at Hard Rock's exact line (each two-sided, hold 0-15%, updated < 60 min before the read; at least one). Bet the side, either direction, with EV >= +2% vs that fair at Hard Rock's price.
- odd_line_exchange_rest: context, same odd lines where neither side reaches +2%; bet the better side. Must do worse than the rule above if the exchange price means anything.
- exchange_one_sided_missing: shots, read A, B or C. Hard Rock's main line is two-sided; at that exact line at least one exchange (updated < 60 min) offers only one side and no exchange offers the other side. Nobody will sell the missing side, so bet the MISSING side at Hard Rock.
- exchange_one_sided_listed: the listed side of the same rows (context; both cannot be the edge).
- All: -200..+200, first qualifying read per player/market/night, 1u. CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1; also shown without the two exchanges, because the first rule selects on their price. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-25, forward from 2026-12-26. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 4 (2 bets, 2 context).
Code: sports/nhl/research/code/run61/ex.py.
Result (2026-12-25): both FAILED. odd_line_exchange_value n 162 -2.6% [-13.4, +7.6] CLV +2.1% (-0.4% without the exchanges); rest n 507 -12.7%. exchange_one_sided_missing n 101 -9.1% CLV -3.0%; listed n 103 -4.6% CLV -13.4%.

## Run 62 (Researcher, 2026-12-27). SLATE-SIZE TRADER CAPACITY ON GAP BETS (priority 2); NEWLY LISTED PROPS (priority 2)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: CC1/T4 (NHL) tested slate size as a model-calibration term, never on the market gap bet; NBA never. Newly listed props were never tested.
- Base gap bet (both ideas): shots, reads B or C. Hard Rock main line per player/market; >= 3 other books two-sided at that exact line, hold 0-15%, updated < 60 min before the read; fair = median no-vig. Bet the side with EV >= +2% at Hard Rock's price, -200..+200, first qualifying read per player/market/night, 1u.
- slate_big_gap / slate_small_gap: base gap bets split by games on the night (distinct game ids with odds that day): BIG = above the median slate size of all stored nights, SMALL = at or below. Hypothesis: with more games Hard Rock's traders have less time per prop, so BIG has higher ROI and CLV than SMALL. Test = BIG minus SMALL ROI, game-clustered bootstrap 90% CI, and CLV of each.
- newly_listed_gap / old_listed_gap: base gap bets split by whether Hard Rock already quoted that player in that market in the same game at an earlier read (OLD) or first lists him at B or C while it quoted other players in that market at the earlier read (NEW). Hypothesis: late-added props are priced off a thin feed, so NEW has higher ROI and CLV.
- CLV = median no-vig of the other books at the last later read, same line, times decimal price, minus 1. Discovery through 2026-12-26, forward from 2026-12-27. Bar: group n >= 150 graded, ROI > 0, 90% CI low > 0, CLV > 0, and for the split the difference CI low > 0. Falsifier: otherwise. Variants: 4.
Code: sports/nhl/research/code/run62/sl.py.
Result (2026-12-27): slate_big_gap n 492 +4.3% CLV +3.9% vs slate_small_gap n 148 -11.6% CLV +3.5%; diff CI90 [-0.2, +32.5], CLV equal: FAILED (watch). newly_listed_gap n 48 -8.7%: FAILED (n too small).

## Run 63 (Researcher, 2026-12-27, second daily run). PRICE CARRIED OVER FROM THE PREVIOUS GAME (line movement, priority 1)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: every earlier move test compares reads on the SAME day; X1/K5 compared Hard Rock with its own previous number but never with what the other books did since; ST1 is a gap that persists between two reads of one day.
Market: shots.
- prior_game_carryover_value: Hard Rock's main line for the player today AND both prices are identical to Hard Rock's last read of his previous stored game (1 to 14 days earlier, same market). At that exact line >= 3 other books are two-sided (hold 0-15%, updated < 60 min before the read) both then and now, and their median no-vig over chance moved >= 2 pts between the two. Bet the side they moved toward, at Hard Rock's price, only if EV >= 0 vs today's median. Rationale: a price copied from the last game has not been re-rated, the rest of the market has.
- prior_game_carryover_blind: same trigger, no EV condition (context).
- prior_game_repriced_value: same line, same >= 2 pt market move and EV >= 0, but Hard Rock's prices are NOT identical to last game (control). The carryover idea only means something if it beats this control.
- All: first qualifying read of A, B, C per player/market/night, -200..+200, 1u flat. CLV = median no-vig of the other books at the last later read, same line, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-26, forward from 2026-12-27. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 3.
Code: sports/nhl/research/code/run63/co.py.
Result (2026-12-27): FAILED. value n 27 -21.6% CLV +2.5%; blind n 136 +0.3% CLV -3.9%; control n 497 -0.0% CLV +2.1%.

## Run 64 (Researcher, 2026-12-28). DE-VIG METHOD ON THE GAP BET: POWER vs PROPORTIONAL (book comparison, priority 2)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: every earlier gap test removes the vig proportionally (Y4 only recalibrated the book's fair with a model). Books load the margin unevenly (more on the longshot side), so proportional fair overstates the longshot side and a gap that only shows under proportional may be vig, not value. Same code and bets as Run 62's base gap bet except for the fair.
- Base: shots (NBA: points, rebounds, assists, threes), reads B or C, Hard Rock main line per player/market; >= 3 other books two-sided at that exact line, hold 0-15%, updated < 60 min before the read. -200..+200, first qualifying read per player/market/night, 1u.
- gap_prop (reference): fair = median of proportional no-vig; bet the side with EV >= +2%.
- gap_power: each book's no-vig by the power method (find k so that q_over^k + q_under^k = 1, q = implied probability); fair = median; bet the side with EV >= +2% on that fair.
- gap_prop_only (context): proportional EV >= +2% but power EV < +2% (the gap exists only because of the de-vig method). Must do worse than gap_power if the method matters.
- CLV = median proportional no-vig of the other books at the last later read, same line, times decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-27, forward from 2026-12-28. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 3.
Code: sports/nhl/research/code/run64/dv.py (NBA: sports/nba/research/code/run64/dv.py, same file).

Result (2026-12-28): FAILED. gap_prop n 649 -0.1% CLV +3.8%; gap_power n 752 -0.3% [-6.1, +5.6] CLV +3.2%; gap_prop_only n 121 +12.3% [-6.1, +30.7] (lead only).

## Run 65 (Researcher, 2026-12-28, second daily run). BOOKS ON A NEIGHBOR LINE MOVED TO HARD ROCK'S LINE (book comparison, priority 2); IS THE EARLY UNDER WIN THE GAP OR JUST THE UNDER? (price timing, priority 3)
NOTE: registered and committed before any test; only ladder counts were seen first (no results). Constants fixed now, nothing tuned. Discovery is exploratory. New: every earlier gap test needs the other books on Hard Rock's exact line; LL6 and Run 60 used the line difference with no price, Run 61 used only the exchanges' price at Hard Rock's line. No closed idea compared Q16a/Q21a with unders of the same line and price that had no gap.
- Line shift (prices only): from novig and prophetx, both lines L and L+1 two-sided in the same quote (hold 0-15%, both no-vig overs .15 to .85), d = logit(over at L) - logit(over at L+1). Shift for (market, L) = median d over reads A, B, C of strictly earlier nights, at least 50 rows, else no translation.
- translated_gap: shots, reads A, B or C. Hard Rock main line per player (two-sided, no-vig over closest to .5). Each other book updated < 60 min before the read, hold 0-15%: its no-vig at Hard Rock's exact line, or, if it has none there, its line exactly 1.0 away moved by the shift. Need >= 4 books in all, at least 1 moved, and fewer than 3 on the exact line (rows the old gap bet mostly could not price). Bet the side with EV >= +2% vs the median, -200..+200, first qualifying read per player/market/night, 1u.
- translated_rest (context): same rows where neither side reaches +2%; bet the better side. translated_gap must beat it.
- CLV = same median (exact or moved, >= 3 books) at the last later read, times decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- early_under_matched_control: shots, first read A, every Hard Rock two-sided UNDER at -200 or better with >= 1 fresh other book on the line (the Q16a population). GAP = EV >= +1% vs the books' median (Q16a's rule), CONTROL = everything below +1%. Match on line and on Hard Rock's implied probability in 5-point bins. Excess = mean over GAP bets of (profit - mean CONTROL profit in its cell), cells with no control dropped. Bands: puck >= 6.5 h away (Q21a) and < 6.5 h. If the excess is not clearly positive, the Q16a/Q21a profit comes from betting unders early, not from the price gap. Descriptive only: ROI by EV bucket (below -6%, -6 to -3, -3 to -1, -1 to +1, +1 to +3, +3 up).
- Bars. translated_gap: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. early_under_matched_control: n >= 150 GAP bets in the band and 90% game-clustered CI low of the excess > 0. The GAP bets themselves were already seen, so this checks an open result; it is not new forward evidence. Falsifier: otherwise. Variants: 4.
- Discovery through 2026-12-27, forward from 2026-12-28.
Code: sports/nhl/research/code/run65/tl.py, eu.py.
Result (2026-12-28): translated_gap CLEARED the discovery bar: n 157, 111-46, +17.67u, ROI +11.3% [+1.9, +21.0], CLV +4.5% (exact-line books only: +3.7%); translated_rest n 469 -13.4% CLV -5.2%. Post hoc: 125 of 157 are also Q1b bets, the other 32 +9.6% [-13.0, +30.5]; without the best 3 nights +3.8% [-6.1, +13.7]. FORWARD TEST from 2026-12-28, same rule and constants, NHL only.
Result (2026-12-28): early_under_matched_control PASSED at 6.5+ h (nights from 11-04: gap n 436 +14.1% vs matched control -9.4%, excess +23.5 pts [+14.6, +32.0]); no excess under 6.5 h (n 239, +1.3 [-11.0, +13.8]).

## Run 66 (Researcher, 2026-12-29). WHO IS ON THE OTHER SIDE OF THE EARLY UNDER GAP: BOOK COUNT AND PINNACLE (book comparison, priority 2); PRICE BAND OF THE EARLY UNDER GAP (price timing, priority 3)
NOTE: registered before any test; constants fixed now, nothing tuned. Discovery is exploratory and the Q21a bets were already seen (Runs 56-65), so these are splits of a known population, not new forward evidence; they can only say where inside Q21a the profit sits. New: Run 65 matched the gap against no-gap on line and price but never asked how many books back the gap, whether Pinnacle is one of them, or whether the profit sits in chalk or plus-money unders.
- Population (as Run 65 eu.py): shots, first read A, Hard Rock two-sided UNDER at -200 or better, >= 1 fresh other book on the exact line, gap = EV >= +1% vs the books' median (Q16a rule), puck 6.5+ h away, nights 2026-11-04 to 2026-12-27.
- early_gap_bookcount: split the gap bets by fresh books on the line: 1-2 vs 3+. Falsifier: 3+ not better than 1-2, or either CI low <= 0 with n >= 150.
- early_gap_pinnacle: split by Pinnacle among the fresh books vs not. Falsifier: with-Pinnacle ROI not above without, or CI low <= 0.
- early_gap_band: split by Hard Rock's under price: -200..-141, -140..-101, +100 and up. Falsifier: ROI not positive in all three bands (profit only in one band = price artifact, not a market edge).
- CLV = last later read's median fair of the others at the same line, times decimal price, minus 1. 90% game-clustered bootstrap CI, 2,000 resamples. Splits: 7 cells in all (multiple comparisons; any single cell is a lead only).
- Discovery through 2026-12-27, forward from 2026-12-28 (Q21a forward already scored by run_all.sh; no new forward test from this).
Code: sports/nhl/research/code/run66/sp.py.
Result (2026-12-29): descriptive, no new test passed or failed on its own. Q21a discovery n 436, +14.1% [+6.5, +21.6], CLV +3.5%. Books 3+ n 370 +15.0% vs 1-2 n 66 +9.3% [-6.1, +23.5]; with Pinnacle n 195 +15.8% vs without n 241 +12.8% (both CI low > 0); bands -200..-141 n 74 +14.3%, -140..-101 n 128 +19.2%, +100 up n 234 +11.3% [+0.5, +22.1]. Profit is spread across every cell, so it is not a price-band or Pinnacle artifact; the only soft cell is 1-2 books (n 66, too few to separate).

## Run 67 (Researcher, 2026-12-29, second daily run). BET AGAINST THE PREDICTED CLOSE, NOT THE CURRENT MEDIAN (book comparison + price timing, priorities 2 and 3)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: every earlier gap test compares Hard Rock with where the other books ARE (median, Pinnacle, exchanges, one leader book). None predicts where they are GOING. If some books move first, their distance from the median at the early read should forecast the median at the last read, and Hard Rock should be judged against that forecast.
- Rows: shots, reads A or B. Hard Rock main line per player (two-sided, no-vig over closest to .5). Other books two-sided at that exact line, hold 0-15%, updated < 60 min before the read; >= 3 needed. m0 = logit of their median no-vig over. Target m1 = the same at the last later read of the game (>= 3 books, same line). Hard Rock is never in the target.
- Forecast: ridge (lambda 25, no intercept penalty) of m1 - m0 on: intercept, m0, and per book its logit no-vig minus m0 (0 if absent). Separate fit per read. Walk-forward: fitted only on strictly earlier nights, needs >= 500 training rows, else no bet. No results are used in the fit, only prices. Forecast fair = m0 + prediction.
- predicted_close_gap: bet the side with EV >= +2% vs the forecast fair at Hard Rock's price, -200..+200, first qualifying read per player/night, 1u.
- predicted_only_gap: the part of it where EV vs the current median is below +2% (bets the old rule cannot see). This is the real test of the idea.
- median_only_gap (context): EV vs the median >= +2% but vs the forecast below +2% on that read. Should do worse than predicted_close_gap.
- Forecast skill (descriptive, no bets): out-of-sample share of the variance of m1 - m0 explained vs predicting no move.
- CLV = median no-vig of the others at the last later read, same line, times the decimal price, minus 1. That is also what the fit targets, so CLV is expected to look good; ROI decides. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-28, forward from 2026-12-29. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0; or skill <= 0. Variants: 3.
Code: sports/nhl/research/code/run67/pc.py.
Result (2026-12-29): FAILED. Forecast skill out of sample +9.1% (read A), +1.9% (B). predicted_close_gap n 905 +2.5% [-3.3, +7.9] CLV +4.1%; predicted_only_gap n 45 +3.5% [-22.1, +29.2] CLV +3.0%; median_only_gap n 23 +30.0% [-3.8, +62.1] CLV +0.8%.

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
Result (2026-12-30), game_gap_breadth: first pass (breadth counted over all reads of the night, gb.py) looked strong (4+ n 339 +13.2% [+4.9, +21.8]) but counts bets from later reads, which a bet at the early read could not know. Corrected version, same read only (gbr.py, the one that counts): breadth 1 n 403 +0.6% [-7.9, +9.6]; 2-3 n 433 +4.9% [-3.8, +13.4]; 4+ n 170, 95-75, +19.19u, ROI +11.3% [+0.6, +21.9], CLV +5.3%, all unders; unders-only 1-3 n 684 +5.4% [-1.4, +12.0], so 4+ beats the matched unders by about 6 pts, CI barely clear of zero. CLEARED the discovery bar narrowly (CI low +0.6); FORWARD TEST from 2026-12-30, same rule (breadth 4+ same read, same game, same side), score with gbr.py. Lead only: a slice of the known gap unders (Q1b/Q16a).

## Run 69 (Researcher, 2026-12-30, second daily run). THE EXCHANGES MOVED, NOBODY ELSE HAS YET (line movement, priority 1); WHO OPENED THE GAP, THE MARKET OR HARD ROCK (line movement + book comparison, priorities 1 and 2)
NOTE: registered and committed before any test; only file layout was looked at first (no results). Constants fixed now, nothing tuned. Discovery is exploratory. New: NN4 and LL5 use the exchanges' price on Hard Rock's line and never ask whether the sportsbooks have moved; Run 67 found the exchanges carry most of the forecast of the later price. ST1 split gaps by age, H34 and Q19 look at one kind of move each; none sorts new gaps by who opened them. This is also the honest version of the Hard Rock staleness question Run 68 could not test (price unchanged across reads).
- Read pairs: consecutive stored reads X to Y of one game (pulls A to D), shots only. Quotes of other books must be updated < 60 min before their read; no-vig proportional, hold 0-15%. Hard Rock main line per player and market at Y (two-sided, no-vig over closest to .5), and Hard Rock two-sided on that same line at X.
- exchange_first_follow: exchange drift = for novig and for prophetx, the median over all lines two-sided at both X and Y (no-vig over .15 to .85) of the change in logit(over); mean of the two, or the one that exists; if both exist they must agree in sign. Trigger: abs(drift) >= 0.12 (about 3 pts at even money). Sportsbooks still: DraftKings, FanDuel, BetMGM, ESPN Bet, BetRivers, BetOnline, each book's median logit change over its lines common to X and Y; >= 2 such books and the median of them moved < 0.04 (about 1 pt) toward the drift. Hard Rock: both prices identical at X and Y. Bet Hard Rock's side the exchanges moved toward at the Y price, -200..+200, first per player/market/night, 1u.
- exchange_first_value: the part of it where Hard Rock's price also has EV >= 0 vs the exchanges' no-vig at Hard Rock's line at Y (exact, or straight line in logit between the nearest lines on each side, both within 1.0; mean of the exchanges).
- exchange_first_fade (context): the other side of the exchange_first_follow rows. Both cannot be the edge.
- exchange_lead_check (descriptive, no bets): on the same trigger without any Hard Rock condition, how far the sportsbooks' median moves toward the drift by the last later read, as a share of the drift. If it is about 0 the exchanges do not lead and the idea has no basis.
- gap_opened_by_market: at Y a side has EV >= +2% vs the median no-vig of the other books on Hard Rock's exact line (>= 3 books at X and at Y), it had EV < +2% at X, and Hard Rock's two prices are identical at X and Y: the market moved, Hard Rock is stale. Bet it at Y, -200..+200, first per player/market/night, 1u.
- gap_opened_by_hard_rock: same new gap, but Hard Rock's prices changed and the others' median moved < 0.04 logit either way: Hard Rock moved off alone. gap_opened_by_both (context): the remaining new gaps.
- Question for the pair: if the known gap profit is lag, the market-opened bets must beat the Hard Rock-opened ones.
- CLV = median no-vig of the other books (>= 2) on Hard Rock's exact line at the last later read, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-29, forward from 2026-12-30. Bar: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 or CLV <= 0. Variants: 6 betting cells (any one is a lead only).
Code: sports/nhl/research/code/run69/xo.py.
Result (2026-12-30): FAILED. exchange_first_follow n 39 -28.8% [-53.5, -4.0] CLV -9.4%; exchange_first_value n 8 2-6; exchange_first_fade n 39 +8.9% [-18.1, +35.4] CLV -4.7%; exchange_lead_check 119 rows, sportsbooks follow 1% of the drift. gap_opened_by_market n 72 -11.2% [-29.9, +8.9] CLV +3.2%; gap_opened_by_hard_rock n 209 +2.8% [-9.5, +15.5] CLV +3.2%; gap_opened_by_both n 103 +3.7% [-13.3, +20.7]. No forward test.

## Run 70 (Researcher, 2026-12-31). WHO CONFIRMS THE GAP: THE EXCHANGES OR ONLY THE SPORTSBOOKS (book comparison, priority 2)
NOTE: registered and committed before any test; constants fixed now, nothing tuned. Discovery is exploratory. New: gap bets use one median over all books on Hard Rock's line. Run 66 split by Pinnacle presence only; no run split by whether the exchanges (Novig, ProphetX, the least vigged prices) agree that Hard Rock is off. If the gap profit is real mispricing, bets the exchanges also see should beat bets where they do not.
- Gap bet: as Run 69 gap_opened_* rules without the "new" condition: a read of a game, Hard Rock main line per player (two-sided, no-vig over closest to .5), >= 3 other books two-sided on that exact line (updated < 60 min before), side with EV >= +2% vs their median no-vig at Hard Rock's price, -200..+200, first qualifying read per player/market/night, 1u. Shots only.
- Exchange check: mean logit no-vig of novig and prophetx at Hard Rock's line (at_line, exact or interpolated within 1.0), EV of the bet side vs it. Cells: exch_agree EV >= +2%; exch_neutral -2% to +2%; exch_disagree < -2%; exch_none (no exchange quote).
- CLV = median no-vig of the other books (>= 2) on the line at the last later read, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-29, forward from 2026-12-30. Bar for exch_agree: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0, AND ROI above exch_disagree. Falsifier: CI low <= 0 with n >= 150, or agree not above disagree. Variants: 4 cells (any one is a lead only).
Code: sports/nhl/research/code/run70/ec.py.
Result (2026-12-31): FAILED. exch_agree n 885 +3.5% [-2.4, +9.2] CLV +4.4%; exch_neutral n 150 +6.2% [-7.8, +20.1]; exch_disagree n 27 -18.7% [-51.4, +15.7]; exch_none n 71 -0.7%. Direction right but disagree too small to compare; CI low <= 0. No forward test.

## Run 71 (Researcher, 2026-12-31, second daily run). HARD ROCK'S GAME LINES VS THE MARKET (new market, priority 4, with priorities 1 and 2)
NOTE: registered and committed before any test; only file layout and book counts were looked at first (no results). Constants fixed now, nothing tuned. Discovery is exploratory. New: S1 / R5 tried the moneyline on one 2025-26 snapshot per day (no bets at EV >= +1%); the puck line and total were never tested, nor any game line on this season's stored reads, nor lag between reads. MM4 and NN2f use game lines only as a signal for props.
- Data: data/featured (53 nights, 396 games, moneyline, puck line, total; Hard Rock + 9 books at each shots read), snaps before puck drop only. Books updated < 60 min before the snap, two-sided, hold 0-15%, proportional no-vig. Fair = median of >= 3 other books on Hard Rock's exact line.
- game_line_gap: Hard Rock side with EV >= +2% vs that fair. game_line_gap_zero: EV >= 0. Each at Hard Rock's price, -200..+200, first qualifying snap per game and market, 1u. Shown per market.
- game_line_lag: consecutive snaps X to Y of a game, same line at Hard Rock and >= 3 common other books; their median fair moved >= 2 pts toward a side and Hard Rock's two prices are identical at X and Y. Bet that side at the Y price, no EV condition, first per game and market, 1u.
- game_line_cost (descriptive, no bets): distribution of Hard Rock's best-side EV by market, i.e. how far the game lines are from being beatable.
- Grading from the stored team stats (gf/ga, regulation + OT). A tied score there is a shootout: total counts +1, the puck line margin is 1; the stored data does not say who won, so a moneyline bet on a shootout game is graded at half win, half loss (count reported). Whole-number ties push.
- CLV = median fair of the others (>= 2) on the same line at the last later pregame snap, times the decimal price, minus 1.
- Discovery through 2026-12-30, forward from 2026-12-31. Bar per rule: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 with n >= 150, CLV <= 0, or fewer than 1 bet per 2 nights (no usable volume). Variants: 3 rules (any one market is a lead only).
Code: sports/nhl/research/code/run71/gl.py.

### Run 71b. HARD ROCK WALKED ITS LINE AWAY FROM A STILL MARKET (line movement, priority 1)
NOTE: same registration rules as Run 71. New: line_mismatch (Run 60) bet every odd line blind, F8 and MM5 look at one book's line change without the other side of the story; none asks who created the odd line. Hard Rock walking its main line away from a market that did not move is either Hard Rock error or Hard Rock information.
- Read pairs: consecutive stored reads X to Y of one game, shots. Main line per player = the two-sided line with the no-vig over closest to .5 (hold 0-15%; other books updated < 60 min before their read). Consensus line = median main line of >= 3 other books, needed at X and at Y.
- hr_line_hop_back: Hard Rock's main line was within 0.5 (strictly) of the consensus line at X, Hard Rock changed its main line, the consensus line is the same at X and Y, and at Y Hard Rock is >= 0.5 off it. Bet back toward the market at Hard Rock's Y line and price: Hard Rock lower = OVER, higher = UNDER.
- hr_line_hop_with (context): the other side of the same rows (Hard Rock knows something). Both cannot be the edge.
- hr_line_left_behind (context): within 0.5 at X, Hard Rock's main line unchanged, the consensus line moved so that Hard Rock is >= 0.5 off it at Y; bet toward the market. If the profit is lag this beats hr_line_hop_back; if it is Hard Rock error the reverse.
- All: -200..+200, first per player/night, 1u. CLV = median no-vig of the other books (>= 2) at Hard Rock's line (exact, or straight line in logit between lines within 1.0) at the last later read, times the decimal price, minus 1. Placebo: random side on the same rows, 1,000 shuffles.
- Discovery through 2026-12-30, forward from 2026-12-31. Bar for hr_line_hop_back: n >= 150 graded, ROI > 0, 90% game-clustered CI low > 0, CLV > 0. Falsifier: CI low <= 0 with n >= 150, or CLV <= 0. Variants: 3 (1 bet, 2 context).
Code: sports/nhl/research/code/run71/lh.py.
