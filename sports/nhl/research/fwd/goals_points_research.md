# Goals & Points Market Research — 2026-11-30

Researcher analysis. Source data: `data/shadow/` (all 48 nights, Oct 12 – Nov 30), `data/odds/` (all 48 days). Goals historical archive (`research/data/hist_2025-26_hardrock.tgz`) checked for goals/points data — not available (shots only). No results leaked from future dates.

---

## 1. Market availability

| Market | Days available | Days with other books | Avg games/day |
|---|---|---|---|
| Shots | 48 / 48 | 48 | ~14 |
| Points | 38 / 48 | 32 | 7.2 |
| Goals | 5 / 48 | **0** | 2.5 |

**Goals is dead.** Hard Rock offered goals only Oct 12–17 and no other book offered it in `others` on any day. There is no comparison book to compute a gap against, and 5 days is insufficient for any analysis. If HR brings the market back alongside Pinnacle/DK, revisit.

**Points has sufficient volume.** 32 days with both HR and other books (Oct 28 onward, 7-book average). 4,838 graded rows as of Nov 30.

**Lines:** 94.3% at 0.5, 5.7% at 1.5, <0.1% at 2.5. Almost entirely over/under 0.5 points.

**Position split:** 22.1% defenders (D), 77.9% forwards (F).

---

## 2. Gap distribution: points vs shots

`hr_vs_consensus` = HR no-vig fair (over) − consensus median no-vig fair (over).

| Market | Mean gap | Median gap | Interpretation |
|---|---|---|---|
| Shots | +0.015 | +0.014 | HR systematically prices shots over as MORE likely than consensus |
| Points | +0.001 | 0.000 | HR prices points symmetrically with consensus — no directional bias |

The shots market has a systematic skew (HR prices the over higher). Points has no such skew. This matters: for shots, we're betting the OVER when HR is unusually below its own average. For points, we're betting whichever side HR prices below consensus with no baseline skew to overcome.

---

## 3. Defender points gap — the key finding

When HR's gap vs consensus is sufficiently negative on a **defender's** points line, the over outperforms.

| Threshold | n | ROI | Hit% | CLV (open vs close-cons) |
|---|---|---|---|---|
| gap <= -0.5% | 283 | +4.2% | 48.8% | — |
| gap <= -1.0% | 190 | +6.0% | 50.0% | -1.0% |
| gap <= -1.5% | 125 | +9.0% | 52.8% | — |
| gap <= -2.0% | 96 | +11.1% | 53.1% | ~-1.0% |
| gap <= -3.0% | 47 | -0.4% | 48.9% | — |

All from B-read (`open`), all graded, seen data only (Oct 12 – Nov 30). Price filter: >= -200.

**Key observations:**
- The edge is monotonically increasing from -0.5% to -2%, then disappears at -3% (too few bets, possibly noise).
- CLV at -1% threshold: mean = -1.0%, 24% of bets have positive CLV. The price moves slightly against us after the B-read. The raw win rate still delivers +6% ROI despite the negative CLV — either the gap itself is predictive of outcomes, or this is noise.
- Average price for favorable-gap defenders: median +110, mean +13. These are mostly plus-money or close to even-money bets.
- 198 total bets in 38 qualifying days = **~5.2 bets/day**. At that rate, 100 forward bets = ~19 days (~3 weeks).

**Why defenders specifically?**
- Defenders score infrequently: 43% hit rate on over 0.5 points vs ~46% for forwards. The market is thin (fewer bets traded, less model attention).
- When HR's probability is 1%+ below consensus on a low-volume player type, consensus is more likely to be "right." HR may lag on updating defender pricing.
- Forwards show no such edge: +gap<=-1% forward ROI = -2.7% (n=935). The forward market appears efficiently priced.

---

## 4. All-player points gap (baseline — not promising)

| Threshold | n | ROI | Side |
|---|---|---|---|
| gap <= -1% (over) | 1125 | -1.3% | over |
| gap <= -2% (over) | 637 | -1.8% | over |
| gap <= -5% (over) | 29 | +8.9% | over |
| gap >= +5% (under) | 48 | +23.1% | under |

**All-player over at gap<=-1%** (-1.3% ROI) is marginal and likely not actionable at any threshold that produces enough volume. The gap<=5% and under>=5% cells are far too small (n<50) to draw conclusions — the non-monotonic pattern (gap<=3% = -4.1%, gap<=5% = +23.1%) looks like noise.

**Not recommending forward tests on all-player points gap or points under gap.**

---

## 5. Line analysis (0.5 vs 1.5)

| Line | n | Over ROI | Avg price | Notes |
|---|---|---|---|---|
| 0.5 | 4,282 | -7.0% | +7 (avg) | Mixed pos/neg prices |
| 1.5 | 281 | -1.4% | +128 (avg) | Mostly plus money; elite players |

The 1.5 line is overwhelmingly plus money (+91% positive-priced). With only 281 rows it's too thin for subgroup analysis. Within defenders at 1.5: n=18, ROI=+18.6% — interesting but meaningless at this sample size.

---

## 6. Rest and schedule effects

| Situation | Over ROI | n |
|---|---|---|
| Team B2B | -8.6% | 610 |
| Team 3+ rest days | -13.4% | 388 |
| Normal | -5.6% | 3,566 |

No exploitable rest edge. B2B teams performing worse for the over is consistent with fatigue. 3+ rest being the worst is unexpected but likely small-sample. **Not recommending rest/schedule hypothesis.**

---

## 7. Goals market — why it's a dead end

- 5 days of data, no comparison books (zero appearances of goals in `others`)
- All over-0.5 at positive prices (+125 to +1750). No under sides. Very different structure from shots/points.
- 2025-26 historical archive has zero goals market data (shots only).
- **Action: Monitor.** If HR reintroduces goals alongside Pinnacle/DK in future seasons, the gap analysis framework would apply immediately. Build a scraper to detect this.

---

## 8. Comparison to shots baseline (shadow log)

For context, the same gap analysis on shots in the shadow log:

| Threshold | n | ROI |
|---|---|---|
| Shots gap <= -1% (over) | 700 | -5.9% |
| Shots gap <= -2% (over) | 395 | -10.5% |

The shots gap in the shadow log is NEGATIVE at these thresholds. The live q24 test (+5.7% ROI) uses a different read (A-read) with specific filtering. The shadow log uses the B-read open data. **The two should not be compared directly.**

The key takeaway: the defender points gap (+6% at -1%) outperforms the all-player shots gap at the same threshold in the same data. That's a meaningful finding.

---

## 9. Hypotheses proposed for Sharp review

Two forward tests are worth registering. See `goals_points_tests.json` for the full spec.

**H-A: `points-def-gap`** (register now)
- Rule: Points market, defender (pos=D), B-read, HR gap vs consensus <= -1%, HR price >= -200
- Seen: n=190, ROI=+6.0%, CLV=-1.0%
- Volume: ~5 bets/day on qualifying days; 100-bet target in ~3 weeks
- Decision bar: n>=100, ROI>0, one-sided p<0.05

**H-B: `points-def-tight-gap`** (can share scorer with H-A, register as variant)
- Rule: Same as H-A but gap <= -2%
- Seen: n=96, ROI=+11.1%
- Volume: ~2.5 bets/day; 100-bet target in ~6 weeks

**Goals:** Not actionable. No test spec written.

**Points under / all-player gap:** Not recommending forward tests. Sample sizes at meaningful thresholds are too small and the ROI pattern is non-monotonic.

---

*Analysis run: 2026-11-30. Script: scratchpad (not in repo). Data: data/shadow/, data/odds/ read-only. No results seen before this date were used to filter the data. All figures are "seen" (Oct 12–Nov 30) and are not forward-test results.*
