# Prospective logging spec (for Engineer, Hard Rock only, no code in this file)

Purpose: make hypotheses 1, 4-9, 20 testable. Append-only JSONL under a new data/team_markets/ folder (research-only, never the Record). Free feed only (same odds feed, extra markets on the reads already paid; cost check by Engineer before enabling, Matt only if credits are needed).

1. Team markets at Hard Rock: h2h, spreads (main), totals (main), alternate_spreads, alternate_totals, team_totals, h2h_p1, totals_p1, spreads_p1. Keys already appear in state/market_menu.json. Store {game_id, read_at, market, point, outcome, price, book}. Reads: A (1 PM), B, C pulls plus a read within 3 minutes of every goalie status change and of every lineup change.
2. Consensus for the same markets from the 9 consensus books (featured/ already holds some; keep timestamps so lag can be measured).
3. Goalie events: append when status changes (expected->confirmed, name changes), with the read timestamp, in the same file keyed by game_id. (state/goalies.json is overwritten daily today.)
4. Alt shots ladder: all rungs (1.5..5.5) both sides, same reads as the main line.
5. Props not yet stored: assists, goals, power-play points, saves (restart), logged in the shadow format (open/close, result at grade).
6. Final read at pull_latest (<= 10 min to puck) for every flag, so CLV exists for pull-C flags (today pull C has no CLV: 31 C flags, 0 CLV values).
7. Schedule density columns on every shadow row: games_in_last_4_days (team), days_since_last_game (already: rest), first_game_after_break flag.
8. Grading: game final score by period, empty-net goals, so period/team-total/spread markets can be graded.

Sample sizes needed (rough, 90% LB>0 with ROI 5%, per-bet SD 1.0): about 270 independent bets per hypothesis; at ~10 qualifying games a night that is 6-8 weeks per team-market idea. Run each as paper (data/paper_watch style) first.
