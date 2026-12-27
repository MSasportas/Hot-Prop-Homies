# Project Edge cycle 2, DS PRE-REGISTRATION (2026-12-27)

Written BEFORE any outcome for the tests below was computed. Seen before writing: file listings, schemas, and that the 2025-26 history tgz holds Hard Rock-only shots pairs (no other books) with `actual`. No result, ROI or log loss was read.

Standard: strict (LOOP.md). Hard Rock posted price, flat 1u, push = 0 / excluded from log loss, night = cluster, SE = max(iid, CR1), p from t(nights-1), BH q<0.10 over the whole registry, no alpha reset. Two-sided p.

## Count (K reconciliation)
Gross registry = 600 + 107 + 76 + 300 = 1,083. The ~976 leaves out the DS 107. DS decision: the 107 are distinct numbered cells (ds/EXPERIMENTS.csv); overlap with Sharp cells is partial and unquantified, so no discount is justified. PRIMARY K = 1,083 + new cycle-2 rows; ~976 + new shown beside it. A survivor must clear both.

## X4 de-vig comparison (33 rows)
Question: which de-vig of a single book's two-way pair predicts the realised side best, and is the bias by side.
Methods (parameter-free, so no refit; walk-forward = evaluate on the window after explore): P proportional; W power (k solving p_o^k+p_u^k=1); S Shin (two-outcome, z solved per pair); OH over-hold (all hold on over, repo `over_hold`).
Pair = Hard Rock over and under price on the same line. Outcome = over W/L (push dropped). One observation per player-market-line-night (first read).
Universes (declared before output):
| U | Data | Window (tested) | Not tested |
|---|---|---|---|
| NHL26 | shadow `open` pair (o_over,o_under), results | 2026-11-16 to 2026-12-22 | 10-12 to 11-15 reported only |
| NHL25 | 2025-26 `work/shots45_lines.jsonl` ok=True, `actual` present, -45 min read, whole season (second independent season) | all | none |
| NBA26 | shadow `reads` first read in {B,C,D} per slate-game-pid-market-line, price+other_price, box-graded | 2026-11-23 to 2026-12-24 | 10-25 to 11-22 reported only |
Min n per universe 500 pairs or the universe is dropped by rule.
Rows:
- L1-L9: per-pair log loss difference (method minus P) for W, S, OH in each of NHL26, NHL25, NBA26; night-clustered t. (Log loss differences clip p to [1e-6,1-1e-6].)
- B1-B24: per universe x method (P,W,S,OH) x tail bucket (fair_over < 0.45; fair_over > 0.55): mean(realised over - fair_over), night-clustered, test vs 0.
Pass bar for "method preferred": lower log loss with BH q<0.10 in BOTH NHL seasons or NBA, and no worse in the other universes. Otherwise default = no change to repo method. The repo does not change on this; a method change needs Sharp + Engineer and Matt if it touches live bets.

## X3 (NHL dense mechanism on 2025-26)
NOT TESTABLE AS SPECIFIED. The tgz has Hard Rock only (checked: 200 of 200 sampled files, one book). No consensus gap exists on 2025-26. Zero rows charged. A model-gap substitute (frozen offsets) would be a different, unregistered hypothesis and its offsets were fit on this season: not run. Status NOT VERIFIED. Needs a logged second-season consensus, which does not exist.

## X2 true-close coverage; X7 Lab hygiene
Descriptive counts only (no p-value, no verdict): 0 rows charged. X2 coverage = share of candidate lines with a close read logged on or after 2026-12-25, per sport. X7 = counts of live tracks, duplicate tracks, tracks past retire horizon, from config/lab.json.

## Forward scoring (clean holdout, 2026-12-25 on only)
Descriptive only: n, W-L, units, ROI, nights, CLV coverage. No p-values and no verdicts below judged-n (W1 150, W2 100 each, X5 300 bets or 200 closes, X6 100, Lab promotion gate per lab.json). Each item that reaches judged-n gets exactly one registry row when judged, not before. This partial read is NOT the judged read of any watch; it spends nothing. 0 rows charged now.
Items: re_np1_all, NP1, SHR1 (if tracked), R30a, NHL idea 23 (if tracked), NHL team-totals log, live rules (NHL Gap+Guard, NBA pin_solo), W1, W2, X5, X6.

## Charged this cycle
33 rows (X4). New K = 1,116 (primary) / 1,009 (lenient). BH over all, prior = p=1 placeholders.
