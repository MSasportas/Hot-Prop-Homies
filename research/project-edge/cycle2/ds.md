# Project Edge cycle 2, Data Scientist report (2026-12-27)

Pre-registration was written first and is in [ds_prereg.md](ds_prereg.md) (timestamped before any outcome was computed). No repo file changed. No paid data, no credits spent. Scripts and tables sit beside this file.

## Headline
| Item | Result |
|---|---|
| Rows charged this cycle | 33 (all X4). K primary 1,116 (1,083 + 33); lenient 1,009 (976 + 33) |
| BH q<0.10 survivors | 3 of 33, all "over-hold de-vig is a bad estimator" (NHL25 only; see X4) |
| Clean holdout (Dec 25+) | NHL Record 7 bets, 1 night, 1-6, -4.65u. NBA Record 0 bets. Nothing is judge-able |
| True-close coverage on holdout | NHL 0 (no read after the -45 min C read). NBA 0 (no close file since Dec 22; no pick to close) |
| X3 | NOT TESTABLE as specified (2025-26 history is Hard Rock only, no consensus) |

## K reconciliation (asked of DS in REGISTRY)
Gross = 600 + 107 + 76 + 300 = 1,083. The ~976 drops the DS 107 on the idea they re-test Sharp cells. They are distinct numbered cells and the overlap is partial and unquantified. DS answer: use 1,083 as primary; show 976 beside it; a survivor must clear both. Both columns are in the table below.

## X4 de-vig comparison (registered 33 rows, all ran, none dropped)
Scope caveat: this is a single book's own two-way pair (Hard Rock over and under), outcome = over won. It is NOT the consensus fair used by Gap+Guard, so it does not answer the consensus tail-slope question in NEXT_EXPERIMENTS X4. Universes: NHL26 (shadow open pairs, 2026-11-16 to 12-22), NHL25 (2025-26 shots, -45 min, second independent season), NBA26 (reads B/C/D first read, 2026-11-23 to 12-24).

| Universe | n pairs / nights | LL proportional | power - P | Shin - P | over-hold - P |
|---|---|---|---|---|---|
| NHL26 | 9,354 / 35 | 0.6741 | -0.0006 (p .04, q 1) | -0.0004 (p .02, q 1) | +0.0003 (p .76) |
| NHL25 | 18,238 / 165 | 0.6815 | -0.0001 (p .38) | -0.0001 (p .22) | **+0.0023 (CI +0.0012 to +0.0033, q 0.018)** |
| NBA26 | 6,931 / 29 | 0.6836 | 0.0000 (p .95) | 0.0000 (p .89) | +0.0017 (p .06, q 1) |

Reading:
- Proportional, power and Shin are statistically indistinguishable (differences under 0.001 nat; the two nominal p<0.05 in NHL26 are q=1). No evidence to move off proportional.
- Over-hold is worse. Bias check: over-hold understates P(over) by about 3pp in every universe (realised over minus over-hold fair: NHL26 +2.3/+3.4pp, NHL25 +3.2/+3.6pp, NBA26 +2.8/+2.7pp, low/high bucket). NHL25 clears BH at both K (q 0.017 and 0.0001); NHL26 and NBA26 are same sign, not BH-significant. Meaning: the hold is not all on the over, so over-hold overstates unders.
- Proportional shows an under-bucket over-bias in NHL26 (fair_over<0.45: -2.2pp, p .03, q 1) that did not replicate on NHL25 (-0.9pp, p .26) or NBA26. Not a finding.
- Repo check: `over_hold` is only logged in shadow (`fair_over_oh`); grep of both `scripts/` folders finds no decision using it. No live impact. Label: INDEPENDENTLY REPLICATED across two NHL seasons for the over-hold defect; everything else EXPLORATORY and null.

Proposed registry rows (append to REGISTRY.md; est = log-loss diff for L rows, mean(realised over - fair_over) for B rows; two-sided night-clustered p; q uses p=1 placeholders for prior K):

| Row | Universe | Test | n | Nights | Est | p | q (K 1,116) | q (K 1,009) |
|---|---|---|---|---|---|---|---|---|
| C2-X4-L1 | NHL26 | W - P | 9354 | 35 | -0.0006 | 0.0401 | 1.000 | 1.000 |
| C2-X4-L2 | NHL26 | S - P | 9354 | 35 | -0.0004 | 0.0242 | 1.000 | 1.000 |
| C2-X4-L3 | NHL26 | OH - P | 9354 | 35 | +0.0003 | 0.7567 | 1.000 | 1.000 |
| C2-X4-B1 | NHL26 | P fair_over<0.45 | 3512 | 35 | -0.0221 | 0.0324 | 1.000 | 1.000 |
| C2-X4-B2 | NHL26 | P fair_over>0.55 | 2315 | 35 | +0.0033 | 0.7607 | 1.000 | 1.000 |
| C2-X4-B3 | NHL26 | W fair_over<0.45 | 3512 | 35 | -0.0102 | 0.3083 | 1.000 | 1.000 |
| C2-X4-B4 | NHL26 | W fair_over>0.55 | 2315 | 35 | -0.0074 | 0.5009 | 1.000 | 1.000 |
| C2-X4-B5 | NHL26 | S fair_over<0.45 | 3512 | 35 | -0.0146 | 0.1510 | 1.000 | 1.000 |
| C2-X4-B6 | NHL26 | S fair_over>0.55 | 2315 | 35 | -0.0035 | 0.7479 | 1.000 | 1.000 |
| C2-X4-B7 | NHL26 | OH fair_over<0.45 | 3512 | 35 | +0.0228 | 0.0279 | 1.000 | 1.000 |
| C2-X4-B8 | NHL26 | OH fair_over>0.55 | 2315 | 35 | +0.0342 | 0.0035 | 0.988 | 0.893 |
| C2-X4-L4 | NHL25 | W - P | 18238 | 165 | -0.0001 | 0.3822 | 1.000 | 1.000 |
| C2-X4-L5 | NHL25 | S - P | 18238 | 165 | -0.0001 | 0.2153 | 1.000 | 1.000 |
| C2-X4-L6 | NHL25 | OH - P | 18238 | 165 | +0.0023 | 0.0000 | 0.018 | 0.016 |
| C2-X4-B9 | NHL25 | P fair_over<0.45 | 4246 | 165 | -0.0085 | 0.2598 | 1.000 | 1.000 |
| C2-X4-B10 | NHL25 | P fair_over>0.55 | 5996 | 165 | +0.0071 | 0.2703 | 1.000 | 1.000 |
| C2-X4-B11 | NHL25 | W fair_over<0.45 | 4246 | 165 | +0.0007 | 0.9274 | 1.000 | 1.000 |
| C2-X4-B12 | NHL25 | W fair_over>0.55 | 5996 | 165 | -0.0024 | 0.7113 | 1.000 | 1.000 |
| C2-X4-B13 | NHL25 | S fair_over<0.45 | 4246 | 165 | -0.0026 | 0.7321 | 1.000 | 1.000 |
| C2-X4-B14 | NHL25 | S fair_over>0.55 | 5996 | 165 | +0.0010 | 0.8776 | 1.000 | 1.000 |
| C2-X4-B15 | NHL25 | OH fair_over<0.45 | 4246 | 165 | +0.0323 | 0.0000 | 0.017 | 0.016 |
| C2-X4-B16 | NHL25 | OH fair_over>0.55 | 5996 | 165 | +0.0360 | 0.0000 | 0.000 | 0.000 |
| C2-X4-L7 | NBA26 | W - P | 6931 | 29 | +0.0000 | 0.9496 | 1.000 | 1.000 |
| C2-X4-L8 | NBA26 | S - P | 6931 | 29 | -0.0000 | 0.8864 | 1.000 | 1.000 |
| C2-X4-L9 | NBA26 | OH - P | 6931 | 29 | +0.0017 | 0.0623 | 1.000 | 1.000 |
| C2-X4-B17 | NBA26 | P fair_over<0.45 | 1821 | 29 | -0.0078 | 0.5010 | 1.000 | 1.000 |
| C2-X4-B18 | NBA26 | P fair_over>0.55 | 1530 | 29 | +0.0008 | 0.9510 | 1.000 | 1.000 |
| C2-X4-B19 | NBA26 | W fair_over<0.45 | 1821 | 29 | +0.0004 | 0.9722 | 1.000 | 1.000 |
| C2-X4-B20 | NBA26 | W fair_over>0.55 | 1530 | 29 | -0.0070 | 0.5817 | 1.000 | 1.000 |
| C2-X4-B21 | NBA26 | S fair_over<0.45 | 1821 | 29 | -0.0025 | 0.8296 | 1.000 | 1.000 |
| C2-X4-B22 | NBA26 | S fair_over>0.55 | 1530 | 29 | -0.0043 | 0.7359 | 1.000 | 1.000 |
| C2-X4-B23 | NBA26 | OH fair_over<0.45 | 1821 | 29 | +0.0284 | 0.0198 | 1.000 | 1.000 |
| C2-X4-B24 | NBA26 | OH fair_over>0.55 | 1530 | 29 | +0.0265 | 0.0442 | 1.000 | 1.000 |
(Row ids are numbered in output order: universe NHL26, NHL25, NBA26; within each, L = W, S, OH minus P, then B = P, W, S, OH x (fair_over<0.45, >0.55). Ids are labels only; each ID in the CSV matches in order.)

## X3
NOT VERIFIED, 0 rows. The tgz (`sports/nhl/research/data/hist_2025-26_hardrock.tgz`) holds 1,311 shots-at-45-minutes files, one book only (hardrockbet, checked in all 200 sampled). There is no consensus gap in 2025-26, so the registered slope-by-gap test cannot run. A model-gap variant would be a new hypothesis on offsets fitted to that season: not run. The same file is a usable second season for any HR-only mechanism test (X4 used it). Unblocking needs a second-season consensus that does not exist; do not buy one.

## X2 close coverage (descriptive, 0 rows)
| Sport | Holdout state |
|---|---|
| NHL | Dec 26: 11 games read A, B, C (33 fetches). Shadow close = pull C for 392 of 402 rows, i.e. -45 min, not a close. Paper-log "clv_pct" (+4.3, +5.0 on the 2 flags) is that pseudo-close. True-close coverage 0 of 7 bets. No extra -10 min read exists |
| NBA | Reads on Dec 25-27 are A and C only (no B, D, X reads). `odds_close/` last file Dec 22, `clv/` last Dec 23. 0 closes since the holdout began. All 13 odds keys show empty (left 0); status shows pool_left 160, thin_alert true, thin_streak 3 |
X2 prospective collection as specified (close for every candidate line) is not running in either sport. CLV test trigger (70% coverage) is not near.

## X7 Lab hygiene (descriptive, 0 rows)
| Check | Now |
|---|---|
| Live tracks in config/lab.json | NHL 12, NBA 15 = 27 (X7 proposed cap 10) |
| Retired lines on file | NHL 22, NBA 16 |
| AH2 vs AH6 (identical, double counted) | Still both listed, both 11 bets 1-10 -9.23u |
| NHL tracks at the 300 horizon | q24 322 bets listed |
| NBA tracks past `need` | NP1 210 vs need 150 (+10%, outcome "review"); live NP1 is suspended and the known Lab-vs-live divergence (defect 4) is unresolved |
| Alpha-spending budget | none exists; gate is z>=1.28 at 40 bets with 5-bet looks to 100, i.e. about 13 looks per track, 27 tracks |
Open data defect: q24 bets list ends 2026-12-01 (last 8 dates 11-21 to 12-01) although the file says updated 12-27. 0 bets Dec 2-27. Cause NOT VERIFIED (possible silent stop, same class as the Dec 16-22 NHL pause). Engineer should check before anyone reads q24 as current.

## Forward scoring, clean holdout (2026-12-25 on only). Descriptive. No verdicts.
Judged-n not reached by anything. This partial read spends no holdout.
| Item | n (graded) | W-L | Units | ROI | Nights | CLV coverage | vs judged-n |
|---|---|---|---|---|---|---|---|
| NHL Record Gap+Guard (live) | 7 | 1-6 | -4.65 | -66% | 1 (Dec 26; no NHL games Dec 25) | 0/7 true close | Lab gate 40 |
| of which shots unders | 2 | 0-2 | -2.00 | | 1 | 0 | |
| of which points overs | 5 | 1-4 | -2.65 | | 1 | 0 | |
| NBA Record (pin_solo, np1) | 0 | | | | 0 | | X5 300 |
| X5 pin_solo frozen v2.6 | 0 | | | | 0 | 0 closes | 300 bets or 200 closes |
| NP1 Lab (re_np1_all excluded) | 4 | 3-1 | +1.53 | +38% | 2 (Dec 25, 26) | not in file | 40 |
| re_np1_all | 0 | | | | 0 | | 100; 8 bets total, last Dec 23 |
| NP3 | 0 | | | | 0 | | |
| SHR1_all | 16 | 8-8 | -2.30 | -14% | 1 | window CLV not in file (all-time close CLV -7.2%, n 30) | |
| SHR1s_all / SHR1s_cap (identical) | 3 | 2-1 | +0.20 | +7% | 1 | | |
| R30a gap under (NHL idea 23 refined) | 9 (14 flagged) | 3-6 | -2.53 | -28% | 1 | 0 true close | 300 |
| NHL team totals log | 62 of 168 lines graded Dec 26 | n/a | n/a | n/a | 1 | n/a | no bet rule exists; log only |
| W1 late-slot shots 1.5 unders (my build from shadow, first read, >=21:00 ET, price >= -200) | 31 | 13-18 | -4.75 | -15% | 1 | 0 | 150 |
| W2 pull C vs B CLV | 0 | | | | | final-read log not built | 100 each |
| X6 line 1.5 | 1 Record bet | 0-1 | -1.00 | | 1 | | 100 |
| X6 read C vs B | B 6, C 1 in Record | B 1-5, C 0-1 | | | 1 | | 100 each |
| LL3b loose / LL3a tight (Lab) | 6 / 10 | 3-3 / 4-6 | +0.21 / -1.15 | | 1 | | 300 |
| NBA pin_judge, threes_judge, fast_checks | 0 | | | | | | none logged after Dec 23 (fast_checks last night Nov 13) |
Notes:
- R30a: my independent recompute from the shadow log reproduces the Lab file exactly (14 flagged, 9 graded, 3-6, -2.53u). All 14 R30a nights since Dec 23 are Dec 26 only, so its whole forward is inside the holdout.
- W1 is my build from the written rule (RESULTS.md): the Lab log named in the spec was not found as a separate file. Treat n=31 as one night, 31 correlated lines.
- Not windowable (summary-only, shallow git history of 1 day): MM*, NN*, R28a, q24 (no bets after Dec 1). No holdout numbers for these; listed as NOT VERIFIED rather than guessed.
- Dec 27 slates have no graded results yet (NHL 95 shadow rows ungraded).
- Everything above is one night per sport at most. At current volume (NHL about 2.7/day, NBA 0 right now) none of these can be judged for weeks to months.

## Defects and flags for the CEO
1. NBA is producing 0 picks and reads only A and C since Dec 25: all odds keys empty, thin_alert true. The holdout is not accumulating for NBA (X5 n=0). Matt-level item (odds keys), CEO to confirm.
2. q24 log has no bets after Dec 1. NOT VERIFIED cause. Engineer.
3. X2 true-close collection is not implemented in either sport.
4. W2 needs the final-read log; it does not exist.
5. W1 has no standalone log; DS built it from shadow.
6. Lab size (27 tracks) and AH2/AH6 duplicate still open (X7).

## Files
/mnt/project-files/research/project-edge/cycle2/ds_prereg.md, ds.md, tbl_X4_devig.csv, x4_devig.py, fwd_a.py, fwd_b.py, fwd_c.py
