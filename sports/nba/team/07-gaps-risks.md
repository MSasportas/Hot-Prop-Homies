## 7. Known gaps and risks
1. **Edge vs the book is unproven.** Gap + Guard is a hypothesis carried over from NHL (live there since 2026-10-20, no verdict yet). NBA
   rebounds props have more books and sharper pricing than NHL shots, so expect thin nights. Checkpoint 2026-11-16 (3 weeks): the DS reads
   CLV on every flagged gap and the graded Record. Stop rule: mean CLV <= 0 at >= 25 measured gaps, or units <= -8 -> the Sharp pauses
   new picks and logs it in section 8.
   **All markets are ONE test (Matt, 2026-10-25 9:33 PM):** the checkpoint, stop rule and safety pause use every market
   combined (threes joined 2026-10-26). The Record also shows a bucket per market (Rebounds / Points / Assists / 3-pointers made rows under the headline) so Matt can see
   if one does better; a bucket never switches a market off by itself. Dropping or keeping a market is Matt's call (customer fact).
2. **Starting lineups source = Rotowire** (scraped HTML; layout change or block = the chip stops at Injury report clear and the page
   says so). "Confirmed" verified live 2026-10-25 evening: 12 of 14 teams showed confirmed by 7:40 PM (MEM/SAC, 9 PM tip, still expected).
3. **Model (guard only), one per stat:** fitted by the DS 2026-10-25 on 2025-26 box scores, walk-forward (`research/calibrate.py
   reb|pts|ast [grid]`): 18,841 player-games Dec-Apr each, test line = his last-10 average as an x.5 line. Rebounds: disp 1.15, rpm
   half-life 20, log loss 0.6686 vs base 0.6877. Points: disp 1.6, half-life 10, 0.6771 vs 0.6908, bias +0.9 pt -> **offset +0.009**.
   Assists: Poisson (disp 1.0), half-life 10, 0.6660 vs 0.6844. Threes (fit 2026-10-26): disp 1.15, half-life 20, 0.6113 vs 0.6569, bias
   +0.4 pt -> offset 0. Opponent factor exp 1.0, no back-to-back cut for all four. 16-20 variants
   tried per stat. Offsets in `gap_guard.offsets`. Not tested against book lines (no historical Hard Rock prices); refit only with a
   named sample.
4. Name matching: accents, Jr./III and dots are normalized; within the two teams playing only. Unmatched names are listed in
   status.json and skipped, never guessed.
5. The ESPN tip time is used for lock (games often tip ~10 min later): conservative.
6. Keys refill on the 1st (assumed, as NHL). With 4 markets, 6 keys (3,000) over ~225 games = 13.3 credits a game = 3 reads (B, C, D);
   the 11 AM A read is not paid for in a full month. v2.4 (Matt, 2026-11-02): it runs from spare credits until the pool only covers
   B/C/D for the rest of the month. November forecast (pool 2,768 on 11-02, 196 games left): A runs 11-04 to ~11-17, then pauses
   unless keys are added (1 more key covers the rest of November; a full month at 4 reads needs ~3,600 = 8 keys). Matt adds keys
   before they run out.
7. Official NBA injury report PDF not parsed (Rotowire mirrors it). Build only if Rotowire proves unreliable.
8. **Verified live 2026-10-25 7:50 PM (first keyed read, MEM@SAC B):** Hard Rock posts rebounds (8 players, ~+105/-135, hold ~8%);
   1 credit per read; **all 9 other books returned rebounds** (DK, FD, MGM, ESPN Bet, BetRivers, BetOnline 18 outcomes each; novig and
   prophetx ~110 incl. alt lines; Pinnacle only 10 = 5 players); Hard Rock outcome links are real bet-slip deep links
   (`app.hardrock.bet/?deep_link_value=betslip/<id>`). Discord hello delivered. **Pinnacle coverage is the volume limit**: 5 of 8 players
   failed "Pinnacle not on this line". Do not loosen without a sample (DS names it at the first weekly review).

9. **Headshots are ESPN's, not NBA's (2026-11-04).** Runner probe (probe/live_probe.py): cdn.nba.com JSON and nba.com 403,
   stats.nba.com times out, so no free reachable source maps ESPN ids to NBA person ids. ESPN's roster JSON carries an official
   a.espncdn.com photo keyed by the same ESPN id we use. Live box scores use ESPN for the same reason.
10. **DraftKings prices and clauses are hidden on the page by a text filter** (`noDK` in the root `index.html`): the slate still carries DraftKings links/clauses for
   Discord. If the engine's reason wording changes, re-check the page.
11. **Lab's only entry (Pinnacle judge) is 13-16 -2.94u live** (passed its Oct 25-27 discovery). Shown honestly; remove it if the
   Sharp drops the track.
12. **The live feeds are not official APIs.** ESPN's site.api is an undocumented public feed that could change shape or add
   restrictions (it also grades the picks, so a change would show in grading too). The NBA.com backup is untested against the real feed
   (403 to GitHub's servers; field names from its public format, parsed defensively; a surprise = "Live scores unavailable"). If ESPN
   stops answering browsers, the fix is a free relay. ESPN already refuses headless Chrome, so it filters bots; if that ever widens to
   phones, the page says "Live scores unavailable" and the relay; Cloudflare Workers would need Matt to create a free account.
13. Leftovers: branch `probe-box` (one-off ESPN box dump; deleting branches is blocked from the build sandbox, harmless) and
   `data/live.json` (unused since 2026-11-04 11 PM).

