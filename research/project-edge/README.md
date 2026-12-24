# Project Edge

Standing research loop that looks for real, testable edge at Hard Rock Florida in both sports, under one strict statistical standard. Procedure: [LOOP.md](LOOP.md). Nothing here changes a live rule, the Record, or code. Process row: `docs/orchestration.md` ("Project Edge research loop").

## Status (as of 2026-12-24, cycle 1 complete)

| Item | Count / state |
|---|---|
| Cycles run | 1 (DS, NHL Sharp, NBA Sharp in parallel, then independent QA validation) |
| Hypotheses registered | NHL 20, NBA 25 (see [REGISTRY.md](REGISTRY.md)) |
| Tests run (numbered) | DS 107, NHL Sharp 300, NBA Sharp 76 |
| Prior tests carried in | 600 (CEO figure) |
| Unified multiple-testing count K | ~976 (see REGISTRY.md for the reconciliation note) |
| Passed validation | 0 |
| Live-rule classification | none above INCONCLUSIVE ([STRATEGY_CLASSIFICATION.md](STRATEGY_CLASSIFICATION.md)) |
| Independent validation | headline numbers CONFIRMED, one cause partial ([validation/QA_VALIDATION.md](validation/QA_VALIDATION.md)) |
| Open defects | NHL silent zero-pick stretch Dec 16-22 (cause partial); paper log gap Nov 5-9; NHL has no true close; NP1 Lab vs live divergence |

## Cycle 1 headline
- No rule has a demonstrated edge, and none is shown to lack one. The December downswing is statistically ordinary in both sports.
- NHL Gap+Guard: 89-89, +11.67u, 178 bets. NBA pin_solo + np1: 111-104-3V, -2.10u, 215 bets.
- ROI cannot validate these rules at today's volume (about 4,100 NHL / 2,300 NBA bets for +5% ROI at 80% power). Only prospective CLV and dense mechanism tests can.
- Hard Rock first-read prices lose in nearly every segment by about the hold. The NHL over-side tax is real (1.9 / 2.9 / 4.7pp on shots 1.5 / 2.5 / 3.5); engine offsets are within about 1.5 SE.
- The only clean holdout is data from 2026-12-25 onward.

## Folder map

| Path | What |
|---|---|
| [LOOP.md](LOOP.md) | Cycle procedure, roles, holdout rule, resume triggers |
| [REGISTRY.md](REGISTRY.md) | Single hypothesis and experiment registry, BH rule |
| [BACKLOG.md](BACKLOG.md) | Prioritized next experiments and logging specs |
| [STRATEGY_CLASSIFICATION.md](STRATEGY_CLASSIFICATION.md) | Every live rule and Lab track classified |
| `ds/` | Data Scientist cycle 1: PREREG, AUDIT, FORENSICS, BETS_NOT_MADE, DATA_INVENTORY, EXPERIMENTS.csv, scripts (`run_all.sh` reproduces) |
| `nhl-sharp/` | NHL Sharp: HYPOTHESES, RESULTS, logging spec, `code/` |
| `nba-sharp/` | NBA Sharp: HYPOTHESES_RANKED, REGISTRATION, RULE_REVIEW, DIAGNOSIS, logging spec, scripts, `tests.jsonl` |
| `validation/` | QA recomputation from raw records |

Large regenerable tables (`screen_cells.csv`, `tbl_D/E/F_*.csv`) are not committed; rerun the scripts that write them. The scripts read repo data read-only.
