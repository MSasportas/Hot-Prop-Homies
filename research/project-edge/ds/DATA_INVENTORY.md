# Task 4: Data inventory (what exists, coverage, what must be collected prospectively)

| Asset (repo path) | Span | Granularity | Coverage notes | Use |
|---|---|---|---|---|
| NHL Record `sports/nhl/data/record/events.jsonl` | 2026-10-20 to 2026-12-15 picks (542 events) | shown/locked/pulled/graded/regraded per pick | 178 picks; 1 reset 2026-10-19 (82 lines archived) | Ground truth |
| NBA Record `sports/nba/data/record/events.jsonl` | 2026-10-28 to 2026-12-23 (857 events) | same | 218 picks (215 W/L, 3 VOID) | Ground truth |
| NHL odds `data/odds/*.json` | 2026-10-12 to 2026-12-22, 70 slates, 1,477 fetches | reads A (1 PM), B (-90 min), C (-45 min) per game; HR + 8 other books (Pinnacle from 10-19) | 504 of 514 scheduled games with B or C; 459 with A,B,C; Pinnacle missing before 10-19 | Prices, consensus, replay |
| NHL shadow `data/shadow/*.json` | same 70 slates, 16,667 rows (8,774 shots, 7,893 points) | per line: open and close read (earliest/latest), model p, consensus, result | results graded; 188 VOID (19 false, Oct 22). Only open/close, not B/C reads | Outcome labels for non-picks |
| NHL stats `data/state/stats/20262027/*.gz`, seed 2025-26 | to 2026-12-22 | per player-game: toi, shots, goals, assists, points | stats source in fallback now | Features, grading cross-check |
| NHL paper / paper_watch `data/paper/`, `paper_watch/points/` | flags to 2026-12-16 / 12-18 | flag, veto, close(pseudo), grade | missing Nov 5-9 (defect 2) | Research log |
| NHL 2025-26 Hard Rock history `research/data/hist_2025-26_hardrock.tgz` (6 MB), `hist_addon_..._h2h_saves.tgz` | 2025-26 season | HR shots lines (used for frozen offsets) | not unpacked here | Cycle-2: walk-forward model refit |
| NHL featured `data/featured/` | 2026-11-03 to 2026-12-22 (48 days) | team totals etc. | | untested |
| NHL lineup_history, goalies | 70 days | lineups | | Features |
| NBA odds `data/odds/*.json` | 2026-10-25 to 2026-12-23, 57 slates, 2,980 fetches | reads A, B, C, D and X360..X30; HR + 9 books (Pinnacle ~98%) | reads vary by credit budget | Prices |
| NBA shadow `data/shadow/*.json` (84 MB) | 2026-10-25 to 2026-12-24 (61 days) | `reads`: every HR line/side at each read, market fair, pin fair, gap, final; `solo`: pin_solo candidates | no outcomes; join to box | Candidate universe |
| NBA closes `data/odds_close/` + `data/clv/` | 2026-11-13 to 2026-12-22 (25 days) closes; CLV rows 2026-10-28 to 12-23 | closing HR read for games holding a pick | only games with a pick; 102/215 usable | CLV |
| NBA line_history | 2026-12-02 to 2026-12-23 (21 days) | per-line history | short | line-move studies |
| NBA box `state/box/players_2026-27.json.gz` (10,663 player-games, 2026-10-26 to 12-23); `seed/` 2025-26 players/teams | | pts, reb, ast, fg3m, min, starter, dnp | no FGA/FTA/usage/turnovers | Grading, features |
| NBA lab/watch research files | Nov to Dec | bets lists per Lab track | | Lab audit |
| Prior research `/mnt/project-files/research/` | 5 folders | CSVs of ~600+ tests and 200 ideas | cell-level files 3,424 + 916 + 760 cells | Multiple-testing count |

## Gaps that matter
1. NHL true close: none. Reads stop at C (-45 min); no read in the last 10 minutes. Cannot compute true CLV for any NHL bet.
2. NBA closes only where a pick existed, from Nov 13: no close for non-picks, so no CLV for the rejected universe.
3. Outcomes for NBA shadow rows must be joined from box (done in this cycle for solo + reads; DNP and push dropped).
4. Hard Rock only in NHL odds for the pick book; no DraftKings/other-book price history beyond the `others` snapshot at each read.
5. Short history: 70 NHL slates, 57 NBA; only two months; no playoff or full-season seasonality; stability across calendar months untested.
6. No injury/lineup timestamps tied to price reads in NBA (injuries.json is a current snapshot).

## Must be collected prospectively (from 2026-12-25, new pre-registered holdout)
- NHL and NBA closing read for EVERY game that has a posted HR line on the candidate list (not just picks): one extra read at -10/-3 min, both sports. NHL cost estimate 1 credit/market per game; NHL credits left 2,436 total today with 436+500x4 on keys 5 to 9.
- Log of every candidate line at every read with the full decision trace (which filter killed it) and the engine's own model probability (so the guard can be reproduced exactly).
- Block/pause log: reason code per slate when `block_new` is true (would have explained defect 1).
- Unpack and index the 2025-26 Hard Rock history so models can be walk-forward tested on a second season.
