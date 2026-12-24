## 4. Current rules (v2.6, 2026-11-03). Source of truth: `config/rules.json` (`pin_solo`, `watch.pin_judge`)

> **LIVE STATE — v2.6 · 2026-12-24 · replace this block on every rule change, do not annotate**
> Markets: rebounds (over/under), threes OVER only (threes unders pulled 2026-12-24, `pin_solo.suspended_sides`; re-open only with 30+ new threes unders and a Sharp restore; section 8) · Parlays: off
> Rule: pin_solo — Pinnacle moves ≥2 pts between back-to-back reads; Hard Rock quotes same line both reads at or better than Pinnacle's fair price (-200..+200, ≤15 min old, one pick per player/market/night). DraftKings adds a second button when it also passes.
> Reads: A, X360, X240, X180, B, X60, C, X30, D (X135 and X75 dropped 2026-12-24; priority C, B, D, A, then closing reads, then X360/X240/X180, then X60/X30; closing reads have their own reserve of 40 credits a day) · under-avg-skip filter: OFF since 2026-12-08 (`pin_solo.under_avg_skip.active` false; section 8)
> Source of truth: `config/rules.json` beats this file on any rule value conflict.
**LIVE v2.6 (Matt, 2026-11-03 9:46 AM): Hard Rock only makes picks; the other books don't matter; DraftKings adds a button when it
agrees.** Rule: between back-to-back checks, Pinnacle moves 2+ pts on a line; Hard Rock quotes that same line on both checks at a
price at or better than Pinnacle's fair price (-200..+200, B/C/D reads, <= 15 min old, eligible, one pick per player per market a
night, price frozen, graded at the Hard Rock price). If DraftKings passes the same check on the same bet (same line both checks, price
at or better than Pinnacle's fair), the pick also lists DraftKings' price and gets a DraftKings button (`pin_solo.link_books`). Pulled
on injury or if Hard Rock takes the line down. Replay Oct 26-Nov 2: 29 picks (3.6 a night) 23-6 +15.74u 79%, +54% a bet; 20 of the 29
would have had a DraftKings button. Why DraftKings is not a pick book: its own picks Hard Rock did not also make went 29-27 -0.99u.
History below (v2.5 / v2.5b were built 11-03 6:49-9:46 AM, no picks made under them):
**v2.5 (Matt, 2026-11-03 6:49 AM): the other books no longer matter, and a pick can be at Hard Rock OR DraftKings.** For each main
line of a pick book (Hard Rock, DraftKings; that book quotes the same line on both reads), Pinnacle quotes that same line on both reads
and moves >= 2 pts toward a side; the side qualifies at each pick book whose price is at or better than Pinnacle's FAIR price (and
-200..+200, not stale). The pick lists every passing book (`books`), with a tap-to-bet button only for those; headline and GRADED price =
the best passing price (ties: Hard Rock), `book` = that book. Pulled only if EVERY book it was shown at removes the line (or injury). The
Record adds a row per book once a DraftKings pick is graded. **v2.5b (Matt, 2026-11-03 7:40 AM): the two books run INDEPENDENTLY
under the same rule** (supersedes "best passing price"): each book is checked on its own (its main line the same on both back-to-back
checks, Pinnacle the same line, its own price at or better than Pinnacle's fair), and each passing book is ITS OWN pick: own card,
own Discord line, own button, own Record entry graded at its own price; one pick per player per market per BOOK a night; a DraftKings
pick id ends in ":draftkings". If both qualify on the same bet, there are two picks (the Record counts both; per-book rows split them).
Replay Oct 26-Nov 2: Hard Rock 29 23-6 +15.74u 79%; DraftKings 76 45-31 +9.80u 59%; together 105 (13 a night) 68-37 +25.54u 65%. Same bet
at both books 20 bets x 2 = 32-8; DraftKings picks Hard Rock did not also make: 56 29-27 -0.99u (flat). The text below is v2.4 history (others gate now `others_max` null).
Replay Oct 26-Nov 2 (consecutive reads, one pick per player/market): v2.4 23 picks 18-5 +12.34u 78%; HR only without the others gate
29 23-6 +15.74u 79%; **v2.5 (HR or DK, no others gate) 84 picks 52-32 +16.16u 62%, +19% a bet**; DK alone 76 45-31 +9.80u 59%.
CEO flagged to Matt (11-03): dropping the others gate is free; adding DraftKings triples volume but costs hit rate (78% -> 62%).
**Previous live rule (v2.4): Pinnacle moves, the other books move less than 2 pts, and Hard Rock is at or better than Pinnacle's FAIR price** (Matt, 2026-10-28; widened from "alone" < 1 pt at 11:52 AM, after research runs 1-6: Hard Rock's NBA main lines sit ~6% under the market
and Gap + Guard found 0 bets in 3,318 sides). `engine.solo_moves`: between two consecutive reads of a game, on Hard Rock's main line
(Hard Rock quotes that same line on BOTH reads), Pinnacle quotes the same line on both reads and its de-vigged chance moves >= 2 pts
(`min_move` 0.02) toward a side, while the median move toward that side of the other books (same line, both reads, >= 4 books,
hold 0-15%) is < 2 pts (`others_max` 0.02; was < 1 pt in v2.0). **AND (v2.3, Matt 2026-10-29) Hard Rock's price on that side is at or better than Pinnacle's FAIR price** (`min_ev_vs_pin` 0.0: Pinnacle's new de-vigged chance x Hard Rock's payout - 1 >= 0; Pinnacle's own margin is taken out, so this is stricter than v2.2's "2 pts better than Pinnacle's posted price", which only got near fair; e.g. Pinnacle -140 is fair about -120, Hard Rock must be -120 or better). Pick = that side at Hard Rock's price on the later read: B/C/D reads only, read <= 15 min old,
price -200..+200, eligibility as below, one pick per player per market a night, price frozen, graded like before. It is a SIGNAL that now also
has to clear fair price (Run 7: the picks priced under Pinnacle's fair win only if the move keeps running). Pulls: injury status (as below) or Hard Rock removes the line;
no price-based pulls. Discovery Oct 25-27 (research F7): others < 2 pts = 31 bets 22-9 +9.74u (alone 16 11-5, 1-2 pts 15 11-4); engine
replay with one pick per player/market a night = 29 picks 22-7 +11.75u, 26 of them on Oct 26.
Checkpoint 2026-11-25 (~150 bets). Stop rule: units <= -8, or after 75 bets ROI <= 0 -> the Sharp pauses new picks, logs it in section 8.
**Health metric (Sharp, weekly review 2026-11-02):** CLV vs Pinnacle's fair at the last read before tip, on v2.3 picks. Re-judge at 25 measured v2.3 picks (D-read picks have no later read, so they can't be measured). Through 11-01: 2 measured.
**Behind the scenes: Pinnacle as the price judge** (`watch.pin_judge`, `scripts/watch.py`): newest B/C/D read, Hard Rock EV >= +2% vs
Pinnacle's fair on the same line, -200..+200, eligible; first flag per player/market/night; graded; `data/watch/pin_judge/` and the
page's Lab tab only (was Backstage until 2026-11-04), never the Record or Discord. Discovery: 6 bets 5-1 +3.18u. Promotion needs Matt.
Also logged for research (shadow `solo` rows): every Pinnacle 2+ pt move with the other books' move, so "any Pinnacle move" (46 bets
31-15 +10.88u in discovery) can be scored forward without a product change.
**Gap + Guard (v1.x) is OFF** (`gap_guard.active` false); its rows are still computed into the shadow log. Its rules, for history:

ONE rule, copied from NHL v3.3: **Gap + Guard.** Hard Rock's price must beat the other books' middle price by a margin (the gap), and our
model must not disagree (the guard). The model can only veto, never create. All EV% = fair probability x Hard Rock decimal payout - 1, on
unrounded numbers; every threshold is inclusive. Why this and not a model-only rule: NHL's model-only rules failed a pre-registered
season backtest (NHL TEAM.md item 20); a single-player model does not beat a ~7% hold book. The gap is the only angle with a mechanism.

| Area | Rule |
|---|---|
| Markets | Hard Rock `player_rebounds`, `player_points`, `player_assists`, `player_threes`: the main line per player (the two-sided pair closest to even), over and under. Alt lines are never used |
| Step 1: the gap | All of: Hard Rock EV vs the market fair >= **+3.0%**; >= **4 other books** priced the same player, same line, both sides, fresh, hold 0-15%; **market fair = median** of the books' proportionally de-vigged chance (even count: mean of the middle two); **Pinnacle present** with both sides and Pinnacle-fair EV on Hard Rock's price >= 0.0%; Hard Rock price **-200 to +200** |
| Step 2: the guard | final = 0.8 x market fair + 0.2 x (model chance + offset). Passes iff final EV >= **+2.0%**. No model for the player = no pick. Offset frozen (section 7 item 3) |
| Which reads can pick | B (90 min), C (45 min) and D (20 min before tip) reads that carry other books. The morning A read is a baseline only |
| The pick | The first passing read makes the pick and **freezes its price**. That price is shown, sent to Discord and graded: flat 1 unit. Later prices never change it |
| Eligibility | >= 10 games of history (2025-26 + 2026-27 box scores); listed **Out or Doubtful -> never**; **Questionable / Day-to-day / GTD -> no new pick** until he drops off the report or is in a confirmed starting five; missed his team's last game -> waits for confirmed starters (and must start); minutes last 3 games < 60% of his recent average -> no pick (role or restriction changed) |
| Settled chip | **Early** (he or someone in his team's top 7 by recent minutes is Doubtful / Questionable / GTD) -> **Injury report clear** (none of them is; Out and Probable are settled) -> **Starters confirmed** (Rotowire shows both teams' starting fives as confirmed) -> **Locked** at tip |
| Pulls | Later reads only PULL: Hard Rock's price changed and step-1 EV < **+1.5%**; fewer than 4 books; Pinnacle gone or sign flipped; step 2 fails; line removed; player listed Out, Doubtful, Questionable or GTD after the pick, unless he is in a confirmed starting five (every run). Teammate news does not pull by itself: the next read re-prices it. Pulled picks stay on the page and in the Record, graded at the frozen price, counted under "Pulled". **Every pull says what happened and what it means if Matt already bet.** No pulls after tip. Once the D read is done only an injury pull can happen ("Price final") |
| Caps | **None per game or per night (Matt, 2026-10-25: "no limit per game or anything")**: every qualifying leg is shown, ranked by final EV. Only 1 side per player per market (both sides of one line can't both be bets); one player can have a rebounds, a points, an assists and a threes pick |
| Parlays | Off (customer fact) |
| Grading | When ESPN marks the game final. Overtime counts. Did not play = void. Graded at the frozen price, flat 1 unit |
| Odds reads | A 11 AM (or 3h before the first tip), B 90 min, C 45 min, D 20 min before each game. 4 markets = 4 credits a read (`ops.cost_per_read`). Reads a game = allowance / 4, at most 4; priority when credits are short: C, B, D, A. **No daily cap (Matt, 2026-11-03)**: every planned read runs while credits last. **v2.4: the A read runs from spare credits** (`reads.spare`) when the allowance only pays for B/C/D, and only while the pool still covers B/C/D for every game left in the month; then it pauses and the page says so |
| Safety | New picks stop by themselves if the Record reaches **-10 units** (`safety_pause`), with the reason on the page. Never silent |

