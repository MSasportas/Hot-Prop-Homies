# NBA Sharp, Project Edge cycle 2 (2026-12-27)
Scope: read-only on repo data, zero odds credits spent, no rule or file changed. Strict standard: Hard Rock posted price, flat 1u, night-clustered SE, BH q<0.10 over the whole registry. Clean holdout = slates 2026-12-25 on. No repeats of cycle-1 tests T1-T30.

## 0. Headline
The binding constraint is not an idea, it is the read cadence. Since Dec 25 the credit plan runs only reads A and C (allowance 5.2 credits/day, pool 160, thin_alert true). Result on the clean holdout: 0 live picks, 0 pin_solo candidates, 0 record events, 0 CLV rows. Every forward watch (X5, NP1) is stalled for the same reason, and close coverage (D) is a cadence problem, not a market problem.

## 1. Count charged this cycle (appended to REGISTRY before outcomes were read in this file)
8 descriptive looks, no p-value claimed, none survives or is claimed. K = 976 + 8 = 984 (1,091 on the gross 1,083 basis; survivors must clear both).
| ID | Look | Data | Result |
|---|---|---|---|
| C2N-1..5 | Close coverage by (E-read day yes/no, lead time, read, market, month) | clv/, record/events.jsonl, odds_close/ (215 bets, Oct 28-Dec 23) | below |
| C2N-6 | Pinnacle availability at A/C reads, Dec 25-26 vs Dec 14-23 | shadow/ | below |
| C2N-7 | pin_solo candidate rate with A+C only vs history | shadow/ solo | below |
| C2N-8 | NP1 paper-watch, Dec 25+ only (Lab NP1, lab_np.json) | n=4 | no verdict, see S3 |

## 2. What ran and what it showed
**D, closing coverage (C2N-1..5).** Coverage is set by whether an E read exists for the slate, nothing else.
| Cut | Coverage (status ok) | n |
|---|---|---|
| Slate has an odds_close file | 88.7% | 115 |
| Slate has none | 0.0% | 100 (36 are Oct, before close logging) |
| Lead to tip 120 min or more (E-day) | 92-96% | 39 |
| Lead under 120 min, no-E days | 0% | 100 |
| Within E-days, lead 0-30 / 30-60 / 60-120 | 89 / 92 / 81% | 9 / 24 / 43 |
| By market (all days) | rebounds 54, threes 49, assists 47, points 38% | differences are the mix of E-days, not the market |
The 103 `no_close_missing` bets: 100 sit on days with no E read. Only 3 are misses on E-days. Fix is cadence (a close read on every day a pick exists), not a new data source. NHL-style pseudo-close is not a substitute: do not label A/C reads as CLV.
**Dec 25+ cadence (C2N-6, 7).** Reads Dec 25-27: A and C only (no B, D or X, versus up to 11 reads per game on Dec 14). Pinnacle present on 37% (Dec 25) and 29% (Dec 26) of rows vs 47-67% earlier; 0 of 362 Pinnacle-priced rows had pin_ev >= 0.02. pin_solo candidates: 0 in 13 C game-reads vs 1.44 per C game-read Dec 14-23 (523/364). Historic C candidates were all measured against a B or X read: 0 of 523 used A as the prior read. So with A and C only, pin_solo cannot fire by construction (Poisson chance of 0 at 1.44 is about 1e-8). This is a structural stall, not a quiet market. Do not read the zero as evidence about edge.
**X5, pin_solo frozen v2.6 forward.** n = 0 bets, 0 closes since Dec 25. Judged at n >= 300 bets or CLV >= 0 over >= 200 closes. History: 181 bets over 41 nights = 4.4/night; at full cadence 300 needs about 68 more nights (about Mar 5), and 200 closes at 45% coverage would take about 100 nights. Neither bar is reachable on the current cadence. With E-day coverage (89%) the CLV bar needs about 50 nights. Status: ON HOLD (no ROI read allowed), clock stopped, not failed.
**NP1 paper-watch.** Lab NP1 has 4 graded bets Dec 25+ (+1.53u, 2 nights). Too few for any read; lab_np.json shows 96 pending. Revisit bar (RULE_REVIEW): 150 forward signals with ROI > +3% and CLV >= 0. CLV cannot be computed without D, so the CLV half is also blocked. For reference only (seen data, not holdout): Lab NP1 Dec 8+ n=125, +7.7u (+6.2%, SE 5.2%, z 1.2).
**C, injury and lineup timing.** NOT runnable. injuries.json and lineups.json are overwrite snapshots; git history here has only 50 commits so first-seen times cannot be rebuilt; reads are 2/day. Parked as a logging spec.

## 3. Ranked pre-registered specs (nothing below is run; all are charged to K when first read)
| Rank | ID | Hypothesis / purpose | Design and sample | Pass bar | Cost |
|---|---|---|---|---|---|
| 1 | S1 (D) | Close coverage is cadence: one close read per game that has an open or shown pick | Add an X30 (or last read before tip) for any game with a shown pick; log `close_read_at`. Judge 14 consecutive slates | >= 70% of bets with status ok, <= 5% missing on E-days, line-moved reported separately. Metric only, no ROI | about 4 credits per game-read, picks fall on about 3 games a night = about 12 credits/day; Matt/CEO credit call, outside the protected reserve only if budget is granted |
| 2 | S2 (X5) | Restore B/D (or X) read for games where A shows Pinnacle, so pin_solo can fire; do not change the rule | Restart X5 clock the day cadence returns; frozen v2.6 | n >= 300 bets or CLV >= 0 over >= 200 closes, then ROI > 0 with BH q<0.10 over K=984 (and 1,091), night-clustered, night count >= 30, calibration slope CI contains 1 | same credit decision as S1; same reads serve both |
| 3 | S3 (NP1) | Pro-vs-casual split on paper only, definition frozen at rules.json np1 (.03) | Forward from Dec 25; single read at 150 Lab signals | ROI > +3%, LB90 > 0, CLV >= 0 on >= 70% coverage; no read before n=150 | free (paper), CLV needs S1 |
| 4 | S4 (C) | HR reprices teammate props late after a rotation player (>= 20 min) turns Out | Free log: append row per status change (player, status, first_seen, source) to data/state/injury_log.jsonl. Event study: HR de-vigged fair minus Pinnacle fair on teammate over at the next read, then price staleness bet at flat 1u | >= 300 teammate sides, ROI > 0 vs posted HR, LB90 > 0, BH over K | log free; the test also needs a read within 10-15 min of news (credits). Prior low: Pinnacle reprices in seconds, HR props already track |
| 5 | S5 (A) | Game lines vs pace/rest | Spec A in PROSPECTIVE_LOGGING_SPEC (under 10 credits/day) | n >= 300 sides per cell | Matt's call; not now at pool 160 |
Information per credit ranks S1 first by a wide margin: it unlocks the CLV half of X5, NP1 and every future rule at about 12 credits/day.

## 4. Rule proposal
None. No live rule changes and no evidence presented here supports one. Operational flag for CEO (not a rule): at A+C cadence pin_solo cannot produce picks, so the product is silent by design of the credit plan; choose between cadence and credits (Matt only for credits).

## 5. Open items for DS / QA
- Confirm K (976 vs 1,083) as REGISTRY asks; this file used 984 and 1,091.
- QA should recompute the 88.7% / 0% coverage split from clv/ and odds_close/ with own code and the 0-of-523 A-prior figure from shadow/.
