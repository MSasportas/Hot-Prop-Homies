# Strategy classification (criteria in ds/PREREG.md; fixed before the numbers)

Source: the DS cycle-1 `CLASSIFICATION.md` (moved here, this file supersedes it), with the validator correction applied (validation/QA_VALIDATION.md, Defect 3): NHL has no true closing line, so every NHL "CLV" figure here is the 45-minute pseudo-close of the same consensus and is mechanical. It cannot justify a retire or a promotion. Rows below that cited it now rest on the ROI evidence alone. Edits from the DS original are marked **[corrected]**.

VALIDATED needs n >= 300 live bets, >= 30 nights, BH q < 0.10, CLV >= 0 with >= 70% close coverage, calibration slope CI containing 1. Nothing qualifies. Z values are night-cluster (bets-list tracks) or approximate 1.05/sqrt(k) (summary-only NHL tracks). Lab tracks are research, never the Record.

## Live rules
| Rule | Evidence | Class |
|---|---|---|
| NHL gap_guard, all | 178 bets +11.67u, ROI +6.6% (CI -12 to +26), p 0.50; first month +31%/bet then fades; step-1 mechanism reproduced; calibration slope 0.82 (CI -0.5 to 2.1); CLV not measurable | INCONCLUSIVE |
| NHL gap_guard shots | 134 bets +6.7u, +5.0% (CI -14 to +24); after Nov 16 51 bets -2.1% | INCONCLUSIVE |
| NHL gap_guard points (paper_watch, tier 2) | 44 bets +4.97u, +11.3% (CI -27 to +50) | EXPERIMENTAL (n < 100) |
| NHL q24 (1 PM price) live slot | HELD inactive (Matt 2026-12-08), 0 live bets. Lab fwd 322 bets 173-149 +18.2u, cluster z 1.01 over 19 nights, pseudo-CLV +3.6pp (mechanical) | INCONCLUSIVE (not PROMISING: z < 1.28) |
| NBA pin_solo, all | 181 bets +3.23u, +1.8% (CI -12 to +16); then 127 bets +7.6% vs 54 bets -12.0%; CLV -1.14pp (47% coverage); amended 6 times on discovery data | INCONCLUSIVE, lean negative |
| NBA pin_solo rebounds | 56 bets +5.08u | EXPERIMENTAL |
| NBA pin_solo points / assists / threes | 58 -4.47u, 30 -1.59u, 37 +4.21u | EXPERIMENTAL (threes unders already pulled by the Sharp: 27 bets -6.85u) |
| NBA np1 (Lab NP1 live) | Live 34 bets -5.32u (CI -54 to +23%); Lab 206 bets +18.7u z 1.37 but promotion basis was the first 84 (+11.37u) and live diverged from Lab | SUSPEND (leash tripped 2026-12-18) |

## NHL Lab tracks (13) and retired
| Track | k, W-L, units | Class |
|---|---|---|
| LL3b loose | 211, 112-99, +17.3, z 1.14, CLV +2.7pp | INCONCLUSIVE (closest to PROMISING; previously retired once at 62-46) |
| MM3a persist | 266, 135-131, +9.6, z 0.56 | INCONCLUSIVE |
| MM5b fade | 215, 134-81, -6.5, z -0.42, CLV -6.9pp | INCONCLUSIVE, lean RETIRE on ROI (no signal) **[corrected]**: not on CLV |
| NN2fa follow market | 186, 90-96, -18.1, z -1.27, CLV -8.4pp | RETIRE as no signal **[corrected]**: negative ROI, z -1.27, no positive evidence; not a CLV retire (NHL pseudo-CLV is mechanical) |
| NN2fb follow HR | 185, 96-89, -13.1, z -0.92, CLV -7.2pp | RETIRE as no signal **[corrected]**: same basis as NN2fa |
| MM2a split / MM2b split 2% | 40 (-4.7u) / 22 (-4.3u) | EXPERIMENTAL |
| MM3b confirm, NN5 market moves, R28a points gap | 4 / 8 / 20 bets, negative | EXPERIMENTAL |
| NN6 fade soft, R30a gap under | 0 bets | EXPERIMENTAL (no data) |
| R28c rest mirror (control) | 3,286 bets -334.7u, -10.2%, z -5.6 | REJECTED (and a useful negative control: -10% is the price of random HR bets) |
| 21 retired tracks (lab_retired.jsonl) | e.g. LL1f-fade -58.0u, LL4b -34.4u, R28b lva over -43.7u, R28d backup goalie -45.8u, MM5a -23.3u | RETIRE (done) |

## NBA Lab tracks (17) and retired
| Track | k, W-L, units | Class |
|---|---|---|
| NP1 | 206, 119-87, +18.7, z 1.37 | INCONCLUSIVE, driven by promotion window; see np1 above |
| NP3 | 10, 5-5 | EXPERIMENTAL |
| NP2 | 0 | EXPERIMENTAL (no data) |
| fast_checks (same live rule, extra reads) | 95, 48-47, -2.5 | INCONCLUSIVE |
| threes_judge | 60, 24-36, -7.9, z -0.97 | INCONCLUSIVE, lean RETIRE |
| AH9 / AH10 / AH12 / AH14 | 65 -7.3 / 94 -12.5 / 62 -8.9 / 27 -6.5 | INCONCLUSIVE, all negative; lean RETIRE |
| AH2 = AH6 (identical), AH3, AH8, AH11, AH15, AH7 | 11 (1-10), 5, 10 (1-9), 9, 12 (1-11, z -2.8), 1 | EXPERIMENTAL; AH2/AH6/AH8/AH15 REJECTED on direction (very small n, upper bound < 0) |
| AH1, AH5 (in lab_ah.json, not on the Lab list) | 74 -14.5 / 40 -10.6 | REJECTED-leaning, RETIRE |
| 14 retired (DM1, NP4 -61.7u, DM2 -33.3u, ...) | | RETIRE (done) |

Note on the Lab's gate: 40 bets and z 1.28 admits, at 5 to 40 looks per track, a large share of luck (a 40-bet ROI standard error is about 17%); that gate is a trial ticket, not evidence, as designed. Under the strict standard nothing here is above INCONCLUSIVE.
