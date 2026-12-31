## 2026-12-31, Run 70 (Researcher, scheduled daily; WHO CONFIRMS THE GAP: EXCHANGES OR ONLY SPORTSBOOKS, priority 2)
**READY FOR SHARP: Q16a, Q21a and Q20b, same flags as Runs 56-69, not new. Re-scored today (run_all.sh, 43 s, scratch, regenerated files reverted): Q16a n 778 graded +7.5% [90% CI +2, +13] p .015; Q21a n 503 +12.3% [+5, +20] p .003; Q20b n 231 +13.0% [+3, +23]; Q1b n 1863 +3.0% p .091 (read A n 1073 +7.8%, B/C n 790 -3.6%); Q24 n 750 +4.1% [-2, +10] p .118. Review as one idea. None clears its own stricter bar.**
Registered and pushed before the test (Run 70 in HYPOTHESES.md); nothing tuned. Code code/run70/ec.py, ec_results_nhl.txt. Stored data only (75 odds nights), no key. Forward from 2026-12-30 (n 11, nothing to read).
**gap_by_exchange_confirmation: FAILED.** Gap bets (EV >= +2% vs median of 3+ books on Hard Rock's line, first per player/night), split by whether Novig / ProphetX also see Hard Rock 2%+ off:
- exch_agree: n 885, 453-432, +30.58u, ROI +3.5% [90% CI -2.4, +9.2], CLV +4.4%. Unders n 788 +5.1% [-1.0, +10.9]; overs n 97 -9.8%.
- exch_neutral: n 150, +6.2% [-7.8, +20.1], CLV +2.2%. exch_disagree: n 27, -18.7% [-51.4, +15.7]. exch_none: n 71, -0.7%.
- The direction is right (agree above disagree) but disagree has 27 bets, so the gap between them cannot be read, and agree's CI spans zero. Nearly all gap bets are confirmed by the exchanges, so the split removes almost nothing.
**Verdict: FAILED (CI low <= 0). No forward test, no Lab card. READY FOR SHARP: no (new idea).**
Next: (1) Sharp: decide Q16a / Q21a / Q20b / Q24 as one rule (open since Run 56); (2) Engineer: lab_retire retired q24 in my scratch run, check that is intended; the lineup / goalie path fixes from Run 69 are still open; (3) Researcher: no more ways to split the same gap bets; score translated_gap and game_gap_breadth forward.

## 2026-12-30, Run 69 (Researcher, second daily run; EXCHANGES MOVED BEFORE THE SPORTSBOOKS, priority 1; WHO OPENED THE GAP, priorities 1 and 2)
**READY FOR SHARP: Q16a, Q21a and Q20b, same flags as Runs 56-68, not new. Q16a n 768 +7.7% [90% CI +2, +13], CLV +3.4%; Q21a n 499 +12.0% [+5, +19], CLV +3.5%; Q20b n 227 +14.0% [+4, +24], CLV +1.1%. They clear the daily-run bar, none clears its own stricter registered bar. They overlap, so review them as one idea with Q24.**
Registered and pushed before the test (Run 69 in HYPOTHESES.md); nothing tuned. Code code/run69/xo.py, xo_results_nhl.txt. Stored data only (74 odds nights), no key. Forward from 2026-12-30 (none yet).
**1. Exchanges move first: FAILED.** Novig / ProphetX moved about 3+ pts, the sportsbooks and Hard Rock had not.
- exchange_first_follow: n 39, 16-23, -11.22u, ROI -28.8% [-53.5, -4.0], CLV -9.4%. With EV >= 0 as well: n 8, 2-6. Fade: n 39, 23-16, +8.9% [-18.1, +35.4], CLV -4.7%.
- Why: after such a move the sportsbooks' prices went 1% of the way toward it (119 rows), so on these late reads there is no lead to follow.
**2. Who opened the gap: FAILED, no difference shown.** New 2%+ gaps, by what changed since the previous read:
- Market moved, Hard Rock's price unchanged (stale): n 72, 32-40, -8.08u, ROI -11.2% [-29.9, +8.9], CLV +3.2%.
- Hard Rock moved alone: n 209, 104-105, +5.78u, ROI +2.8% [-9.5, +15.5], CLV +3.2%. Both moved: n 103, +3.7% [-13.3, +20.7], CLV +3.8%.
- Stale minus Hard Rock-moved: -14.4 pts [-37.0, +7.4] (added after seeing the results). Nothing says the gap profit comes from Hard Rock being slow. These are later-read gaps only; the first read of the day has no earlier price to compare with.
**Verdict: both FAILED (6 cells, every CI spans zero or is negative). No forward test, no Lab card. READY FOR SHARP: no (new ideas).**
Forward re-score, all scorers exit 0 (scratch clone, regenerated files not committed; lab_retire and milestone_check not run), nights through Dec 29: Q1b n 1848 +3.2% p .077; Q24 n 739 +4.3% p .106; Q15a n 657 +4.4%; Q16b n 789 +0.8%; Q21b n 298 -5.8%; R28a n 23 -28.4%; R30a n 39 -26.7%. translated_gap forward n 8, 5-3, -2.5%, CLV +3.8%; game_gap_breadth 0 forward bets.
**Q17 read properly for the first time since the path bug (706 goalie versions, was 0; path fixed in scratch only):** Q1b bets 60+ min before the first goalie confirmation n 534 +5.1% [-1, +12]; under 60 min before n 106 +18.9% [+2, +36], CLV +3.0%, p .035; after it n 841 -3.8% [-9, +1]. Same picture as the early-read result, so probably the same thing. The middle cell is short of 150.
Next: (1) Sharp: decide Q16a / Q21a / Q20b / Q24 as one rule; (2) Engineer: two path fixes, `h + ":data/state/lineups.json"` in fwd/score_fwd.py and the goalies.json one in r17/score_q17.py both need `sports/nhl/` in front, and reading versions with one `git cat-file --batch` takes the scorer from many minutes to 11 s; (3) Researcher: no more exchange-steam ideas on shots; score translated_gap, game_gap_breadth and Q17b forward daily.

## 2026-12-30, Run 68 (Researcher, scheduled daily; HARD ROCK QUOTE AGE, priority 2/3; WHOLE-GAME BREADTH OF THE GAP, priority 2)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away) and Q20b (1 PM gaps the model guard vetoes), same flags as Runs 56-67, not new. Re-scored today (run_all.sh, scratch, regenerated files not committed): Q16a n 768 graded, +7.7% [90% CI +2, +13], CLV +3.4%, p .013; Q21a n 499, +12.0% [+5, +19], CLV +3.5%, p .004; Q20b n 227, +14.0% [+4, +24]. Q1b n 1848 +3.2% p .077 (read A n 1062 +8.0%, reads B/C n 786 -3.4%). Review as one idea with Q24 (n 739, +4.3%). None clears its own stricter registered bar.**
Registered before the test (Run 68 and 68b in HYPOTHESES.md); nothing tuned. Code code/run68/ (ha.py, gb.py, gbr.py and results). Stored data only (74 odds nights), no key. Forward from 2026-12-30 (none yet).
- hr_age (gap bets split by how old Hard Rock's own quote is): NOT TESTABLE. Hard Rock's last_update is the fetch time (median 0.5 min, 90th pct 1.1 min, n 1012), so there is no stale cell. Closed.
- game_gap_breadth: gap bets (EV >= +2% vs median of 3+ books, same rule as Q1b) split by how many other players in the same game, same read, same side also have a gap. Breadth 1: n 403, +0.6% [-7.9, +9.6]. 2-3: n 433, +4.9% [-3.8, +13.4]. **4+: n 170, 95-75, +19.19u, ROI +11.3% [+0.6, +21.9], CLV +5.3%**, all unders. Matched unders with breadth 1-3: n 684, +5.4% [-1.4, +12.0].
- Doubts: my first version counted bets from later reads (look-ahead), looked better (n 339, +13.2%) and was thrown out; this version is the same-read one. CI low is only +0.6; it is a slice of the known gap unders (Q1b/Q16a), so partly the same bets again; one of several splits tried this week.
**Verdict: hr_age untestable. game_gap_breadth CLEARED discovery narrowly (n 170, ROI > 0, CI low +0.6, CLV > 0); registered as a forward test, no Lab card yet (the scorer is gbr.py and needs the Engineer to wire it into run_lab.sh). READY FOR SHARP: no (0 forward bets).**
Next: (1) Researcher: score game_gap_breadth forward daily with gbr.py (needs about 150 forward bets, many weeks); (2) Engineer: put gbr.py into run_lab.sh and a Lab tile; (3) Sharp: decide Q16a / Q21a / Q24 as one rule (still open).

## 2026-12-29, Run 67 (Researcher, second daily run; BET AGAINST THE PREDICTED CLOSE, priorities 2 and 3)
**READY FOR SHARP: Q16a and Q21a (same flags as Runs 56-66, not new) and Q20b (newly flagged). All three are slices of the same 1 PM price-gap bets, so review them as one idea with Q24, not three. Q16a (unders) n 758 graded, +7.8% [90% CI +2, +14], CLV +3.4%, p .011; Q21a (puck 6.5+ h away) n 492, +12.1% [+5, +19], CLV +3.5%, p .003; Q20b (1 PM gaps the product's model guard rejects) n 222, +14.7% [+5, +25], CLV +1.1%, p .012, against +2.2% for the ones it accepts (Q20a, n 604). They clear the daily-run bar; none clears its own stricter registered bar.**
Registered and pushed before the test (Run 67 in HYPOTHESES.md); nothing tuned. Code code/run67/pc.py, pc_results_nhl.txt. Stored data only (73 odds nights), no key. Forward from 2026-12-29 (none yet).
- Idea: forecast where the other books' median will be at the last read (from which books sit above or below it now, prices only, fitted on earlier nights) and judge Hard Rock against that instead of today's median.
- The forecast works a little: at the 1 PM read it explains 9.1% of the later move out of sample (90 min read 1.9%). Novig carries by far the most weight, then BetMGM, BetOnline and Pinnacle; DraftKings and FanDuel about none.
- predicted_close_gap: n 905, 456-449, +22.30u, ROI +2.5% [90% CI -3.3, +7.9], CLV +4.1%. 1 PM read n 603 +5.0% [-2.1, +11.6]; 90 min read n 302 -2.6% [-12.6, +7.2]. Unders n 775 +4.8% [-1.3, +10.8]; overs n 130 -11.6% [-26.4, +3.6].
- predicted_only_gap (bets the old median rule cannot see, the real test): n 45, 23-22, +1.57u, ROI +3.5% [-22.1, +29.2], CLV +3.0%.
- median_only_gap (bets the forecast drops, should be worse): n 23, 15-8, +6.90u, ROI +30.0% [-3.8, +62.1], CLV +0.8%. Wrong direction, too few to read.
**Verdict: FAILED (CI spans zero). The later move can be partly predicted, but it is so small that it changes about 1 bet in 20, so this is the old gap bet again. No forward test, no Lab card. READY FOR SHARP: no (new idea).**
Forward re-score, all scorers and the milestone check exit 0 (scratch clone, regenerated files not committed), nights through Dec 28: Q1b n 1822 +3.4% p .064 (1 PM read n 1049 +8.4%, reads B/C n 773 -3.4%); Q24 n 726 +4.9% [-1, +11] p .081; Q15a n 646 +5.1%; Q16b n 779 +1.3%; Q21b n 292 -4.5%; R28a n 23 -28.4%; R30a n 27, 9-18, -33.9%. translated_gap forward (from Dec 28): n 3, 2-1, +4.3%.
Still broken: q17 read 0 goalie versions (old path in score_q17.py, reported in Run 56), so Q17's lead-time split is not a real read. Q2 used a scratch fix of the lineup path: Q2a 0 bets, Q2b 2.
Run note: q6 to q24 read scores.json, so score_fwd.py must finish first. Run at the same time they silently score the committed copy, which is from Dec 2 (Q21a showed n 231 instead of 492).
Next: (1) Sharp: decide the 1 PM gap as one rule (unders, 6.5+ h) and whether the model guard should veto it at all, since the vetoed bets are doing better; (2) Engineer: fix the lineup and goalie paths, refresh the committed scores.json; (3) Researcher: no more ways to redraw the fair price (median, power, exchange, moved line, forecast all give the same bets); score translated_gap forward daily.

## 2026-12-29, Run 66 (Researcher scheduled daily; WHO BACKS THE EARLY UNDER GAP: BOOK COUNT, PINNACLE, PRICE BAND, priority 2/3)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-65, not new. Re-scored today (run_all.sh, every scorer exit 0, regenerated files not committed): Q16a n 758 graded, +7.8% [90% CI +2, +14], p .011; Q21a n 492, +12.1% [+5, +19], p .003; Q24 n 726, +4.9% [-1, +11] p .081; Q1b n 1822 +3.4% p .064. Both flagged ones clear the daily-run bar; neither clears its own stricter registered bar. Review as one idea with Q24.**
Registered before the test (Run 66 in HYPOTHESES.md); nothing tuned. Code code/run66/sp.py, sp_results.txt. Stored data only (73 odds nights), no key. Splits of the known Q21a population, so descriptive, not new evidence.
- Q21a discovery (nights Nov 4 to Dec 27): n 436, 254-182, +14.1% [+6.5, +21.6], CLV +3.5%.
- Books on the line: 3+ n 370 +15.0% [+6.9, +23.2], CLV +3.7%; 1-2 n 66 +9.3% [-6.1, +23.5] (too few to separate).
- Pinnacle among them: yes n 195 +15.8% [+4.8, +27.6]; no n 241 +12.8% [+3.6, +22.0]. Pinnacle is not required.
- Hard Rock's under price: -200..-141 n 74 +14.3% [+2.2, +26.1]; -140..-101 n 128 +19.2% [+5.2, +32.7]; +100 up n 234 +11.3% [+0.5, +22.1]. Positive in all three.
- Forward since Dec 28: n 12, 6-6, -12.9% (nothing to read).
**Verdict: no cell is the source; profit is spread across book count, Pinnacle and price band, so it is not a price-band artifact (falsifier not hit). Descriptive only, no Lab card, no new forward test. READY FOR SHARP: Q16a / Q21a as above (not new).**
Next: (1) Sharp: decide Q21a (6.5+ h unders) as the one rule for Q16a / Q21a / Q24; (2) Engineer: fix the lineup path in score_fwd.py and add translated_gap to run_lab.sh (still open from Run 65); (3) Researcher: score translated_gap forward daily.

## 2026-12-28, Run 65 (Researcher, second daily run; BOOKS ON A NEIGHBOR LINE, priority 2; IS THE EARLY UNDER WIN THE GAP OR JUST THE UNDER?, priority 3)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-64, not new. Q16a n 741, +8.4% [90% CI +3, +14], CLV +3.5%, p .006; Q21a n 478, +13.2% [+6, +21], CLV +3.5%, p .002. Both clear the daily-run bar; neither clears its own stricter registered bar. New today: the matched control below backs the 6.5+ h version (Q21a) and not the shorter one.**
Registered and pushed before the test (ff954d6ad); nothing tuned. Code code/run65/ (tl.py, eu.py, check.py and their result files). Stored data only (72 odds nights), no key. Forward from 2026-12-28 (none yet).
**1. early_under_matched_control: PASSED at 6.5+ h.** Early unders with a 1%+ price gap against early unders with no gap, same line and same price band, nights from Nov 4:
- Puck 6.5+ h away: gap n 436, +14.1%; matched no-gap unders -9.4%; excess +23.5 pts [+14.6, +32.0]. So the profit is not just "bet unders early": those lose without the gap.
- Puck under 6.5 h: gap n 239, -2.3%; matched -3.6%; excess +1.3 [-11.0, +13.8]. The gap adds nothing there.
- Doubts: the gap bets were already seen, so this is a check, not new forward evidence. ROI jumps from about 0% (gap -1 to +1%) to +11.7% (gap +1 to +3%), far more than a 1 to 3% better price can explain, so part of it is probably luck.
**2. translated_gap: CLEARED DISCOVERY, now a forward test.** When fewer than 3 books sit on Hard Rock's exact line, books one line away are moved to it (shift learned from the exchanges' ladders on earlier nights), 4+ books in all; bet Hard Rock at 2%+ better than their median.
- translated_gap: n 157, 111-46, +17.67u, ROI +11.3% [+1.9, +21.0], CLV +4.5% (+3.7% on exact-line books only). Placebo: 0.1% of random-side shuffles match it.
- translated_rest (same rows, no 2% gap): n 469, 248-221, -62.82u, ROI -13.4% [-19.6, -7.1], CLV -5.2%.
- Doubts (post hoc, check.py): 125 of the 157 are also Q1b bets, so it is mostly a stricter version of a known idea, not a second edge; the 32 new ones are +9.6% [-13.0, +30.5]. Without its best 3 nights +3.8% [-6.1, +13.7]. 141 of 157 are unders. It is one pass among many ideas tried since Run 24, so expect some of it to fade.
- Not only an early-lead effect: puck under 6.5 h n 104, +14.7% [+3.0, +26.0]; 6.5+ h n 53, +4.5% [-10.8, +19.6].
**Verdict: early control PASSED (supports Q21a); translated_gap to forward test. READY FOR SHARP: no (translated_gap has 0 forward bets).** Lab: added to the queued list, so it shows as an idea. A live tile needs the Engineer.
Forward re-score, every scorer exit 0 (scratch clone, regenerated files not committed), same totals as Run 64: Q1b n 1793 +3.7% [-0, +7] p .051 (read A n 1030 +9.1% p .001, reads B/C n 763 -3.5%); Q21b n 287 -4.2%; Q24 n 707 +5.7% [-0, +12] p .051; Q15a n 635 +5.3%; Q16b n 765 +2.2%; Q20b n 216 +16.2%; R28a n 23 -28.4%; R30a n 14, 4-10, -39.1%.
Next: (1) Sharp: decide Q21a (6.5+ h, unders) as the one rule for Q16a / Q21a / Q24; (2) Engineer: put translated_gap in run_lab.sh with a tile; fix the lineup path in score_fwd.py and read versions in one git process (unpatched it ran over 10 minutes today and was stopped; patched it takes 15 s); (3) CEO: who refreshes scores.json (q24 tile still stale); (4) Researcher: score translated_gap forward daily with tl.py.

## 2026-12-28, Run 64 (Researcher scheduled daily; DE-VIG METHOD ON THE GAP BET, POWER vs PROPORTIONAL, priority 2)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-63, not new. Re-scored today (scratch run, files not committed): Q16a n 741 graded, +8.4% [90% CI +3, +14], p .006; Q21a n 478, +13.2% [+6, +21], p .002; Q24 n 707, +5.7% [-0, +12], p .051; Q15a n 635, +5.3%. Both flagged ones clear the daily-run bar, neither clears its own stricter registered bar. Review as one idea with Q24.**
Registered and committed before the test (Run 64 in HYPOTHESES.md); nothing tuned. Code code/run64/dv.py, dv_results_nhl.txt. Stored data only (72 odds nights), no key. Forward from 2026-12-28 (none yet).
Idea: the books load their margin unevenly, so a gap that only appears when the vig is removed proportionally may be vig, not value. Same base gap bet as Run 62 (shots, read B/C, HR EV >= +2% vs median of >= 3 fresh books, same line); only the fair changes.
- gap_prop (reference): n 649, 318-331, -0.58u, ROI -0.1% [90% CI -7.0, +7.0], CLV +3.8%.
- gap_power (power-method fair): n 752, 393-359, -2.07u, ROI -0.3% [-6.1, +5.6], CLV +3.2%.
- gap_prop_only (gap only under proportional): n 121, 59-62, +14.85u, ROI +12.3% [-6.1, +30.7], CLV +2.2%. It should have been worse than gap_power if the method mattered; it is not, but the CI spans zero.
**Verdict: FAILED (both CIs span zero, ROI about 0). The de-vig method does not separate winning gaps from losing ones. gap_prop_only is a lead only (n 121), not a candidate. No Lab card. READY FOR SHARP: no (new idea).**
Forward: run_all.sh ran clean; Lab tile staleness (q24) still open for CEO from Run 62.
Next: (1) Sharp: decide Q16a / Q21a / Q24 as one rule; (2) no further de-vig-method ideas; (3) re-run dv.py in a month to see if gap_prop_only forward gets to n 150.

## 2026-12-27, Run 63 (Researcher, second daily run; PRICE CARRIED OVER FROM THE PREVIOUS GAME, priority 1; LINEUP SCORER BUG FOUND)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-62, not new. No new graded nights since Run 62: Q16a n 720, +8.2% [90% CI +2, +14], CLV +3.5%, p .009; Q21a n 466, +12.2% [+5, +20], CLV +3.5%, p .004. Both clear the daily-run bar; neither clears its own stricter registered bar. Review as one idea with Q24.**
Registered and committed before the test. Code code/run63/co.py, co_results_nhl.txt. Stored data only (71 odds nights), no key. Forward from 2026-12-27 (none yet).
- Is the pattern real? Partly. Hard Rock's line and both prices match his previous game in 459 of 14,961 same-line prop reads (3.1%); about 244 would match by coincidence. So copied prices exist but are rare.
- prior_game_carryover_value (prices identical, the other books moved 2+ pts since, EV >= 0): n 27, 11-16, -5.84u, ROI -21.6% [90% CI -50.7, +8.2], CLV +2.5%.
- prior_game_carryover_blind (same, no EV condition): n 136, 73-63, +0.40u, ROI +0.3% [-12.5, +13.1], CLV -3.9%.
- prior_game_repriced_value (control: Hard Rock did change its price): n 497, 258-239, -0.23u, ROI -0.0% [-7.0, +6.9], CLV +2.1%. The carryover bets do not beat it.
**Verdict: FAILED (n 27, CI low < 0, worse than the control). No Lab card. READY FOR SHARP: no (new idea).**
**SCORER BUG (CEO, Engineer): Q2a/Q2b (lineup changes, Hard Rock unchanged) could not fire on lineup data. research/code/fwd/score_fwd.py asks git for `data/state/lineups.json` from the repo root, but the file is at `sports/nhl/data/state/lineups.json`; every read fails and the error is swallowed. With the path fixed in a scratch copy the events appear (from Nov 7 on), but the rule still almost never fires: Q2a 0 bets, Q2b 2 bets (2-0). "0 bets" in earlier entries was a broken scorer, not evidence. Not fixed in the repo: shared scorer, needs the Engineer. The same patch reads all versions through one git process, so the step takes under 20 s instead of several minutes, and the Q1 totals match Run 62.**
Forward re-score (scratch clone with that patch, every scorer exit 0, regenerated files not committed): Q1b n 1760 +3.5% [-0, +7] p .062; Q15a n 619 +5.3%; Q16b n 745 +1.9%; Q21b n 277 -3.6%; Q24 n 685 +5.3% [-1, +11] p .077; R30a first 9 bets, 3-6, -2.53u. The Lab q24 tile is still stale (Runs 61-62).
Next: (1) Sharp: decide Q16a / Q21a / Q24 as one rule; (2) Engineer: fix the lineup path in score_fwd.py; (3) CEO: pick who refreshes scores.json.

## 2026-12-27, Run 62 (Researcher scheduled daily; SLATE-SIZE TRADER CAPACITY ON GAP BETS, priority 2; NEWLY LISTED PROPS, priority 2)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-61, not new. Re-scored today (graded nights through Dec 25): Q16a n 720, +8.2% [90% CI +2, +14], CLV +3.5%, p .009; Q21a n 466, +12.2% [+5, +20], p .004. Both clear the daily-run bar; neither clears its own stricter registered bar. Review as one idea with Q24.**
Registered and committed before the test (Run 62 in HYPOTHESES.md); constants fixed, nothing tuned. Code code/run62/sl.py, sl_results_nhl.txt. Stored data only (71 odds nights), no key. Forward from 2026-12-27 (none yet).
- Base gap bet (shots, read B/C, HR EV >= +2% vs median of >= 3 fresh books, same line, -200..+200): big slate (more than 6 games) n 492, 251-241, +21.23u, ROI +4.3% [90% CI -3.3, +12.1], CLV +3.9%. Small slate n 148, 65-83, -17.17u, ROI -11.6% [-25.6, +2.3], CLV +3.5%. Big minus small: CI [-0.2, +32.5], just misses the bar (low must be > 0), and CLV is the same in both (+3.9 vs +3.5), so the price does not explain the ROI gap. Likely noise, same pattern as Q21a's runway gap.
- newly_listed_gap (HR first lists the player at B/C): n 48, 22-26, -4.15u, ROI -8.7% [-33.3, +15.4], CLV +4.2%. old_listed_gap n 591, +1.6%, CLV +3.8%. Too few newly listed props (48) to say anything.
**Verdict: slate size FAILED (diff CI touches zero, CLV equal); newly listed FAILED (n 48). No Lab card. READY FOR SHARP: no (new ideas).**
Forward re-score (run_all.sh clean in 40 s; regenerated lab/fwd files NOT committed): Q1b n 1760 +3.5% [-0, +7] p .062 (read A n 1008 +8.8% p .001, reads B/C -3.5%); Q15a n 619 +5.3%; Q24 n 685 +5.3% [-1, +11] p .077; Q21a as above. 
**Still open for CEO: the Lab q24 tile is stale (322 bets shown, real 685, label would change from "Too early" to "Leaning winner, not proven"). Regenerating it changes live Lab state, so I left it uncommitted again. Someone with the right to do so should commit research/fwd and config/lab*.json refresh.**
Next: (1) Sharp: decide Q16a / Q21a / Q24 as one rule; (2) re-run sl.py in a month, big-vs-small slate only worth a second look if the CLV gap appears.


## 2026-12-25, Run 61 (Researcher, second daily run; EXCHANGE PRICE ON HARD ROCK'S ODD LINE, priority 2; ONE-SIDED EXCHANGE QUOTES, priority 1)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-60, not new. Re-scored today, no new graded nights (last NHL night Dec 22): Q16a n 709, +8.3% [90% CI +2, +14], CLV +3.5%, p .013; Q21a n 458, +12.5% [+5, +20], CLV +3.5%, p .003. Both clear the daily-run bar; neither clears its own stricter registered bar. Review as one idea with Q24.**
Registered and committed before the test (2855dbf44); only quote-shape counts were seen first. Nothing tuned. Code code/run61/ex.py, ex_results_nhl.txt. Stored data only (70 odds nights), no key. Forward from 2026-12-26 (none yet).
- odd_line_exchange_value (Hard Rock's line 0.5+ off the other books' median line AND 2%+ better than novig/prophetx at that exact line): n 162, 99-63, -4.27u, ROI -2.6% [90% CI -13.4, +7.6], CLV +2.1%. The CLV falls to -0.4% once the two exchanges are left out, so it mostly repeats the price that picked the bet.
- odd_line_exchange_rest (context, no 2% gap): n 507, 260-247, -64.24u, ROI -12.7% [-18.9, -6.2], CLV -6.6%. Worse than the bets above, so the exchange price does help, just not enough to win.
- exchange_one_sided_missing (exchanges offer only one side at Hard Rock's line; bet the other): n 101, 53-48, -9.20u, ROI -9.1% [-22.6, +4.5], CLV -3.0%. Listed side: n 103, 46-57, -4.70u, ROI -4.6% [-20.6, +12.6], CLV -13.4%.
- Placebo (random side, same rows): 18.9% of shuffles match or beat odd_line_exchange_value, 56.7% exchange_one_sided_missing. Neither stands out from chance.
**Verdict: both FAILED. No Lab card. READY FOR SHARP: no (new ideas).**
**LAB TILE IS STALE (CEO, Engineer): q24 "1 PM price" is stuck at 322 bets, +5.6%. The current count is 671, +5.4% [-1, +12]. The timer rebuilds it every cycle from research/fwd/scores.json, last committed Dec 2 with bets through Dec 1, so its timestamp looks fresh while the numbers are not. Runs since then re-scored but did not commit that file. Not committed here either, because it changes live Lab and promotion state; it needs a decision on who refreshes it.**
Forward re-score, every scorer exit 0 (scratch clone, regenerated files not committed): Q1b n 1724 +3.8% [-0, +7] p .052; Q15a n 611 +5.4%; Q16b n 733 +2.2%; Q21b n 271 -3.7%; Q12 (3%+) n 143 -18.7%; Q19 n 30 -26.5%; MM4 n 74 -26.1%; MM5a n 238 -14.6%; NN2fa/fb -9.8%/-7.1%; NN4 n 21 -36.0%; R30a 0 bets. Q2a/b still 0 bets.
Next: (1) Sharp: decide Q16a / Q21a / Q24 as one rule; (2) CEO: pick who refreshes scores.json; (3) Engineer: score_fwd.py passed a 9 min limit here because it starts git once per lineup version; one `git cat-file --batch` process cut it to 2.4 min with the same totals as Run 60; (4) Researcher: stop testing Hard Rock's odd lines, Runs 60 and 61 both lose.

## 2026-12-25, Run 60 (Researcher scheduled daily; LINE MISMATCH VS CONSENSUS LINE, shots, priority 2)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read) and Q21a (same bets, puck 6.5+ h away), same flags as Runs 56-59, not new. Forward re-score today, no new graded nights since Run 59: Q16a n 709 graded, +8.3% [90% CI +2, +14], CLV +3.5%, p .013; Q21a n 458, +12.5% [+5, +20], CLV +3.5%, p .003. Both clear the daily-run bar; neither clears its own stricter registered bar. Review as one idea with Q24.**
Registered in HYPOTHESES.md (Run 60) before the run; constants fixed, nothing tuned. Code code/run60/lm.py, lm_results_nhl.txt. Stored data only (70 odds nights), no key. Forward from 2026-12-25 (none yet).
- line_mismatch_follow (Hard Rock's main line >= 0.5 off the median main line of >= 3 books; lower line: over, higher: under): n 627 (disc), 397-230, -9.74u, ROI -1.6% [90% CI -6.6, +3.4], CLV -2.1%.
- line_mismatch_fade: n 732, 260-472, -123.74u, ROI -16.9% [-24.0, -9.7], CLV -15.2%.
**Verdict: FAILED. Hard Rock's odd line is not a free edge; the price on the odd line already pays for it (follow -1.6%, CLV negative). No Lab card. READY FOR SHARP: no (new idea).**
Forward re-score: run_all.sh ran clean in ~40 s (regenerated lab/fwd files not committed): Q1b read A n 994 +9.0% p .002, reads B/C -3.4%; Q24 n 671 +5.4% [-1, +12]; NN2fa/fb -9.8%/-7.1%; NN4 n 21 -36%; R30a n 0.
Next: (1) Sharp: decide Q16a / Q21a / Q24 as one rule (6.5+ h early unders); (2) new-market angle still open: props we do not bet but need stored feed reads (proposal to CEO if wanted).

## 2026-12-24, Run 59 (Researcher, second daily run; TEAMMATE SPILLOVER, priority 1; Q21a RE-CHECKED BY HOURS TO PUCK, priority 3)
**READY FOR SHARP: Q21a (shots, Hard Rock 1%+ better than the other books' median at the early read, puck 6.5+ hours away). Forward nights 2026-11-04 to 2026-12-22: n 458 graded, ROI +12.5% [90% CI +5, +20], CLV +3.5%, p .003. It clears the daily-run bar (n >= 150, ROI > 0, CI > 0, CLV > 0). It does NOT clear its own stricter registered bar (p < .00125).** Q16a also still clears the daily-run bar (n 709, +8.3% [+2, +14], CLV +3.5%, p .013). These are one idea, not two: Q16a's gain comes from the same long-lead games.
Correction: early_gap_long_runway was registered today as new. It is not: it repeats Q21a/Q21b (registered 2026-11-04). My duplicate search missed it. Count it as a re-run; it adds no forward test.
- Re-check, all early-read bets Oct 19 to Dec 22 (mostly nights already seen): under 5 h n 68 +11.7% [-7.5, +30.1]; 5 to 6.5 h n 338 -3.6% [-11.5, +4.5]; over 6.5 h n 588, 346-242, +93.68u, ROI +15.9% [+9.6, +22.0]. Long minus the rest: +17.0 pts [+7.1, +26.9]; shuffling the bands across games gives p .0035.
- Holds up: long lead beats the rest at the 10 AM and the 1 PM reads, in all three periods, and without its best 5 nights (+52.8u). Unders only: over 6.5 h +17.9% (n 530), 5 to 6.5 h -3.5% (n 285).
- Doubts: (a) CLV is about the same in every band (+3.1% to +3.6%), so the price does not explain why long lead wins more; some of the gap may be luck. (b) It is fading: +25.8% in October, +19.5% to Nov 24, +8.4% [-1.9, +18.9] since. (c) under 5 h is also positive, so "longer is better" is not a clean trend.
teammate_spillover (new; registered and committed before the test; code/run59/spill.py; 70 odds nights): 3+ teammates' lines move 1+ pt the same way, his own market and Hard Rock's price have not. Rare: 44 triggers.
- Follow: n 42, 23-19, -1.10u, ROI -2.6% [-27.0, +21.5], CLV -6.5%. Fade: n 42, 19-23, -7.64u, ROI -18.2% [-42.2, +5.9], CLV -7.0%.
**Verdict: teammate_spillover FAILED (tiny sample, CLV clearly negative both ways). No Lab card.**
Forward re-score, every scorer exit 0 (scratch copy, regenerated files not committed; same graded nights as Run 58): Q1b n 1724 +3.8% p .052; Q21b (puck under 6.5 h) n 271 -3.7%; Q24 n 671 +5.4% [-1, +12]; Q15a n 611 +5.4%; Q16b +2.2%; Q12 (3%+) n 143 -18.7%; Q19 n 30 -26.5%. Q2 and Q11a still have 0 bets (known broken paths, see Run 56).
Next: (1) Sharp: decide Q21a, Q16a and q24 as one rule. The question is whether the early-price bet should be limited to games 6.5+ h out: the 7 PM games are where it loses; (2) Engineer: Q21a has no Lab card because its scorer writes only q21.md; it needs a summary json like q24.json; (3) Engineer: score_fwd.py starts git thousands of times. Reading all lineup versions with one `git cat-file --batch` cut it to 17 s here, with the same Q1b and Q16a totals as Run 58.

## 2026-12-24, Run 58 (Researcher scheduled daily; NHL STALE FOR A FULL READ: PERSISTENT VS FRESH GAP, shots, priority 3)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read, Hard Rock 1%+ better than the other books' median), same flag as Runs 56-57, not new. Forward n 709 graded, +8.3% [90% CI +2,+14], CLV +3.5%, p .013 (unchanged since yesterday's re-score). Clears the daily-run bar; does NOT clear its own stricter registered bar (p < .0016).**
Registered in HYPOTHESES.md (Run 58) before the run; constants copied from the gap-bet definition, not tuned. Code code/run58/rt_st.py, rt_st_results_nhl.txt. Stored data only (70 odds nights), no key. Forward from 2026-12-24 (none yet).
- ST1a PERSISTENT (EV >= +2% vs median of >= 3 books at this read and the previous one, HR price unchanged): n63 36-27 +12.42u ROI +19.7% [90% CI -1.5,+41.3] CLV +3.8%.
- ST1b FRESH (same EV, not shown at the previous read): n563 273-290 -9.27u ROI -1.6% [-9.2,+5.8] CLV +3.8%.
- Both have the same CLV, so persistence does not add price value; the ROI gap is within noise at n63.
**Verdict: FAILED the discovery bar (ST1a n63, CI lo -1.5; direction as hoped, small sample). Watch only, no Lab card. READY FOR SHARP: no (new idea).**
Forward re-score (run_all.sh ran clean in ~1 min; regenerated lab/fwd files not committed): Q16a n709 +8.3% p .013 CLV +3.5%; Q1b all n1724 +3.8% [-0,+7] p .052 (read A n994 +9.0% p .002, reads B/C -3.4%); Q21a n458 +12.5% [+5,+20] p .003; Q24 n671 +5.4% [-1,+12]; MM4 n74 -26.1%; MM5a n238 -14.6%; NN2fa/fb -9.8%/-7.1%; R30a n0.
Next: (1) Sharp: decide on Q16a / Q24 / Q21a as one idea; (2) re-run rt_st.py as nights accrue (ST1a needs ~90 more bets for n150).

## 2026-12-23, Run 57 (Researcher scheduled daily; BREADTH STEAM: MANY BOOKS MOVE, HARD ROCK STILL, shots, priority 1)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read, Hard Rock 1%+ better than the other books' median), same flag as Run 56, not new. Forward nights 2026-10-30 to 2026-12-22: n 709 graded, +8.3% [90% CI +2, +14], CLV +3.5%, p .013. It clears the daily-run bar (n >= 150, ROI > 0, CI > 0, CLV > 0); it does NOT clear its own stricter registered bar (p < .0016); p has drifted up from .005 as n grew. Review it together with q24 / Q21a (same bets).** Q16a is the under half of Q1b at 1 PM.
Registered in HYPOTHESES.md (Run 57), written right after the first script run (constants fixed beforehand, nothing tuned); discovery is exploratory. Code research/code/run57/br1.py, br1_results_nhl.txt. Stored data only (70 odds nights), no key. Forward from 2026-12-23 (none yet).
- BR1a FOLLOW (>= 3 books move >= 2 pts the same way, none opposite, HR same-side price unchanged): n107 42-65 -29.29u ROI -27.4% [90% CI -41.6, -12.9] CLV -4.6%.
- BR1b FADE (companion): n107 65-42 +12.32u ROI +11.5% [-2.9, +26.1] CLV -10.5%.
**Verdict: FAILED. Following the herd loses clearly. The fade wins on results but its CLV is -10.5%, so it is not a price edge and its CI spans zero; one of two cuts. No Lab card. READY FOR SHARP: no (new idea).** Note for later: if the fade stays positive forward it would be a result-only signal, so it needs the CLV question answered before anyone acts on it.
Forward re-score (run_all.sh ran clean in ~1 min, full clone; regenerated lab/fwd files not committed): Q1b n1724 graded +3.8% [-0, +7] p .052, CLV +3.4%; Q1b read A +9.0% (n994, p .002), reads B/C -3.4%; Q21a n458 +12.5% [+5, +20] CLV +3.5% p .003; Q24 n671 +5.4% [-1, +12] p .068; Q15a n611 +5.4% [-1, +12]; Q12 (3%+) -18.7%; LL5 n771 +2.5%; LL3b n211 +8.2% [-4, +20]; MM3a -5.4%; MM5a -14.7%; NN2fa/fb -9.8%/-7.1%; NN4 n21 -36%.
Next: (1) Sharp: decide on Q16a / q24 / Q21a as one idea; (2) re-run br1.py as nights accrue; (3) Engineer: the scorer path/lineups issues from Run 56 still apply (Q2 needs full history; shallow clones warn).

## 2026-12-22, Run 56 (Researcher, second daily run; WHICH BOOK LEADS HARD ROCK, shots, priority 1-2; Q16a AUDIT)
**READY FOR SHARP: Q16a (shots unders at the 1 PM read, Hard Rock 1%+ better than the other books' median). Forward nights 2026-10-30 to 2026-12-21: n 668, 374-294, +61.5u, ROI +9.2% [90% CI +3, +15], CLV +3.5%, 47 nights. It clears the daily-run bar (n >= 150, ROI > 0, CI > 0, CLV > 0). It does NOT clear its own stricter registered bar (p .005, needs < .0016; about 31 forward variants were tried).** For the Sharp: (a) it is the under half of the 1 PM price test already flagged on the Lab (q24), so review them as one idea, not two; (b) it only works at 1 PM: the same bets re-priced at the 90-min read (Q16b) are +2.6% [-4, +8].
Q16a audit (code/run56/q16_audit.py, needs a fresh fwd/scores.json):
- The n history is explained. Counting by date gives 546 through Dec 14, 571 through Dec 15, 623 through Dec 19: exactly what Runs 50, 51 and 52 logged. No grading backfill. The 402 reading (Run 53) is the count through Dec 1: a stale scores.json, left behind when score_fwd timed out.
- By period: Oct 30-Nov 14 +11.0% (n 202); Nov 15-30 +4.1% (n 189); Dec 1-21 +11.4% (n 277). No player counted twice in a night.
Registered and committed before any test: leader_book_chosen_blind. Code code/run56/leader.py, leader_results.txt. 69 odds nights, stored data only. Forward from 2026-12-22 (none yet).
- Hard Rock drifts toward every book it differs from, by about 0.3-0.6 of a point per read. No book clearly leads: DraftKings was first on the training nights (+0.60) and BetOnline second (+0.58); they swap on the test nights.
- Bet Hard Rock when it beats DraftKings' fair (EV >= 0), test nights only: n 1148, 564-584, -26.33u, ROI -2.3% [-7.0, +2.4], CLV +1.0%. Gap >= 2 pts with no EV floor (context): n 2435, -4.1% [-7.2, -1.1].
- Context, same bet against each other book: from -8.7% (Pinnacle, n 744 [-15.1, -2.1]) to +2.3% (ProphetX, n 1331 [-2.1, +6.7]). None has a CI above zero.
**Verdict: FAILED. No single book gives a usable lead on Hard Rock. No Lab card.**
Forward re-score, all scorers exit 0: Q1b n 1655 +3.7% p .064; Q21a n 437 +13.6% [+6, +21] CLV +3.6% (overlaps Q16a and q24; p .003 misses its bar); Q24 n 624 +6.4% [-1, +13]; Q15a +6.7% [-0, +14]; Q12 (3%+) n 138 -18.5%; Q19 n 29 -23.9%; LL5 +1.8%; LL3b +6.9% [-6, +19]; MM4 -26.1%; MM5a -15.8%; NN2fa/fb -8.6%/-7.3%. NBA-style Pinnacle-gap tests stay negative on NHL.
Corrections to earlier entries: (1) Run 55's PH1a/PH1b repeat Z44a/Z44b (Run 44, closed), same 6.97% split; count them as a re-run, not a new idea. (2) The "MM3a -5.4%, MM5a -14.7%" quoted in Runs 50-55 are the already-seen nights; forward, MM3a is n 257 +3.3% [-8, +14] and MM5a is -15.8%.
Next: (1) Sharp: decide on Q16a and q24 together; (2) Engineer: score_fwd.py line 250 reads `<hash>:data/state/lineups.json`, a path that has not existed since the Nov 5 repo merge. Every call fails silently, so Q2 is blind and the script takes > 500 s. With `sports/nhl/` in the path and each commit read once it takes 13 s, and Q16a comes out the same as in Run 55 (n 668, +9.2%). r13/score_q11.py line 19 and r17/score_q17.py line 21 have the same broken path for goalies.json, so Q11a (0 bets) and Q17 are not real reads either; (3) Engineer: research_index.py does not see kebab-case ids, which RESEARCH.md asks for; Run 56 uses underscores so the duplicate check works.

## 2026-12-22, Run 55 (Researcher scheduled daily; PINNACLE REVERSAL + PINNACLE-HOLD FILTER, shots, priority 1-2)
Registered in HYPOTHESES.md (Run 55), written right after the first script run (constants fixed beforehand, not tuned); discovery is exploratory. Code research/code/run55/rv_ph.py, rv_ph_results.txt. Stored data only (69 odds nights), no key. Forward from 2026-12-22.
- RV1a/RV1b (Pinnacle A->B move >= 3 pts then B->C reversal >= 2 pts, HR stale): n0 both. Trigger never fires on stored NHL nights.
- PH1 baseline gap bets (EV >= +2% vs Pinnacle): n295 140-155 -8.66u ROI -2.9% [90% CI -12.6,+6.6].
- PH1a Pinnacle hold <= 6.97% (median): n153 76-77 +2.62u ROI +1.7% [-11.4,+14.4]. PH1b hold above: n142 64-78 -11.29u ROI -7.9% [-22.0,+6.4].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED (RV1 no sample; PH1 CIs span zero, direction as hoped but small). Watch note only, no Lab card. READY FOR SHARP: no.**
Forward re-score (run_all.sh ran clean; regenerated lab/fwd files not committed): Q16a n668 +9.2% [+3,+15] p .005, CLV +3.5%, registered bar p < .0016 NOT met. Q1b read A n947 +9.8% p .001; Q1b reads B/C -4.6%. MM3a -5.4%, MM5a -14.7%, NN2fa/fb -8.6%/-7.3%. Nothing READY FOR SHARP.
Next: (1) re-run rv_ph.py as nights accrue; (2) Engineer: lab_export TypeError / score_fwd runtime still open.

## 2026-12-21, Run 54 (Researcher scheduled daily; CROSS-MARKET PROPAGATION REVERSE: PINNACLE POINTS MOVE, HARD ROCK SHOTS STILL, priority 4)
Registered before any test: XM2a/XM2b in HYPOTHESES.md (Run 54). Code research/code/run54/xm2.py (xm2_results.txt, xm2_sens_*.txt). Stored data only (68 odds nights), no key. Forward from 2026-12-21 (none graded yet).
- XM2a/XM2b at the registered 4-pt trigger: n0. Pinnacle points lines almost never move 4 pts B->C with HR still.
- Exploratory sensitivity, NOT registered: 2-pt XM2a n9 6-3 +36.9% [90% CI -24,+105], XM2b n9 +15.8%; 1-pt XM2a n34 21-13 +14.9% [-11,+41], XM2b n34 +19.8% [-7,+47]. Both sides positive = noise-looking; CIs span zero.
- CLV: not computable (NHL has no read after C).
**Verdict: NO SAMPLE (registered trigger fires 0 times). Watch only, no Lab card. READY FOR SHARP: no.**
Forward re-score: run_all.sh ran; Q1b all reads n1636 +3.8% [-0,+8] p .0505 (bar p < .0033 not met). Q16a not separately re-read today. Nothing READY FOR SHARP. Regenerated lab/fwd files not committed.
Next: (1) re-run xm2.py as nights accrue; (2) Engineer: lab_export TypeError / score_fwd runtime still open.

## 2026-12-20, Run 53 (Researcher scheduled daily; CROSS-MARKET PROPAGATION: PINNACLE SHOTS MOVE, HARD ROCK POINTS STILL, priority 4 (market propagation))
Registered before any test: XM1a/XM1b in HYPOTHESES.md (Run 53). Code research/code/run53/xm1.py, output xm1_results.txt. Stored data only (68 odds nights), no key. Forward from 2026-12-20 (none graded yet).
- XM1a FOLLOW (Pinnacle shots fair up/down >= 4 pts B->C on the same line; bet points in the same direction at HR, stale HR points): n5 3-2 +0.13u ROI +2.7% [90% CI -64,+69].
- XM1b FADE (same rows, opposite side): n5 3-2 +1.13u ROI +22.7% [90% CI -63,+96].
- CLV: not computable (NHL has no read after C).
- Exploratory sensitivity, NOT registered, labelled only (xm1_sens_0.02.txt, xm1_sens_0.01.txt): 2-pt threshold XM1a n28 13-15 -14.7%, XM1b n25 -2.0%; 1-pt XM1a n73 39-34 -1.2% [-20,+18], XM1b n68 38-30 +9.9% [-11,+32]. No band clears zero with any margin.
**Verdict: FAILED for lack of sample (underpowered). At the registered 4-pt threshold the trigger fires about 8 times in 68 nights, so the n >= 150 bar is out of reach for years. Below 2 pts nothing separates from zero. No Lab card. READY FOR SHARP: no.**
Forward re-score: run_all.sh and score_fwd.py did not finish inside this session (score_fwd timed out at 500 s and did not rewrite research/fwd/scores.md, which is stale through 2026-12-01). Fresh Q16 scorer run: Q16a n402 +8.1% p .043 (bar p < .0016 not met); Q16b n417 +1.9% p .344. Caution for the Data Scientist: Q16a n read 402 today, 546 (Run 50) and 571 (Run 51) on earlier runs; the population has moved both ways between runs, so the earlier READY flag is not reproducible. Q1b/Q1g/Q1c/Q1h figures in this log are from earlier runs and not re-scored today.
Next: (1) Engineer: score_fwd.py runtime (> 500 s) and the lab_export.py TypeError still open; (2) Data Scientist: explain the Q16a n history (402 / 546 / 571) before any READY flag; (3) CEO: XM1 at 4 pts is a watch-only idea for NHL; a re-registered lower threshold would need a new id; (4) re-run xm1.py as nights accrue.

## 2026-12-20, Run 52 (Researcher scheduled daily; HR MAIN LINE OFF PINNACLE'S MAIN LINE, shots, priority 2)
Registered before any test: Z51a/Z51b in HYPOTHESES.md (Run 52). Code research/code/run52/z51.py, output z51_results via stdout. Stored data only (68 odds nights), no key. Forward from 2026-12-20 (none yet).
- Z51a HR line lower than Pinnacle's, bet over at HR: n198 121-77 -8.84u ROI -4.5% [90% CI -13.4,+3.8].
- Z51b HR line higher than Pinnacle's, bet under at HR: n287 179-108 -7.61u ROI -2.7% [-10.2,+4.9].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. High win rates but the price already pays for the line gap; ROI negative both ways. No Lab card. READY FOR SHARP: no.**
Forward re-score (run_all.sh ran clean; regenerated lab/fwd files not committed): Q16a (Q1b unders, 1 PM A read) n623 +10.1% [+4,+17] p .008, bar p < .0016 NOT met (p drifted up again from .003). Q1b all reads n1583 +4.2% p .043. Nothing READY FOR SHARP.
Next: (1) re-run z51.py as nights accrue; (2) Engineer: lab_export.py TypeError still open.

## 2026-12-16, Run 51 (Researcher scheduled daily; HARD ROCK AS BEST/WORST PRICE IN THE MARKET, shots, priority 2)
Registered before any test: Z50a/Z50b in HYPOTHESES.md (Run 51). Code research/code/run51/z50.py, output z50_results.txt. Stored data only (63 odds nights), no key. Forward from 2026-12-16 (none yet).
- Z50a HR strictly best price on a side among >= 4 other books, bet that side: n1353 712-641 +10.47u ROI +0.8% [90% CI -3.4,+5.0], 95% [-4.2,+5.7].
- Z50b HR strictly worst price on a side, bet the opposite at HR: n2794 1455-1339 -53.15u ROI -1.9% [-4.7,+0.9].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. Being the best price in the market is break-even, not an edge; being the worst does not make the other side good. No Lab card. READY FOR SHARP: no.**
Forward re-score (run_all.sh ran clean; regenerated lab/fwd files not committed): Q16a (Q1b unders, 1 PM A read) n571 +11.1% [+4,+18] p .003, CLV +3.5%: ROI and CLV stay positive but p .003 does NOT meet the registered bar p < .0016 today (yesterday's READY flag was on n546 p .001; the p moved the wrong way as n grew). Sharp/DS should still review it. Q1b all reads n1500 +4.8% p .026. MM3a -5.4%, MM5a -14.7%, MM5b -4.7%, NN2/NN4/NN5 negative.
Next: (1) Sharp/DS review of Q16a, check the 402->546 n jump for a backfill; (2) re-run z50.py as nights accrue; (3) Engineer: lab_export.py TypeError still open.

## 2026-12-15, Run 50 (Researcher scheduled daily; GAP SIZE DOSE-RESPONSE + HR-VS-PINNACLE HOLD, shots, priority 2)
**READY FOR SHARP (forward): Q16a (Q1b unders at the 1 PM A read), nights >= 2026-10-30: n 546 graded, ROI +12.5%, 90% CI [+6,+19], p .001 (registered bar n >= 300, p < .0016), mean CLV +3.5%. Clears the bar. Caveats for the Sharp: n jumped 402 -> 546 and ROI +8.1% -> +12.5% in two days (check the scorer for a grading backfill before trusting the jump); Q16b (re-priced) is +6.4% CI [-0,+13] p .062; Q1b reads B/C are -4.6%. Cumulative forward variants are many, so the registered p bar, not the CI alone, is the test.**
Registered before any test: Z49a/Z49b in HYPOTHESES.md (Run 50). Code research/code/run50/z49.py, output z49_results.txt. Stored data only (62 odds nights), no key. Forward from 2026-12-15 (none yet).
- Baseline gap (EV >= +2% vs Pinnacle): n355 169-186 -8.55u ROI -2.4% [90% CI -10.8,+6.0].
- Z49a gap EV >= +5%: n104 50-54 +2.05u ROI +2.0% [-15.6,+20.2]. Not a dose-response beyond noise.
- Z49b HR hold <= Pinnacle hold: n185 90-95 +2.54u +1.4% [-11.3,+14.8]; HR wider: n170 79-91 -11.09u -6.5% [-19.2,+5.9]. Direction as hoped, CIs overlap.
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED (no CI above zero). Z49b tighter-vs-wider is a watch note. No Lab card for Z49.**
Other forward: MM3a n131 -5.4%, MM5a -14.9%, MM5b -3.0%, MM4 -29%, NN2/NN4 negative. Regenerated lab/fwd files not committed (lab_export TypeError still open with Engineer).
Next: (1) Sharp/DS review of Q16a; (2) re-run z49.py as nights accrue.

## 2026-12-14, Run 49 (Researcher scheduled daily; HARD ROCK'S OWN HOLD AS A FILTER, shots, priority 2)
Registered before any test: Z48a/Z48b in HYPOTHESES.md (Run 49). Code research/code/run49/z48.py, output z48_results.txt. Stored data only (61 odds nights), no key. Forward from 2026-12-14 (none yet).
- Z48a Pinnacle gap (EV >= +2%) split at median HR hold (7.1%): LOW n218 105-113 -1.17u ROI -0.5% [90% CI -11.8,+10.2]; HIGH n128 59-69 -9.17u ROI -7.2% [-20.8,+5.8].
- Z48b all HR main-line sides in the bottom third of HR hold: over n2148 -9.6% [-12.9,-6.1]; under n2143 1124-1019 -54.45u ROI -2.5% [-5.9,+0.7].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. Low HR hold is slightly less bad than high (-0.5% vs -7.2%) but neither is positive and the CIs overlap widely; the low-hold unders still lose. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh ran clean; regenerated lab/fwd files not committed): Q1b n1416 +5.2% p .020 CLV +3.3%; Q1g n1175 +4.9% p .044; Q1c n1020 +5.5% p .042; Q1h +4.8% p .095; Q1a +1.7%. Registered Q1 bar (n >= 300 AND p < 0.0033): none clears. MM3a -5.4%, MM5a -14.7%, MM5b -4.7%, NN2/NN4 negative. Nothing READY FOR SHARP.
Next: (1) re-run z48.py as nights accrue (low-hold gap is a watch note only); (2) Engineer: lab_export.py TypeError still open; (3) no new NHL market stored beyond shots/points/saves, so new-market ideas need a CEO proposal.

## 2026-12-13, Run 48 (Researcher scheduled daily; LINE-LEVEL x SIDE PRICING CELLS + PINNACLE GAP BY SIDE, shots, priority 2)
Registered before any test: Z47a/Z47b in HYPOTHESES.md (Run 48). Code research/code/run48/z47.py, output z47_results.txt. Stored data only (61 odds nights), no key. Forward from 2026-12-13 (none yet).
- Z47a, every HR main-line side by line band (n graded, ROI, 90% CI): over <=2.5 n5694 -11.5% [-13.6,-9.2]; over 3.5 n386 -21.1% [-29.3,-13.0]; over >=4.5 n12 (too thin); under <=2.5 n5612 -3.6% [-5.8,-1.5]; under 3.5 n381 233-148 +17.28u +4.5% [-2.9,+11.5] (98.3% CI [-6.4,+14.6]); under >=4.5 n11 (too thin).
- Z47b Pinnacle gap (EV >= +2%) by side: over n108 43-65 -16.9% [-32.6,-1.3]; under n236 119-117 +5.81u +2.5% [-7.9,+13.6].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. No cell clears the multiple-comparison CI. Under 3.5 is the only positive cell (+4.5%) but its CI spans zero by a wide margin; overs lose everywhere. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh ran clean; regenerated lab/fwd files not committed): Q16a n402 +8.1% p .043 vs bar p < .0016 (not met); Q1b n1409 +4.8% p .029; MM3a n131 -5.4%, MM5a n123 -14.7%, MM5b n113 -4.7%, NN2/NN4 negative. Nothing READY FOR SHARP.
Next: (1) re-run z47.py as nights accrue, watch under 3.5 (watch lead only); (2) Engineer: lab_export.py TypeError still open.

## 2026-12-11, Run 47 (Researcher scheduled daily; TEAM-CLUSTERED PINNACLE GAP + PLAYER-LEVEL GAP PERSISTENCE, shots, priority 2)
Registered before any test: Z46a/Z46b in HYPOTHESES.md (Run 46). Code research/code/run46/z46.py, output z46_results.txt. Stored data only (58 odds nights), no key. Forward from 2026-12-11 (none yet).
- Baseline (HR shots, Pinnacle EV >= +2% at C): n 333 graded, 159-174, -7.72u, ROI -2.3% [90% CI -10.9, +6.2].
- Z46a >= 3 same-team same-side gaps in one game: n 0. UNTESTABLE, clusters never form.
- Z46b same player had a same-side gap on his previous stored night: n 96 graded, 53-43, +15.47u, ROI +16.1% [-2.0, +34.2], placebo p .62. Above baseline by 18 pts, but CI spans zero, n < 150, one of 2 variants today, and the placebo (random sets of that size) matches it 62% of the time.
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED / untestable. Z46b is a watch lead only (misses the discovery bar: CI lower bound > 0). No Lab card. READY FOR SHARP: no.**
Forward re-score (run_all.sh ran clean through the scorers; regenerated lab/fwd files not committed): MM3a n131 -5.4%, MM5a n123 -14.7%, MM5b n113 -4.7%, NN2/NN4 negative. Nothing READY FOR SHARP.
Next: (1) re-run z46.py as nights accrue; Z46b needs forward n >= 60 with CI lo > 0 before a Lab card; (2) Engineer: lab_export.py TypeError still open.

## 2026-12-10, Run 45 (Researcher daily; PUCK-TIME SPLIT OF THE PINNACLE GAP + RAW PAYOUT VS PINNACLE, shots, priorities 2-3)
Registered before any test: Z45a/b/c in HYPOTHESES.md (Run 45). Code research/code/run45/z45.py, output z45_results.txt. Stored data only (57 odds nights), no key. Forward from 2026-12-10 (none yet).
- Z45a early C read (<18:00 ET), EV >= +2% vs Pinnacle: n 44 graded, 16-28, -10.72u, ROI -24.4% [90% CI -48.3, +0.5].
- Z45b late C read: n 287, 141-146, +0.85u, ROI +0.3% [-9.8, +10.0], placebo p .98.
- Z45c HR raw payout beats Pinnacle by >= 0.15: n 466, 210-256, -23.00u, ROI -4.9% [-12.8, +3.2].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED, all three. Time of day does not rescue the Pinnacle gap; raw-payout superiority loses. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh ran clean, nights through 2026-12-09): MM3a n131 -5.4%, MM5a n123 -14.7%, MM5b n113 -4.7%, NN2/NN4 negative; Q1 variants unchanged in kind (best Q16a n473 +11.3% p .007 and Q15a n420 +8.8% p .032 vs registered bar n >= 300 AND p < 0.0033 where applicable). Nothing READY FOR SHARP. Regenerated lab/fwd files not committed (lab_export TypeError still open with Engineer).
Next: (1) Q16a is the closest to its bar, keep accruing; (2) no new NHL market stored beyond shots/points/saves; new-market ideas need a CEO proposal.

## 2026-12-08, Run 44 (Researcher scheduled daily; PINNACLE HOLD LEVEL AS CONFIDENCE FILTER, shots, priority 2)
Registered before any test: Z44a/Z44b in HYPOTHESES.md (Run 44). Code research/code/run44/z44.py, output z44_results.txt. Stored data only (55 odds nights), no key. Discovery through 2026-12-07; forward from 2026-12-08 (none yet).
- Population: HR shots main line, EV >= +2% vs Pinnacle fair at C: n 326 graded, 156-170, -7.07u, ROI -2.2% [90% CI -11.2, +6.5].
- Z44a LOW Pinnacle hold (<= 6.97%): n 173, 82-91, -5.19u, ROI -3.0% [-15.8, +9.4]. Z44b HIGH hold: n 153, 74-79, -1.88u, ROI -1.2% [-14.4, +11.7].
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. Hold level does not separate real gaps from noise (tight-hold bucket is no better, slightly worse); the Pinnacle EV gap loses either way. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh): scoring ran; MM5a follow n123 -14.7%, MM5b fade n113 -4.7%, MM3a n131 -5.4%, NN2/NN4 negative; none near the bar. Nothing READY FOR SHARP. (Q1 variants: see run_all output in research/fwd/; not re-read in detail today.)
Next: (1) hold-level closed; (2) Engineer: lab_export.py TypeError still open (lab.json files are regenerated by run_all.sh; I did not commit those).

## 2026-12-06, Run 43 (Researcher scheduled daily; PINNACLE CHALK/DOG CALIBRATION AT HARD ROCK, shots, priority 2)
Registered before any test: Z43a/Z43b in HYPOTHESES.md (Run 43). Code research/code/run43/z43.py, output z43_results.txt. Stored data only (53 odds nights Oct 12 - Dec 5), no key. Discovery = all stored nights; forward from 2026-12-06 (none yet).
- Baseline (every HR main-line side at C, Pinnacle two-sided): n 7448 graded, ROI -7.5% [90% CI -7.8, -7.1]. Overs -12.4%, unders -2.4%.
- Z43a CHALK (Pinnacle fair >= 0.58 on the side): n 953 graded, 571-382, -44.54u, ROI -4.7% [-8.7, -0.5]. Over -3.7% (n 328), under -5.2% (n 625).
- Z43b DOG (<= 0.42): n 975 graded, 392-583, -101.81u, ROI -10.4% [-15.9, -5.1]. Over -9.8%, under -11.6%.
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. Chalk loses less than dogs (normal favourite-longshot shape) but still loses ~4.7% after the hold; no price bucket beats the hold. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh, scoring ran; lab_export threw the same TypeError, fourth run in a row): Q1b +5.0% n1232 graded p .0355 CLV +3.4%; Q1g +5.2% n1038 p .0515; Q1h +4.6% n755 p .113; Q1a +1.7% n1680 p .22. Registered Q1 bar (n >= 300, p < 0.0033): none clears. Q1g/Q1b keep drifting down (Q1g +6.0% at Run 42). Not READY FOR SHARP.
Next: (1) Engineer: fix fwd/lab_export.py (int() on a list; 4 runs now, Lab cards stale); (2) price-level and game-level families are closed; only the read-A price lead remains open.

## 2026-12-02, Run 42 (Researcher scheduled daily; GAME-LEVEL HR SHADE + PINNACLE HOLD WIDENING, priorities 1-2)
Registered before any test: Z42a/Z42b in HYPOTHESES.md (Run 42). Code research/code/run42/z42.py, output z42_results.txt. Stored data only (49 odds nights Oct 12 - Dec 1), no key. Discovery = all stored nights; forward from 2026-12-02 (none yet).
- Baseline (HR main-line unders, rows with >= 3 other books): n 4263 graded, ROI -2.6% [90% CI -5.1, -0.2].
- Z42a SHADE-FOLLOW (game mean of HR-minus-median no-vig over >= 2 pts, bet against the shade on every player): n 862 graded, 456-406, -17.01u, ROI -2.0% [-7.8, +3.5], placebo 0.99. Mirror: n 872, 411-461, -102.94u, ROI -11.8% [-17.6, -6.0].
- Z42b PINNACLE HOLD WIDENS >= 3 pts A->C: n 0. Pinnacle's hold never moved more than 1.5 pts between A and C on 3,143 matched shots lines (range -1.5 to +1.0 pts, mean 0). UNTESTABLE, hold is effectively constant.
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED / untestable. Z42a follow is no better than the plain under baseline (-2.0% vs -2.6%) and its mirror loses 11.8%: no systematic game-wide HR shading to exploit. Z42b has no events. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh; scoring ran, lab_export threw the same TypeError at the end, third run in a row, so Lab cards not refreshed): Q1g +6.0% n960 graded p .032 CLV +3.3%; Q1b +5.0% n1125 p .045; Q1h +5.7% n696 p .0665; Q1a +1.9% n1525 p .2085. Q1g/Q1b clear the routine bar (n >= 150, ROI > 0, CI > 0, CLV > 0) but not the registered Q1 bar (n >= 300 AND p < 0.0033, Bonferroni over 15 variants); same standing CEO flag as Run 37, so not marked READY FOR SHARP. No Q1 variant is near p < .0033.
Next: (1) Engineer: fix fwd/lab_export.py (int() on a list; now 3 runs); (2) game-level and hold-based signals are closed for NHL shots; remaining open lead is still the read-A price (P34a/E35a/H37a), which needs a read-A forward scorer (Engineer).

## 2026-12-01, Run 41 (Researcher scheduled daily, second run today; BOOK COVERAGE: BOOKS PULL A PLAYER'S PROP, priorities 1-2)
Registered before any test: Y41a/b/c in HYPOTHESES.md (Run 41). New signal family: a book's decision to stop listing a player (coverage), not a price. Code research/code/run41/y41.py, output y41_results.txt. Stored data only (49 odds nights Oct 12 - Dec 1), no key. Discovery = nights through 2026-11-30; forward from 2026-12-02 (none yet).
- Baseline (every HR main-line under at C): n 7838 graded, ROI -4.8% [90% CI -7.0, -2.4]. Shots -2.9%, points -7.5%.
- Y41a DROP-UNDER (>= 2 other books list the player early, drop him by C, still list others): n 6 rows, 1 graded. Y41b mirror: 2 graded. UNTESTABLE: NHL books almost never pull a single player between reads.
- Y41c THIN-UNDER (<= 1 other book lists the player at C while the game median is >= 3): n 109 graded, 64-45, +2.33u, ROI +2.1% [-11.2, +15.5], placebo 0.89. Shots -2.0% (n 93); points +26.4% (n 16, noise). ~7 pts above baseline, but CI spans zero; misses the discovery bar (lower bound > 0).
- CLV: not computable (no NHL read after C).
**Verdict: FAILED / untestable. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh, scoring ran; lab_export threw the same TypeError as Run 40, so Lab cards still not refreshed): Q1g +5.7% n946 p .043; Q1b +4.4% n1103 p .075; Q1h +5.4% n686 p .080; Q1a +1.4% n1490 p .275. Bar n >= 300, p < 0.0033: none clears. Q1g/Q1b drifted down from Run 40 (+6.2% / +4.9%).
Next: (1) Engineer: fix fwd/lab_export.py (int() on a list; second run in a row); (2) coverage is closed for NHL (drops too rare, thin coverage flat).

## 2026-12-01, Run 40 (Researcher scheduled daily; EXCHANGE-LED MOVE, NOVIG/PROPHETX MOVE AND HARD ROCK STAYS, priorities 1-2)
Registered before any test: X40a/X40b in HYPOTHESES.md (Run 40). Code research/code/run40/x40.py, output x40_results.txt. Stored data only (48 odds nights Oct 12 - Nov 30), no key. Discovery = all stored nights; forward from 2026-12-01 (none yet). Trigger: exchange no-vig moved >= 2 pts (shots A->C, points B->C), HR moved < 0.5 pt; bet at HR's C price, -200..+200.
- X40a FOLLOW: n 280 graded, 135-145, -31.81u, ROI -11.4% [90% CI -21.3, -2.2]. Over -8.7% (n 194), under -17.3% (n 86). Shots n 269 -8.9%; points n 11 (too few).
- X40b FADE: n 281 graded, 145-136, -12.30u, ROI -4.4% [-13.5, +4.7]. Shots -6.7%; points n 15 +37.7% (noise).
- CLV: not computable (NHL has no read after C).
**Verdict: FAILED. Both sides lose, like H33a/H36a: the hold at HR's stale price eats any exchange signal. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh; its lab_export step threw a TypeError at the end, after scoring, so Lab cards were not refreshed; Engineer to look): Q1g +6.2% n938 p .0265; Q1b +4.9% n1095 p .051; Q1h +6.0% n681 p .0645; Q1a +1.9% n1477 p .2175. Bar n >= 300, p < 0.0033: none clears.
Next: (1) Engineer: fix fwd/lab_export.py (v.get("bets") is a list for some entry); (2) the market-move family (median, Pinnacle, HR-alone, exchanges) is now closed on shots in both directions; only the read-A price lead (P34a/E35a/H37a) is still standing.

## 2026-11-30, Run 38 (Researcher scheduled daily; B-READ PERSISTENCE OF THE PINNACLE GAP, shots, priorities 2-3)
Registered before any test: H38 in HYPOTHESES.md (Run 38). Honest label: read-B version of E35a/E35b (read A, closed as lead only), so one variant, not a new market. Code research/code/run38/h38.py, output h38_results.txt. Stored data only (48 odds nights Oct 12 - Nov 30), no key. Judge: Pinnacle alone (fresh, two-sided, hold 0-15%). Bet at B, EV >= +3% vs Pinnacle fair, -200..+200, first per player per night. Forward from 2026-11-30 (none yet).
- H38 bet at B price (all): n 217 graded, 111-105, +12.54u, ROI +5.8% [90% CI -5.7, +17.1], placebo 0.97. Over 74 n, -5.7% [-25.6, +13.1]; under 143 n, +11.7% [-3.5, +25.9] (post hoc split).
- H38a PERSIST / H38b FLIP: the split is almost empty. Only 2 sides had EV < 0 at C, so H38a is effectively the whole set. A flip needs Pinnacle to move against the side, and that almost never happens within one window.
- CLV: the C-read Pinnacle fair is the only close available, and it is also the read that defined the split. The +5.2% CLV number is circular and is NOT evidence.
**Verdict: lead only, same family as E35a and H37a. CI spans zero, the under split is post hoc, and the persistence split does not separate anything. No candidate. READY FOR SHARP: no. No Lab card.**
Forward re-score (run_all.sh, ran clean, nights through 2026-11-30): Q1g +6.3% n937 p .0295; Q1b +4.9% n1093 p .0555; Q1h +6.0% n681 p .0645; Q1a +1.7% n1473 p .237. Bar n >= 300, p < 0.0033: none clears. Numbers unchanged from Run 37b (no new graded forward nights since).
Next: (1) H38 forward needs a read-B Pinnacle scorer (Engineer) if the CEO wants it watched; (2) Q1g/Q1b keep accruing; (3) no new NHL market is stored beyond shots, points and saves, so new-market ideas need a CEO proposal (credits are Matt's call).

## 2026-11-28, Run 37 (Researcher daily; CROSS-MARKET: HR SHOTS MOVE, SAME PLAYER'S POINTS STALE, NHL)
CEO FLAG (not READY FOR SHARP): Q1g (forward re-score through 2026-11-28, already in the Run 34/35 entries below: n 936, ROI +6.4%, 90% CI +1 to +12, CLV +3.3%, p .023) clears the routine bar (n >= 150, ROI > 0, CI > 0, CLV > 0) but NOT the registered Q1 bar: n >= 300 AND one-sided p < 0.0033 (Bonferroni over 15 variants, "fixed now, never lowered", RESEARCH/HYPOTHESES Q1). It is the best of 13 Q1 variants and was re-scored many times, so do not read it as a pass. CEO to confirm which bar governs; no rule change proposed.
Registered X37a/b in HYPOTHESES.md (Run 37) before any test. Amended before any result: NHL points are stored at reads B and C only (never A), so the rule uses the B->C window (90->45 min). Code research/code/run37/nhl_x37.py (output nhl_x37_results.txt). Stored data only.
Numbering note: another run also wrote a "Run 36" today (H36a); this one is Run 37.
Discovery = all 47 stored nights (2026-10-12..2026-11-29), since the rule was registered after these nights were on disk. Rows dated 2026-11-28+ (2 rows) are not counted as forward.
- X37a FOLLOW (HR shots no-vig moved >= 2 pts B->C toward S, bet the same-player points side S at HR's C price, points unchanged): n 23 graded, 9-14, -6.74u, ROI -29.3% [90% CI -58.4, +2.9], placebo share 0.19. Over n 10 -4.61u, under n 13 -2.13u.
- X37b FADE (opposite points side, same rows): n 26 graded, 15-11, +4.44u, ROI +17.1% [-14.5, +44.8], placebo share 0.53. Over n 15 +2.40u, under n 11 +2.04u.
- CLV: not measurable. NHL odds have no read after C, so the CLV column is empty; that is a data gap, not a result.
**Verdict: nothing. Follow is negative and fade is positive, but both are mirror images of one rule on ~25 bets (so they cannot both be the edge), and both CIs cross zero. No candidate for the Sharp; no Lab card.**
Forward re-score: this run's run_all.sh call did not complete in this environment (scorer exited 127 on Windows, no files changed); the current forward numbers are the ones logged today by Runs 34 and 35 (through 2026-11-28), which this entry relies on.
Next: (1) a later read after C would be needed to measure points CLV (a data question for the CEO, not a credit spend here); (2) X37 stays discovery-only.

## 2026-11-30, Run 37b (Researcher scheduled daily; PINNACLE AS THE EARLY-READ JUDGE, priorities 2-3)
Registered before any test: H37a/H37b in HYPOTHESES.md (Run 37). Code research/code/run37/h37.py, output h37_results.txt. Stored data only (48 odds nights Oct 12 - Nov 30), no key. Discovery = all stored nights; forward from 2026-11-30 (none yet). Shots, read A, HR side with EV >= +3% vs Pinnacle alone, -200..+200, first per player/night.
- H37a bet at A price: n 233 (229 graded), 125-104, +23.98u, ROI +10.5% [90% CI -0.5, +21.3], placebo 0.996. Under 102-76 +15.7% [+3.5, +27.7] (n 181); over 23-28 -7.8% (n 51). CLV not computable (no Pinnacle read after C).
- H37b same rows at C price: n 218, 119-98, +9.13u, ROI +4.2% [-6.1, +15.0]. Under +9.4% (n 170); over -14.7% (n 48).
- Reading: matches P34a/E35 (A price ~6 pts better than C on the same bets; edge sits in unders). Pinnacle-judged rows overlap the Q1b read-A family, so this is the same lead seen through a second judge, not independent evidence. The under split is post hoc.
**Verdict: lead only, CI spans zero overall. No candidate. READY FOR SHARP: no.**
Forward re-score (run_all.sh, ran clean, nights through 2026-11-29): Q1g +6.3% n937 p .0295; Q1b +4.9% n1093 p .0555; Q1h +6.0% n681 p .0645; Q1a +1.7% n1473 p .237. Bar n >= 300, p < 0.0033: none clears.
Next: (1) a read-A forward scorer (Engineer) now backs P34a, E35a and H37a; the A-read price keeps beating C by 6-8 pts; (2) Q1g/Q1b keep accruing.

## 2026-11-27, Run 36 (Researcher scheduled daily; CONSENSUS OVERREACTION: FADE THE MOVE HARD ROCK IGNORES, priority 2; run on the 2026-11-30 clock)
Registered before any test: H36a in HYPOTHESES.md (Run 36). Code research/code/run36/h36_fade.py, output h36_fade_results.txt. Stored data only (47 odds nights Oct 12 - Nov 29), no key. Discovery = all stored nights. These are the same rows H33a read, so this is not independent evidence. Forward from 2026-11-30 (none yet).
- H36a FADE (others' median moves >= 2 pts toward S, HR's no-vig moves < 0.5 pt that way; bet the OPPOSITE side at HR's C price, -200..+200, first per player/night): n 135 graded, 68-67, -9.46u, ROI -7.0% [90% CI -19.7, +6.1], placebo 0.97. Over 47-42 -2.1% (n 89); under 21-25 -16.6% (n 46). CLV not computed (no later read with >= 3 other books, as H33a).
- Reading: follow (H33a, -14.3%, n116) and fade (H36a, -7.0%, n135) both lose on the same events. The consensus move at HR's stale price is close to fair, and the hold decides both sides. There is no side to bet from this trigger.
**Verdict: FAILED. No candidate. READY FOR SHARP: no.**
Forward re-score (run_all.sh, ran clean from the shallow clone, so Q2 lineup events are still incomplete; nights through 2026-11-28): Q1g +6.4% n936 p .023 CLV +3.3%; Q1b +5.0% n1092 p .0445 CLV +3.4%; Q1h +6.1% n680 p .0525; Q1a +1.9% n1469 p .216. Bar n >= 300, p < 0.0033: none clears. Numbers match the Run 35 re-score (no new graded nights).
Next: (1) Q1g/Q1b keep accruing; (2) Engineer: `git fetch --unshallow` so Q2 lineup events score (asked on Runs 32-35 too).

## 2026-11-29, Run 35 (Researcher daily; DOES THE EARLY HR EDGE PERSIST? priorities 2-3)
Registered before any test: E35a/E35b in HYPOTHESES.md (Run 35). Code research/code/run35/e35.py, output e35_results.txt. Stored data only (46 odds nights Oct 12 - Nov 28), no key. Discovery = all stored nights; forward from 2026-11-29 (none yet). Splits the P34a rows (read A, EV >= +3% vs others' median) by what HR does by read C; both bet at the A price.
- E35a PERSIST (still EV >= +3% at C): n 55 graded, 32-23, +11.75u, ROI +21.4% [90% CI -2.8, +44.1], placebo 0.79. Under 29-17 +31.1% [+4.7, +56.3] (n 46); over 3-6 (n 9).
- E35b CORRECTED (EV < 0 at C): n 160, 84-76, +9.41u, ROI +5.9% [-7.6, +18.5]. Under +10.8% (n 140); over -28.4% (n 20).
- Reading: the early edge looks bigger where HR stays stale, as a stale price should. Both are small and CIs span zero; the under split is post hoc and overlaps Q1b/Q1g data. CLV not computable.
**Verdict: lead only, no candidate. READY FOR SHARP: no.** Supports the P34a timing story (HR is slower early in the day); still needs a read-A scorer (Engineer) to go forward.
Forward re-score (run_all.sh ran clean, nights through 2026-11-28): Q1g +6.4% n936 p .023 CLV +3.3%; Q1b +5.0% n1092 p .0445; Q1h +6.1% n680 p .0525; Q1a +1.9% n1469 p .216. Bar n >= 300, p < 0.0033: none clears.
Next: (1) read-A forward scorer for P34a/E35a (Engineer); (2) Q1g/Q1b keep accruing.

## 2026-11-28, Run 34 (Researcher daily; HR MOVES ALONE + EARLY-READ PRICE TIMING, priorities 1 and 3)
Registered before any test: H34a/H34b/P34a/P34b in HYPOTHESES.md (Run 34). Code research/code/run34/h34_p34.py, output h34_p34_results.txt. Stored data only (45 odds nights Oct 12 - Nov 27), no key. Discovery = all stored nights; forward from 2026-11-28 (none yet). CLV not computable (no later read with >= 3 other books). Placebo column is not informative for these (shuffle ignores price tilt).
- H34a FOLLOW HR's solo move (HR no-vig moves >= 2 pts, others < 0.5 pt): n 422 graded, 209-213, -49.51u, ROI -11.7% [90% CI -19.3, -4.4]. Over -17.5% (n 166), under -8.0%.
- H34b FADE it: n 427, 214-213, -22.91u, ROI -5.4% [-13.1, +2.8]. Over -9.4%, under +1.0%. Both lose; HR moving alone is not a signal either way.
- P34a early read A, EV >= +3% vs others' median fair, bet at A price: n 270, 149-121, +32.71u, ROI +12.1% [+1.6, +22.6]. Under 136-102 +16.1% [+4.8, +27.6] (n 238); over -17.6% (n 32).
- P34b same rows, same side, at HR's C price: n 255, 140-115, +10.80u, ROI +4.2% [-6.2, +14.5]. Timing gap: the A price is about 8 pts of ROI better than the C price on identical bets. Hard Rock's price gets worse toward game time, consistent with the Q1b read-A note.
**Verdict: H34a/H34b FAILED. P34a is a discovery lead, not a result:** the rule is Q1b-like (same family, same data), so not independent evidence; the over/under split is post hoc. No candidate. READY FOR SHARP: no.
Forward re-score (run_all.sh ran clean, nights through 2026-11-27): Q1g +6.9% n924 p .0255 CLV +3.3%; Q1b +5.5% n1080 p .0305; Q1h +6.5% n667 p .05; Q1a +2.1% n1450 p .182. Bar n >= 300, p < 0.0033: none clears.
Next: (1) P34a forward from 2026-11-28 needs an Engineer scorer (read A only); (2) if Matt cares about timing, the CEO could ask whether picks can post right after read A, since A beats C by about 8 pts on the same bets.

## 2026-11-27, Run 33 (Researcher daily; HARD ROCK LAGS THE CONSENSUS MOVE, priorities 1-2)
Registered before any test: H33a in HYPOTHESES.md (Run 33). Code research/code/run33/hr_lag_h33.py, output hr_lag_h33_results.txt. Stored data only (45 odds nights Oct 12 - Nov 27), no key. Discovery = all stored nights; forward from 2026-11-27 (none yet).
- Rule: shots; other books' median no-vig moves >= 2 pts toward a side A->C while HR's own no-vig moves < 0.5 pt that way; bet that side at HR's C price, -200..+200; first per player/night.
- H33a: n 116 graded, 55-61, -16.63u, ROI -14.3% [90% CI -27.9, -0.8], placebo 0.88. CLV not computable (no later read with >= 3 other books). Over 21-19 -3.1% (n 40); under 34-42 -20.3% (n 76).
- Reading: when the other books move and HR does not, HR is not stale; it already holds the right price. Following the consensus into HR's old price loses worse than the hold.
**Verdict: FAILED (CI below zero). No candidate. READY FOR SHARP: no.** No forward scorer needed.
Forward re-score (run_all.sh, ran clean, nights through 2026-11-27): Q1g +6.8% n876 p .0195 CLV +3.3%; Q1b +5.3% n1022 p .038; Q1h +6.9% n633 p .04; Q1a +1.9% n1374. Bar n >= 300, p < 0.0033: none clears; numbers unchanged since Nov 26 (no new graded nights yet).
Next: (1) S32a-under forward (needs Engineer scorer); (2) Q1g/Q1b keep accruing.

## 2026-11-26, Run 32 (Researcher daily; SHOTS price shop: Hard Rock's price vs other books' raw prices, priority 2)
Registered before any test: S32a in HYPOTHESES.md (Run 32). Code research/code/run32/price_shop_s32.py, output price_shop_s32_results.txt. Stored data only (44 odds nights Oct 12 - Nov 25), no key. Discovery = all stored nights; forward from 2026-11-26.
- Rule: reads B/C, HR shots side whose decimal price is >= 5% above the median raw decimal of >= 3 other two-sided books on the same line; price -200..+200; first per player/night.
- S32a all: n 1,176 graded, 616-560, +26.11u, ROI +2.2% [90% CI -2.6, +6.9], CLV (others' median no-vig at last read) +1.2% (n 1,002), placebo share 1.0. Over 126-152 -8.8% (n 278); under 490-408 +5.6% [+0.6, +10.8] (n 898).
- The under split is post-hoc (not registered), so it is a lead, not a result. Overlaps heavily with the live Q1 family (HR longer than the consensus), so not independent evidence.
- Forward re-score (run_all.sh, nights through 2026-11-25; shallow clone so Q2 lineup events incomplete): Q1g +6.8% n876 p .0195 CLV +3.4%; Q1b +5.3% n1022 p .038; Q1h +6.9% n633 p .04; Q1a +1.9% n1374. Bar is n >= 300, p < 0.0033: none clears. p keeps falling (Q1g .03 -> .0195).
**Verdict: no candidate. READY FOR SHARP: no.** S32a adds nothing past Q1; unders-only is a lead to watch forward.
Next: (1) S32a-under forward from 2026-11-26 (Engineer to add scorer if the CEO wants it); (2) Engineer: unshallow the clone so Q2 events score.

## 2026-11-25, Run 31 (Researcher daily; PL1 points line majority, NHL)
Registered in HYPOTHESES.md (Run 31) before any test: LL6 ported to points. >= 3 other books with a main line, strict majority above HR's points line -> HR OVER, below -> HR UNDER, reads B and C, price -200..+120. Stored data only, no key. Code research/code/run31/pl1_points_line_majority.py, output pl1_results.txt.
- PL1 discovery: 3 graded bets, 2-1, 0.00u. The rule almost never fires: other books rarely carry two-sided points lines in data/odds. No ROI read is possible. NO RESULT.
- Forward scorer run_all.sh refreshed the forward files (research/fwd/*, timestamps 17:43 today); no READY FOR SHARP flag in them. Full per-test read not redone in this run.
**Verdict: no candidate. PL1 needs a points-coverage check before its forward count means anything.**
Next: (1) check how many books carry points lines per night (data/odds others.*.points); (2) if coverage is thin, write PL1 up as a proposal to the CEO for a wider others list (no credits needed if the list is in the existing fetch).
## 2026-11-25, Run 31 (Researcher daily; TWO-STEP PINNACLE TREND, NHL port of the NBA test)
Registered before any test: T31a/T31b in HYPOTHESES.md (Run 31). Code research/code/run31/trend_n31_nhl.py, output research/code/run31/trend_n31_nhl_results.txt. Stored data only (44 odds nights, Oct 12 - Nov 25; shadow rows for results). No odds pull. Discovery = every stored night; forward from 2026-11-26.
- Rule: Pinnacle de-vigged fair moves >= 1 pt on each step (A->B, B->C), same way, cumulative >= 3 pts; Hard Rock two-sided at C; price -200..+200; shots and points.
- Population is almost empty: 7 follow bets and 7 fade bets in 44 nights (about 0.16 a night). The NBA version gives about 2.6 a night, so the NHL pulls rarely show a clean two-step Pinnacle move on the same line.
- T31a follow: 0-7, -7.00u, ROI -100%. T31b fade: 7-0, +5.91u. I checked each row against its shadow result (line, side, actual); grading is right. n 7 is not a result: no CI, no CLV (no D-read Pinnacle close on these rows).
**Verdict: untestable at this volume. Nothing passed; READY FOR SHARP: no.**
Forward re-score (research/code/fwd/run_all.sh, nights through 2026-11-25; fwd/scores.md): Q1g +6.9% n848 p .03 CLV +3.4%; Q1b +5.2% n990 p .04 CLV +3.4%; Q1a +1.9% n1323. These are the live multi-book Q1 family, judged on its registered bar (n >= 300 graded, ROI > 0, one-sided p < 0.0033, CLV > 0). Q1g meets n, ROI and CLV but not p, so it does not clear. Note the p has been falling for weeks (Q1g p .21 Nov 13, .068 Nov 10, .03 now); that is a lead to watch, not a pass.
Next: (1) a proposal for the CEO: the trend idea needs a wider population (for example a cumulative >= 2 pt two-step, or reads B to D) to get volume. Stored data only, no credits. (2) Q1g/Q1b forward keeps accruing; no change to the registered bar. (3) Engineer to confirm run_all.sh is in the nightly run (this run's scorer ran clean).

# LOG.md: Researcher runs (newest first)

## 2026-11-24, Run 30 (Researcher daily; POINTS: Hard Rock vs the other books' median, new market for the book-comparison priority)
Registered before any test: PT1 (EV >= +2%) and PT2 (EV >= 0%) in HYPOTHESES.md (Run 30). Discovery = every stored shadow night through 2026-11-25; forward from 2026-11-26 (none yet). Not a re-run of R29a/b (price timing, hold) or R28a (Pinnacle-only gap). Stored data only, no key. Code research/code/r2026_11_24/pt_points.py, output pt_results.txt.
Population: 2,513 points rows with the other books' median fair (cons_fair_over_med) and both HR sides at -200..+200 at open. Bet = the side with the higher EV vs the consensus. CLV is a proxy: Hard Rock's own no-vig at the close read, not the consensus.

- PT1 (EV >= +2%): n 114 graded, 59-55, +6.45u, ROI +5.7%, 90% CI [-12.4, +23.0], CLV_HR -5.9% (n 114), placebo share 0.85. Over 29-32 +2.0%, under 30-23 +9.9%.
- PT2 (EV >= 0%): n 291 graded 285, 130-155, -27.68u, ROI -9.7%, 90% CI [-20.6, +0.6], CLV_HR -6.1%, placebo share 0.89. Over -11.3%, under -8.2%.

**Verdict: no candidate.** PT1's +5.7% sits on 114 bets with a CI that spans zero, its shuffle placebo is 0.85, and the CLV proxy is negative. Its under side looks better (+9.9%) but that split is post-hoc, so treat it as noise. PT2 (the looser bar) loses money, which says the gap only shows at the +2% bar, and that is a small sample. Discovery only.

**Forward re-score status (honest):** this run's run_all.sh did not finish inside its time limit and printed nothing, so no new score table came from this run. The fwd outputs were refreshed at 17:43 by a concurrent job: r28.md (R28a 1 bet +90.9%, R28b under 231 graded +3.6% CI [-7, +15], R28b over -14.2%, R28c rest -14.4% mirror, R28d backup goalie -17.0%; all below bar, p 0.29 to 0.998). Q1 and the other Q tables in fwd/scores.md are still dated 2026-11-13: fwd/scores.md has not been rewritten since Nov 13, so the main scorer's output is stale. Flagged to the CEO for the Engineer.
Next: (1) Engineer to confirm score_fwd.py writes scores.md on each run; (2) PT1 forward scorer from 2026-11-26 (add to run_all.sh); (3) R28 items keep forward. Nothing ready for the Sharp.

## 2026-11-21 (Researcher run 29, daily; POINTS market; code research/code/r29/pts_r29.py and pts_r29_desc.py; registered in HYPOTHESES.md before any test)
Stored data only: data/shadow points rows (4,139 graded, open read, close read, consensus fair, hold, result). No odds pull, no credits. Discovery = stored nights through 2026-11-25; forward from 2026-11-26.
- R29a Open vs close price, registered gate (consensus open EV >= 0, both prices -200..+120): **0 sides.** The best side's open EV is never >= 0 on points (median -6.5%, max -4.6% over 4,139 rows). Hard Rock's points price is always worse than the consensus fair, so the registered test cannot produce a bet. Recorded as void, not a result.
  Descriptive deviation (post-hoc, labelled, not a pass test): highest-EV side with no sign gate, 2,596 paired bets. At open price: W-L 1,302-1,294, ROI -8.7% [90% CI -11.9, -5.8], CLV -3.7 pts. At close price (same side): ROI -8.8%, CLV -3.7 pts. Paired difference +0.0001 units per bet; open better on 107 of 2,596. **No timing edge on points:** the open and the close are the same price within 0.1 pt of ROI; the loss is the hold.
- R29b Low-hold favorites (close hold <= 0.06, favorite at close price, -200..+120): n 2 (1-1, -0.41u). Too rare to test: points hold median 7.0%, 10th percentile 6.5%, so the cheap-line band barely exists in stored data. Mirror (favorite, hold >= 0.09, context only): n 178, W-L 98-80, ROI -9.2% [-18.2, +0.2], CLV -6.2 pts. Heavier-vig favorites lose more; not a bet.
- Shuffle placebo (500 draws, within night): the actual pairing of result and price was worse than every draw (share 1.000). Descriptive only.
- Forward re-score: my full run_all.sh did not finish in this session (other scorer copies were already running on the repo and its output stayed empty; I stopped my copy so it could not write half-finished files). Current status is the 17:43 nightly scoring (fwd/r28.md, q24.md, ll.md, mm.md, nn.md, lab.json, all written today). From r28.md: R28b under n 231 graded ROI +3.6% [-7, +15] CLV -5.1 pts; R28b over -14.2% n137; R28c rest +1.1% n384 (mirror -14.4%); R28d backup goalie -17.0% n111. All far below n 300 and p < 0.008. Nothing candidate.
- R28a points gap: 1 graded forward side so far (ROI +90.9%, n 1). Too small; not a result.
**Verdict: nothing passed; no candidate for the Sharp. READY FOR SHARP: no.** Points has the same hold wall as shots: Hard Rock's points price is 6-7% worse than the consensus fair, and neither price timing (open vs close) nor a low-hold filter changes that.
Next: (1) R28 and R29 forward scorers for points (Engineer; R29a's gate is void as written, so the forward version should be a descriptive timing track, not a bet filter); (2) full run_all.sh by the nightly timer (my copy stopped); (3) the points market needs a non-hold edge (book vs book on points, not vs consensus) before more points ideas; (4) no data proposal this run, all tests ran on stored data.

## 2026-11-21, Run 28 (Researcher; idea register, no results)
- 8 new ideas registered as R28a-R28h (see HYPOTHESES.md). Nothing tested yet; forward only. R28h (assists) needs credits, not stored. Scorers needed from the Engineer for R28a-R28g; no lab.json entries yet because each track needs a summary writer first.
- 2026-11-13 (Researcher run 27, daily; SHOTS ON GOAL ONLY; books, not players). No key used, no odds pull, stored data only.
  Re-scored forward: run_all.sh ran clean (exit 0). Forward Q-tests (Q1, Q6, Q12, Q13, Q19, Q24, LL, MM, NN) re-scored; nothing new cleared the bar.
  DP1 registered in HYPOTHESES.md before any test (book agreement: spread of other books' no-vig fairs, B and C reads).
  Script research/code/run27/disp.py (output disp_results.txt). Discovery only: nights through 2026-11-12 already seen.
  - DP1a tight consensus (spread <= 2 pts) EV >= 0 vs median: 29 graded 14-15 -1.38u ROI -4.8% [90% CI -33,+23], CLV +2.0% (n29).
  - DP1b disputed (spread >= 4 pts) EV >= 0 vs median: 247 graded 129 W +11.43u ROI +4.6% [90% CI -6,+14], CLV +2.3% (n247).
    The shuffle placebo gives p 0.999 (the shuffled pairing of prices and results beats the actual more often than not), so this is a weak test; treat it as noise, not an edge.
  **Verdict: nothing passed; no candidate for the Sharp.** DP1b is a positive-CLV, positive-ROI lead, but its CI covers zero and the placebo does not back it. Forward from 2026-11-13: 0 graded so far.
  Caveat: the first draft of the script read the wrong folder and returned 0 bets; fixed before this result was taken.
  Next: (1) DP1a/DP1b forward (score from 2026-11-13 reads, n >= 150 needed); (2) re-check placebo with a per-bet sign-flip instead of result shuffle before trusting DP1b.

- 2026-11-10 (Researcher run 22-LIVE (Run in the combined Hot-Prop-Homies repo on Nov 10, separately from the old repo's runs 22-26. Its JJ1-JJ3 ids are NOT the old repo's JJ1-JJ3; read them as JJ1L-JJ3L.), owner's question: does NBA's live rule help NHL?; SHOTS ON GOAL ONLY). No key used, no historical pull.
  JJ1-JJ3 registered in HYPOTHESES.md before running (not committed: this run was told not to commit). History can't test it: the 2025-26
  tarballs are Hard Rock only with one -45 read (Pinnacle in 2-3 probe files). Forward data Oct 19 - Nov 9, all seen (Q13/Q19 overlap), so
  DISCOVERY ONLY. Script research/code/r22/jj22.py, output jj22_results.txt.
  - JJ1 NBA pin_solo v2.6 ported (Pinnacle no-vig 2+ pt move, same line both reads, Hard Rock at or better than Pinnacle's new fair, B/C
    reads, -200..+200, other books ignored): 33 bets 13-20 -8.28u ROI -25.1% [90% CI -52,+3], CLV +3.9% (n33). Overs 2-7 n9, unders 11-13
    n24; 30 of 33 fire at 90 min off the 1 PM read. Both halves negative (Oct -2.41u n18, Nov -5.87u n15).
  - JJ2 overlap with the Record: 6 same pick (2-4), 0 opposite, 27 new: 11-16 -5.55u (-20.5%). Record Oct 19+ 33-29 +3.83u (n62, 2.8/night);
    Record OR JJ1 44-45 -1.72u (n89, 4.0/night).
  - JJ3 Pinnacle 2+ moves: 130 in 22 nights (~6/night, 92% between 1 PM and 90 min); Hard Rock lags (< 1 pt) on 66% (n125) and rarely
    catches up by 45 min (7 of 72).
  **Verdict: no. Adding the NBA rule would have turned NHL's +3.83u into -1.72u.** CLV is positive (+3.9%), so the price is not bad; n33
  is small and the CI touches 0, but it matches Q19 (-6.47u n18): Pinnacle's NHL shots moves carry no edge we can see yet. Leave forward
  (Q19 already scores a close variant); no candidate for the Sharp.
  Next: (1) keep Q19 forward; add JJ1 as a forward scorer only if the CEO wants it watched; (2) Q22a-b forward; (3) II3r forward version.

- 2026-11-11 ~8:30 AM ET (Researcher run 26, daily; SHOTS ON GOAL ONLY; books, not players). No key used, no historical odds pull.
  NN1, NN2, NN2f, NN4-NN6 registered and pushed (bc87599d) before any test ran. History bundle + the h2h addon (one multi-book moneyline
  snapshot a day, 5:30 PM ET) extracted to scratch; lockbox not read. A "rare / off-ladder Hard Rock price" idea was dropped before
  registering: Hard Rock's -45 shots prices are a strict 5-cent ladder (112 pairs), so it would repeat the price-band and hold tests.
  Scripts research/code/r26/nn_hist.py (output nn_hist_results.txt) and research/code/r26/score_nn.py (forward, now in run_all.sh -> research/fwd/nn.md).
  - NN1 Hard Rock's team shots lean vs what the sides market (moneyline) explains (history, 634 games with a snapshot before the -45 read):
    fade -3.7% n3,254 [-6.6,-0.7], follow -8.8% n3,251; every fold negative. The props desk's lean is not a mistake vs the sides market.
  - NN2 Hard Rock's own moneyline >= 2 pts off the other books, carried to its shots props (history): only 41 lines all season (Hard Rock
    copies the moneyline market); -10.2% / -4.2%. Failed, too rare to matter.
  - NN2fa-b same forward (data/featured), NN4 exchange (novig/prophetx) steam >= 3 pts with Hard Rock unchanged, NN5 whole market moves
    >= 2 pts with Hard Rock stale, NN6 soft books move alone -> fade toward the sharps (all forward, judged from tonight). Seen-night code
    check only, NOT a result: NN2f -9.0% / -8.6% n42; NN4 3-8; NN5 2-4; NN6 1-0. Between our reads Hard Rock almost always moves when the
    market moves, so the stale-price events are rare (~1 a night).
  - Forward re-score (run_all.sh, 23 nights Oct 19 - Nov 10; clone unshallowed): Q1a +2.2% n875; Q1b +4.2% n655 [-1,+10] p .11 CLV +3.5%
    (still fading); Q1g +6.1% n551 p .068; Q1k Pinnacle +3.9% n628. Q6a (A read) +5.6% n420, Q6b (B/C) -5.2% n302. **Q24 (clean 1 PM test)
    after 2 nights: 29 bets -13.2% [-37,+14]** (night 1 +15.8% n10, night 2 bad). LL (judged from Nov 9): LL5 exchanges as fair +26.2% n24,
    LL1f fade +13.1% n74 / follow -27.5% n72, rest n <= 29. MM (from Nov 10): all n <= 12.
  4 historical variants (~0.2 false positives expected), all-time 522; forward 65 (5 new). Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Hard Rock's shots props agree with its own and the market's moneyline, and its
  moneyline copies the market; the only open price signals are forward and small (Q24, LL5, MM2). Picks are paused to Nov 15; the reads
  keep running, so forward tests keep accruing.
  Next: (1) LL5 / MM2 / NN4 forward (exchanges and sharps as the fair) to size them; (2) Hard Rock vs the soft books only at 1 PM (does Q24's
    1 PM gap come from Hard Rock copying DK/FD late?), registered before looking; (3) if the CEO can get a historical key: 3 shots reads a
    game (1 PM, -90, -45) with Pinnacle + exchanges for ~100 Nov-Feb games (~30 credits a game, ~3,000 credits) to test the move ideas in history.
- 2026-11-10 ~8:20 AM ET (Researcher run 25, daily; SHOTS ON GOAL ONLY; books, not players). No key used, no historical odds pull.
  MM1-MM5 registered and pushed (5024f9ca) before any test ran. History bundle extracted to scratch; lockbox not read. A history test of
  Hard Rock line shifts 1 PM -> 45 min was dropped before registering: only 17 of 1,964 player pairs changed line in 2025-26.
  Scripts research/code/r25/mm_hist.py (output mm_hist_results.txt) and research/code/r25/score_mm.py (forward, now in run_all.sh -> research/fwd/mm.md).
  - MM1 team-wide shading (history: Hard Rock leaning a whole team's shot props over or under vs its usual price at that line): fade -5.1%
    n4,293 [-7.7,-2.8], follow -8.0% n4,291; every fold negative both ways. Hard Rock's team-level lean is not a mistake we can fade or follow.
  - MM2a-b sharp books (Pinnacle + exchanges + lowvig) vs soft books (DK/FD/MGM/ESPN/BetOnline) split >= 3 pts, bet Hard Rock toward the
    sharps (forward, judged from tonight). Seen-night code check only, NOT a result: +20.1% n31 / +23.3% n20. Rare (~1.5 a night): it will
    take months to reach n 300.
  - MM3a-b a B gap that Hard Rock leaves unchanged to C (forward). Seen: persist -9.1% n141; confirm (books move toward it) n1.
  - MM4 game total moves >= 0.15 goals A -> C (from data/featured) while Hard Rock's props stay put (forward). Seen Nov 3-9: +16.7% n13.
  - MM5a-b Hard Rock moves a player's main line A -> C (forward). Seen: follow -15.6% n136, fade -3.2% n124.
  - Forward re-score (run_all.sh, 22 nights Oct 19 - Nov 9; clone unshallowed): Q1a +2.4% n831; Q1b +5.1% n627 [-1,+11] p .075 CLV +3.5%;
    Q1g +7.2% n528 p .05; Q1k Pinnacle +4.5% n600. Q1b by read: A +15.2% n356, B/C -8.1% n271. Q6a +7.0% n389, Q6b -6.4% n289. Q16a +13.4%
    n150, Q16b +4.5% n152. Q20a +2.0% n105. Q21a +15.7% n65. Q22a +27.5% n38. Q19 forward 3-6, Q13 3-9. **Q24 (clean 1 PM test) night 1
    (Nov 9, picks paused but reads ran): 10 bets +15.8%** (far from n 300). LL (run 24) night 1: all n <= 21, nothing to read yet.
  2 historical variants (~0.1 false positives expected), all-time 518; forward 60 (7 new). Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Hard Rock's team-level lean is priced in, its 45-min gaps that it refuses to
  fix lose (-9.1%), and following its own line moves loses. The 1 PM gap (Q24) is still the only price signal alive; it is now being
  scored clean. Picks are paused to Nov 15, but the reads keep coming, so all forward tests keep accruing.
  Next: (1) MM2 (sharp vs soft split) and MM4 (total moves) forward to size them; (2) at 1 PM, does Hard Rock's price move toward the
    sharp books or the soft books by 90 min (who Hard Rock copies), registered before looking; (3) Q24 by sharp-soft agreement at 1 PM.
- 2026-11-09 ~8:30 AM ET (Researcher run 24, daily; SHOTS ON GOAL ONLY; first run under Matt's "books, not players" focus). No key used, no
  historical odds pull. LL1-LL6 registered and pushed (252712ee) before any test ran. History bundle extracted to scratch; lockbox not read.
  Scripts research/code/r24/ll_hist.py (output ll_hist_results.txt) and research/code/r24/score_ll.py (forward, now in run_all.sh -> research/fwd/ll.md).
  - LL1 Hard Rock's own price move 1 PM -> 45 min (history, 1,103 same-line pairs Nov-Feb): follow -12.3% n105, fade -2.7% n106; big moves
    (>= 3 pts) follow -37.5% n20, fade +19.4% n21 p .18 (11 in Nov). Hard Rock rarely moves its own shots price (~10% of lines); far too few to judge.
  - LL2 hold shape (history): Hard Rock's shots hold is a template (6.5-7.5% on 80% of lines), so high/low-hold cuts carry no information:
    -5.5% to -11.0% at n 1,171-2,424, every fold negative but one. Failed.
  - LL1f / LL3a-b / LL4a-b / LL5 / LL6 (forward, judged from tonight, nights >= Nov 9; bar n300, p < .00094). Seen-night code check only,
    Oct 19 - Nov 8, NOT a result: LL1f follow -9.0% n1,022 / fade -7.7% n1,044 (HR's A->C move alone tells nothing); LL3 gap with books
    agreeing (spread <= 4 pts) +0.3% n167 vs disagreeing +5.4% n187; LL4 Hard Rock moves while the books stay put: fade -12.8% n284, follow
    -6.5% n280; LL5 exchanges (novig/prophetx) as the fair, EV >= 2% +0.7% n348; LL6 Hard Rock line below/above the books' main line -2.3% n149.
  - Forward re-score (run_all.sh, 21 nights Oct 19 - Nov 8; clone unshallowed): Q1a +1.8% n810; Q1b +4.7% n610 [-1,+10] p .09 CLV +3.5%
    (still fading: +13.4% at n312); Q1g +6.9% n516 p .059; Q1k Pinnacle +3.7% n585. Q1b by read: A (1 PM) +15.1% n346, B/C -9.1% n264.
    Q6a (A) +6.7% n375, Q6b (B/C) -7.8% n282. Q16a +13.3% n140; Q16b (flag 1 PM, bet 90 min) +3.8% n144. Q20a -0.5% n96, Q20b +33.1% n31.
    Q21a +15.7% n55, Q21b +5.0% n26. Q22a +29.0% n31. Q23a 6-5, Q23b 8-5. Q12 5-17 -56% n22; Q19 forward 3-6; Q13 3-9. Q24 0 bets (starts tonight).
  8 historical variants (~0.4 false positives expected), all-time 516; forward 53. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Hard Rock's shots hold is a fixed template and its own price moves between 1 PM and
  45 min are rare and uninformative in history. The only price signal still alive is the 1 PM gap vs the other books (Q1b at A, now cleanly
  tested as Q24 from tonight); at the 90/45-minute reads the product bets, every gap cut is now negative (-9.1% n264).
  Next: (1) LL3b (loose books) and LL5 forward to n 300; (2) at 1 PM, which book is furthest from Hard Rock (Pinnacle, the exchanges, DK/FD)
    and does the 1 PM gap close toward that book by 90 min (register before looking; score on Q24 nights); (3) Hard Rock's 1 PM template
    prices (identical price pairs across a game) vs bespoke prices, forward.
- 2026-11-08 ~8:15 AM ET (Researcher run 23, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. KK1-KK3 registered and pushed
  (87a4a5c6) before any test ran; JJ1-JJ3 (registered by run 22 on Nov 6, which logged no test and no LOG entry) tested exactly as registered.
  No run on Nov 7. Free NHL stats REST skater summary + realtime per-game logs (r23/fetch23.py, Feb 28 cut-off) fetched to scratch; lockbox
  not fetched. Script research/code/r23/kk23.py, output kk23_results.txt. 10,413 graded Nov-Feb lines.
  - JJ1 mean vs median (average propped up by big nights): -12.2% n343 to -17.5% n108; JJ1r UNDER -9.7% n1,978, every fold negative.
  - JJ2 opponent possession (its shots FOR): -13.6% n404 to -17.7% n271; JJ2r UNDER vs high-possession teams -11.3% n843.
  - JJ3 retail hit rate ("8 of last 10") vs tonight's line: -7.5% n734 to -12.5% n274; JJ3r UNDER on 8+/10 -2.0% n785 p .69.
  - KK1 point streak without shot form (public chases points): -7.0% n308 to -12.6% n91; KK1r UNDER -1.4% n407 [-9.4,+6.5] p .61, folds
    +5.5/-1.4/-6.5/-10.3 (fading). Best cell today, still negative.
  - KK2 opponent's home/road split in shots allowed: -12.3% n293 to -19.8% n168; KK2r OVER -5.7% n383, every fold negative.
  - KK3 opponent giveaways/takeaways: -16.5% n175, -14.9% n55; KK3r OVER -45.2% n23 (the +3/game cut is rare).
  - Forward re-score (run_all.sh, 20 nights Oct 19 - Nov 7; clone unshallowed): Q1a +3.1% n779 p .14; Q1b +5.8% n590 [-0,+12] p .051 CLV
    +3.6% (bar .0033 missed; it was +13.4% at n312); Q1g +8.5% n500 p .026 (missed); Q1c +5.1% n427; Q1h +7.4% n361; Q1k Pinnacle +5.4% n565;
    Q1l +8.0% n337; Q1m +4.4% n69. Q1b read A +14.3% n342 [+7,+21] vs B/C -5.9% n248 (descriptive split, seen). Registered A-read cuts:
    Q6a +6.7% n365 p .085; Q15a +3.4% n145; Q16a (A unders) +11.2% n136 p .066; Q21a (A, late puck) +13.1% n53, Q21b -1.4% n24; Q22a (A,
    Pinnacle agrees) +21.0% n27, Q22b +12.4% n5; Q20a (A + product guard) -0.5% n96, Q20b +25.7% n27. B/C cuts: Q6b -4.5% n261; Q15b -18.7%
    n94; Q16b (flag A, bet at 90 min) +1.7% n140; Q18b -32.9% n42. Q8a-c -9.5% / -3.2% / +5.6%. Q9a-c -3.0% / +4.4% / +21.1% n38. Q10 +10.0%
    n44. Q11a +2.9%, Q11b +6.0%. Q12 (>= 5% vs Pinnacle at C) -61% n20. Q13 3-9 n12; Q19 forward 2-5 n7. Q17a +0.6% n72, Q17c -6.7% n149.
    Q23a/b (11F/7D forwards OVER) 3-2 n5 (first nights). Q2a/b 0 bets.
  24 historical variants (~1.2 false positives expected), all-time 508; forward 44. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Skewed averages, opponent possession, hit-rate streaks, point streaks, home/road
  defensive splits and opponent puck security are all inside Hard Rock's price. For today's Sharp review (Q1b/Q1g held from Nov 2): every Q1
  cut has slipped further below its bar; the only part still positive is the 1 PM read (+14.3% n342), which the product cannot bet, and the
  90/45-minute reads it does bet are now -5.9% n248. Flagging at 1 PM and betting at 90 min (Q16b) is +1.7% n140: the gap does not survive.
  Next: (1) forward: Hard Rock shots line vs the game total implied by Hard Rock/Pinnacle totals in data/featured (from Nov 3), team share
    x total, registered before looking; (2) Q21a/Q22a to n 150 to see if the 1 PM gap is a late-game / Pinnacle-agrees gap; (3) defence-pair
    partner shot share from shift charts (D-men paired with a high-volume partner), history.
- 2026-11-05 ~8:15 AM ET (Researcher run 21, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. II1-II3 + forward Q22a-b registered
  and pushed (573a981) before any test ran. Free NHL stats REST skater per-game logs (r14/fetch14.py, Feb 28 cut-off) fetched to scratch;
  lockbox not fetched. Script research/code/r21/ii21.py, output ii21_results.txt. 10,413 graded Nov-Feb lines.
  - II1 teammate return (a 2+ SOG/game teammate back after 2+ missed games; his own form inflated during the absence): -10.4% n290 to -2.2%
    n26; II1r UNDER -12.1% n124. The book already prices the returner back in.
  - II2 streakiness x form (streaky shooters' hot runs persist?): -10.5% n222, +19.0% n13 (noise); II2r OVER on streaky hot shooters -14.0%
    n260 [-24,-4]. Hot streaks are priced; if anything they revert.
  - II3 11 forwards / 7 D lineups (3.8% of lines): -6.6% n379 to -15.3% n77; II3r OVER on 16+ min forwards +4.0% n244 [-4,+13] p .22, folds
    +4/-15/+13/+25. The only positive cell today, under n 300 and far from a bar: no lockbox look. Watch item only.
  - Forward re-score (run_all.sh, 17 nights Oct 19 - Nov 4; clone unshallowed): Q1a +3.5% n637 p .16; Q1b +7.9% n474 [+2,+14] p .0135 CLV
    +3.5% (bar .0033 missed; Nov 4 -3.4u n13; third straight slip); Q1g +10.8% n400 p .008 (missed); Q1c +8.5% n341 p .03; Q1h +11.3% n286;
    Q1k Pinnacle +7.2% n470 (CLV +1.3%); Q1l +10.9% n273; Q1m +12.8% n55. Q1b read A +15.7% n274 vs B/C -2.8% n200; unders +10.5% n386,
    overs -3.6% n88. Q6a/b/c +3.7% n281 / +0.4% n203 / +6.0% n389. Q8a-c -13.0% / -1.2% / +5.7%. Q9a-c -0.3% / +1.7% / +12.7% n30. Q10 +5.0%
    n38. Q11a +5.7% n107, Q11b +9.8% n234. Q12 (>= 5% vs Pinnacle at C) -50% n12. Q13 2-6 n8. Q15a +4.9% n93, Q15b -16.4% n60. Q16a +7.2%
    n72, Q16b (flag 1 PM, bet at 90 min) +0.2% n79. Q17a -2.5% n21, Q17c -5.5% n85. Q18a -7.3% n23, Q18b -25.2% n16. Q19 forward 1-2.
    Q20a -7.4% n42, Q20b +27.1% n13. Q21a +15.7% n5, Q21b -5.4% n4 (first night). Q2a/b 0 bets. New Q22a-b (Q1b at 1 PM, Pinnacle agrees vs
    disagrees) start tonight; seen-night code check (not a result): agrees +20.2% n143, disagrees +29.5% n27, no Pinnacle 105.
    The queued "Hard Rock line age" idea was dropped before registration: the feed's last_update is just the poll time (median 0.5 min).
  12 historical variants (~0.6 false positives expected), all-time 484; forward 42. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Returning teammates, streaky form and 11F/7D lineups are inside Hard Rock's price
  (11F/7D forwards lean over a hair, n too small). Forward: Q1b keeps fading (+13.4% at n312 -> +7.9% at n474); what it has is still the
  1 PM read only (+15.7% n274), and the B/C reads the product bets are now negative (-2.8% n200). Q16b (move the flag to 90 min) is flat.
  Next: (1) Q22a-b forward (does Pinnacle agreement sort the 1 PM gap?); (2) a forward version of II3r (11F/7D from lineup_history at B/C,
    registered before looking); (3) Q21a-b to size the late-game share of the 1 PM gap.
- 2026-11-04 ~8:30 AM ET (Researcher run 20, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. HH1-HH3 + forward Q21a-b registered
  and pushed (3e76dea) before any test ran. Free NHL api-web play-by-play with blocker ids (r20/fetch20.py, 945 games Oct 7 - Feb 28) and stats
  REST skater per-game logs (r14/fetch14.py, Feb 28 cut-off) fetched to scratch; lockbox not fetched. Script research/code/r20/hh20.py, output
  hh20_results.txt. 10,413 graded Nov-Feb lines.
  - HH1 short last game (TOI < 60% of his norm, now playing): T=.01 -7.1% n295 to -23.1% n94 (all Nov); HH1r OVER -52% n8. Only 8 such lines
    exist: players who leave early mostly miss the next game or get no Hard Rock line. Nothing to use.
  - HH2 shooting lanes (his blocked share x opponent's blocking): -14.0% n203 to +23.6% n16 (Nov only); HH2r OVER for lane-blocked shooters vs
    teams that don't block -6.7% n285 p .90, folds -26/+16/-4/-16. Inside the price.
  - HH3 opponent off a 3+ goal loss: -8.3% n194 / -9.7% n128; HH3r UNDER -6.2% n1,973 [-9.8,-2.3], every fold negative. No tightening effect.
  - Forward re-score (run_all.sh, 16 nights Oct 19 - Nov 3; clone unshallowed): Q1a +4.1% n621 p .11; Q1b +8.8% n461 [+3,+15] p .010 CLV
    +3.4% (bar .0033: missed, slipping since Nov 2: Nov 3 72 bets -2.1u); Q1g +11.6% n390 p .0045 (missed); Q1c +9.9% n330 p .013 (n past 300,
    p misses); Q1h +12.8% n277; Q1k Pinnacle +8.2% n458 (CLV +1.3%); Q1l +12.5% n266; Q1m +12.8% n55. Q1b read A +16.0% n265 vs B/C -0.8%
    n196; unders +11.8% n375, overs -4.1% n86. Q6a/b/c +3.8% n270 / +2.0% n198 / +6.8% n376. Q8a-c -11.0% / +1.1% / +5.6%. Q9a-c +1.7% /
    +0.7% / +12.7% n30. Q10 +6.4% n36. Q11a +5.7% n107, Q11b +12.0% n223. Q12 (>= 5% vs Pinnacle at C) 3-9 -6.0u n12. Q13 1-6 -5.1u n7.
    Q15a +3.9% n87, Q15b -8.8% n55. Q16a +9.3% n64, Q16b (flag 1 PM, bet at 90 min) +0.9% n71. Q17a -8.2% n16, Q17c -0.6% n77. Q18a +2.8%
    n17, Q18b -7.9% n13. Q19 forward 0-2. Q20a (1 PM + product guard) -6.8% n34, Q20b (guard vetoes) +18.1% n12: first night only.
    Q2a/b 0 bets. New Q21a-b (Q1b at 1 PM split by hours to puck) start tonight; seen-night code check (not a result, registered before it
    ran): puck >= 6.5 h after the 1 PM read +26.4% n148, < 6.5 h +2.9% n117.
  12 historical variants (~0.6 false positives expected), all-time 472; forward 40. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Short last games, shooting lanes and post-blowout opponents are inside Hard Rock's
  price. Forward: every Q1 cut now misses its bar; the edge keeps shrinking toward the 1 PM read on late games (seen, so only Q21 can say), and
  the B/C reads the product bets are flat (-0.8% n196). Q16b (move the 1 PM flag to the 90-min price) is now +0.9% n71: the gap does not
  survive to B so far.
  Next: (1) Q21a forward (is the 1 PM gap a late-game gap?); (2) Q20a forward (does it survive the guard?); (3) a forward test of Q1b unders
    at A by Hard Rock line age (minutes since Hard Rock last changed the price), registered before looking.
- 2026-11-03 ~8:15 AM ET (Researcher run 19, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. GG1-GG3 + forward Q20a-b registered
  and pushed (f4cbe9d) before any test ran. Free NHL api-web play-by-play for all 945 games Oct 7 - Feb 28 (r17/fetch17.py) and player
  birth dates (r19/fetch19.py) fetched to scratch; lockbox not fetched. Script research/code/r19/gg19.py, output gg19_results.txt.
  - GG1 extra-attacker shooter (his share of the team's 6-on-5 SOG) x chance of trailing (moneyline): -10.0% n83 to -14.9% n287; GG1r OVER
    for big 6-on-5 shooters on underdogs (pw <= .40) -3.9% n283 p .75. The book already knows who gets the empty-net shots.
  - GG2 overtime role (his share of team OT SOG) x chance of OT: -2.2% n267 to -10.0% n148; GG2r OVER for OT regulars in coin-flip games
    -11.4% n716, every fold negative.
  - GG3 age x back-to-back: -8.4% n448 to +10.6% n38 (Nov only); GG3r UNDER on 33+ year-olds on the second night +3.2% n294 [-7,+13] p .30,
    folds +9.7/+9.3/-2.2/-10.6 (fading). Under n 300 and nowhere near a bar: no lockbox look.
  - Forward re-score (run_all.sh, 15 nights Oct 19 - Nov 2; clone unshallowed): Q1a +5.5% n534 p .07; Q1b +11.0% n389 [+5,+18] p .0035
    CLV +3.4%: after a flat Nov 2 it now just MISSES its registered bar (.0033); Q1g +13.2% n331 p .0045: misses again. Q1b read A +19.4%
    n219 vs B/C +0.2% n170. Q1c +12.6% n276; Q1h +14.3% n232; Q1k Pinnacle +8.9% n410 (CLV +1.2%); Q1l +14.4% n234; Q1m +16.2% n48.
    Q11a +6.9% n84, Q11b +15.1% n192. Q12 (Pinnacle gap at C) -14.7% n7. Q13 -73% n7; Q19 0 forward bets (all-night lookback -34% n15).
    Q15a +14.9% n51, Q15b -19.2% n37. Q16a +15.4% n26, Q16b +15.5% n28. Q17a -21.6% n5, Q17c +2.4% n17. Q18a 0, Q18b 1 bet (lost).
    Q2a/b 0 bets. New Q20a-b (Q1b at 1 PM with the product's own guard vs guard-vetoed) start tonight; seen-night code check (not a
    result): guard passes +21.8% n167, vetoed +11.8% n52. Scorer research/code/r19/score_q20.py added to run_all.sh.
  12 historical variants (~0.6 false positives expected), all-time 460; forward 38. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** 6-on-5 deployment, OT deployment and age on back-to-backs are inside Hard Rock's
  price. Q1b/Q1g slipped just under their bars; for the Nov 8 Sharp review: the 1 PM read still carries the whole edge (+19% n219), the
  B/C reads the product bets are flat (+0.2% n170).
  Next: (1) Q20a forward (does the 1 PM gap survive the product's guard?); (2) Q16b to n 300; (3) Q1b at A split by hours to puck
    (early afternoon slate vs late west games), registered before looking.
- 2026-11-02 ~8:45 AM ET (Researcher run 18, daily; SHOTS ON GOAL ONLY). **CANDIDATE FOR SHARP: forward Q1g (a stricter cut of Q1b, same caveat).**
  - Rule (registered 2026-10-19, run 5, unchanged): at any Hard Rock read (1 PM A, 90-min B, 45-min C) with >= 4 other books, bet the Hard Rock
    shots side whose EV vs the median of the other books' proportional no-vig fair is >= +1.0%, price -200 or better, first qualifying read
    per side, before puck. n 326 graded (91 games, 14 nights Oct 19 - Nov 1), 186-140, +46.5u, ROI +14.3%, 90% CI +5.7..+22.6% (game-
    clustered, 20k), one-sided p .0029 (registered bar .05/15 = .0033: met; strict .05/36 = .0014: not met), mean CLV +3.4%. Folds = nights:
    13 of 14 positive (Oct 30 -14% n5); leave-one-night-out +11.7..+15.6%. Placebo: same lines random side -6.1% (0/2000 >= actual); random
    326 of 3,285 priced sides -7.4% (0/2000). Walk-forward/lockbox: n/a (live-only, judged on the forward bar per RESEARCH.md).
  - Caveat (decisive for the product): read A +22.7% n192, B +6.0% n103, C -10.4% n31; B/C together +2.2% n134, p .40. The product picks only
    at B/C, so this adds nothing usable today beyond Q1b's open timing question. Unders +19.5% n265, overs -8.5% n61. Mean EV +3.2%: plan on
    ~+3%, not +14%. Script research/code/r18/check_q1.py (QVAR=Q1g), output check_q1.txt.
  - FF1 Florida local bias (FLA/TBL players): best T=.02 +25.1% n19 / T=.03 +33.2% n10 (Nov only, noise); FF1r UNDER on FLA/TBL players -8.3%
    n679 [-14.7,-2.0]. Hard Rock does not shade the home teams' shots overs enough to matter.
  - FF2 national TV game (ESPN/TNT-type US showcase; Canadian national): -4.6% n20 to -11.0% n118; FF2r UNDER in US national games -10.5%
    n1,184, every fold negative. No showcase shading.
  - FF3 penalty-kill burden (PK-heavy players vs opponents that draw lots of power plays): -9.8% n221 to -23.1% n46; FF3r UNDER -14.3% n391,
    every fold negative.
  - FF4 last-change matchup (road top forwards hunted by the home shutdown pair): -9.1% n246 to -16.4% n60; FF4r UNDER on road forwards
    with expected TOI >= 19 min -2.5% n1,059 [-7.3,+2.4], p .80. The road effect is ~0; home top forwards lean over a hair.
  - Forward re-score (all scorers, 14 nights Oct 19 - Nov 1; clone unshallowed): Q1a +6.0% n519 p .055 (bar not met); Q1b +12.0% n381
    [+5,+18] p .0012 (20k) CLV +3.4%, still over its .0033 bar (Nov 1 +15.4% n14); Q1b by read A +19.1% n217 vs B/C +2.6% n164 (p .34);
    unders +14.4% n310, overs +1.5% n71. Q1c +13.2% n270 p .0065; Q1g above; Q1h +15.4% n228 p .003; Q1k Pinnacle +9.2% n398 p .03 (CLV
    +1.3%); Q1l +14.8% n228; Q1m +18.7% n47. Q6a/b/c +5.5% n208 / +5.2% n158 / +8.7% n294. Q8a-c -3.7% / -3.8% / +9.6%. Q9a-c +6.3% n157 /
    +0.3% n87 / +10.9% n23. Q10 +6.4% n36. Q11a +9.1% n79, Q11b +14.9% n191 p .009. Q16a +12.0% n24, Q16b (flag 1 PM, bet at 90 min) +14.1%
    n27. Q17a -21.6% n5, Q17b 0, Q17c +35.9% n9. Q2a/b 0 bets. New Q18a-b (Q1b unders on 1.5 at A vs B/C) start tonight, 0 bets.
  16 historical variants (~0.8 false positives expected), all-time 448; forward 36. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing new passed in history; forward Q1g now meets its registered bar but lives at the 1 PM read like Q1b.** Florida bias,
  national TV, penalty-kill load and last-change matchups are inside Hard Rock's price (448 variants with free data). The Sharp's question is
  still timing: the gap is a 1 PM, under-side gap and the B/C reads the product uses are ~break-even (+2-3%, n 134-164).
  Next: (1) Q16b to n 300 (does the 90-min price keep the 1 PM edge? +14.1% n27 so far); (2) Q18a-b forward; (3) register a forward test of
    Q1b at A with the product's own guard (model must not disagree), to see whether the 1 PM gap survives the guard, before looking.
- 2026-11-01 ~8:30 AM ET (Researcher run 17, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. EE1-EE3 + forward Q17a-c registered
  and pushed (99edae1) before any test ran. Free NHL api-web play-by-play (with faceoffs) for all 945 games Oct 7 - Feb 28 fetched to scratch
  (r17/fetch17.py; lockbox not fetched). Script research/code/r17/ee17.py, output ee17_results.txt. 10,413 graded Nov-Feb lines.
  - EE1 faceoff possession (team FO% vs opponent's, last 20): best T=.02 -16.3% n121; EE1r OVER on faceoff-advantage teams -7.1% n1,697,
    3 of 4 folds negative. Winning draws is already in the shot numbers.
  - EE2 team-level residual vs Hard Rock's own number (his team's / the opponent's opponents' recent overs minus fair): -8.4% n127 to -16.8%
    n53; EE2r OVER vs defences that opponents have lately beaten Hard Rock against -5.4% n1,161, every fold negative. No team-level lag.
  - EE3 opponent miss-inducement (defences that push shots wide) x shot volume: -7.8% n228 to -12.1% n137; EE3r UNDER -6.2% n471. The weight
    even points the other way (volume shooters vs such defences lean over), tiny.
  - Forward re-score (all scorers, 13 nights Oct 19-31; clone unshallowed): Q1a +6.4% n497 p .045 (bar not met); Q1b +11.9% n367 [+6,+19]
    p .0015, CLV +3.5% (still under its .0033 bar, but slipping: Oct 31 +2.8% n45); Q1b by read A +19.1% n210 vs B/C +2.2% n157; unders
    +15.1% n301 vs overs -3.1% n66. Q1c +13.7% n262 p .005; Q1g +13.9% n313 p .0045 (n past 300, p misses .0033); Q1h +16.1% n220; Q1k
    Pinnacle +9.3% n380 p .032 (CLV +1.3%); Q1l +16.0% n219; Q1m +22.2% n44. Q6a/b/c +6.0% n196 / +5.7% n148 / +10.2% n278. Q8a-c -1.1% /
    -4.2% / +10.3%. Q9a-c +9.6% n142 / -2.2% n81 / +7.0% n22. Q10 +12.6% n34. Q11a +9.6% n77, Q11b +15.4% n185 p .008. Q15a +10.3% n45,
    Q15b -10.1% n29. Q16a +14.2% n18, Q16b (flag 1 PM, bet at 90 min) +8.3% n21. Q2a/b 0 bets. New Q17a-c start tonight (0 bets; seen-night
    code check, not a result: lead >= 60 min +19.0% n63, 0-60 +22.9% n41, after first confirmation +8.4% n263).
  12 historical variants (~0.6 false positives expected), all-time 432; forward 34. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing new passed.** Faceoffs, team-level misses vs the book and miss-inducing defences are inside Hard Rock's price; history
  with free data stays exhausted (432 variants). Q1b still holds its bar at n367, but its edge keeps living at the 1 PM read and on unders,
  and the B/C reads the product uses are ~break-even (+2.2% n157): the Sharp's timing question is unchanged.
  Next: (1) Q16b to n 300 (can the 90-min price keep the 1 PM edge?); (2) Q17a-c forward (does the gap close at goalie news?); (3) a forward
    test of Q1b unders on line 1.5 only at A vs B/C, registered before looking at that cell.
- 2026-10-31 ~8:30 AM ET (Researcher run 16, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. DD1-DD4 registered and pushed
  (f6efeeb) before any test ran. Free NHL api-web play-by-play + right-rail (referees, head coaches) for all 945 games Oct 7 - Feb 28 fetched
  to scratch (r16/fetch16.py; lockbox not fetched). Script research/code/r16/dd16.py, output dd16_results.txt. 10,413 graded Nov-Feb lines.
  - DD1 referee crew x power-play share: best T=.03 -2.4% n178; DD1r OVER for PP-heavy shooters with a whistle-happy crew -31.2% n64.
    The crew x PP weight is NEGATIVE every fold: a penalty-prone crew does not help PP shooters at Hard Rock's price.
  - DD2 score-state sensitivity (his share of team shots rises when trailing) x moneyline game script: -7.6% n145 to -23.8% n32; DD2r OVER
    (trailing-push shooters on underdogs, pw <= .42) +3.3% n269 [-5.6,+12.1] p .26, folds -12.5/+17.5/+5.5/+24.2. Under n 300 and nowhere
    near a bar: not a candidate, no lockbox look.
  - DD3 rebound environment (opponent's rebound shots allowed, own team's rebound rate): -10.5% n180 to +0.1% n87; DD3r OVER vs leaky-rebound
    opponents -10.8% n1,213, every fold negative.
  - DD4 new head coach: only one mid-season change in the window (CBJ), 72 lines; DD4r -11.8% n72. Too small to mean anything.
  - Forward re-score (all scorers, 12 nights Oct 19-30; clone unshallowed): Q1a +7.2% n436 p .042 (bar not met); Q1b +13.1% n322 [+6,+20]
    p < .001, mean CLV +3.4% (still over its bar); Q1c +16.3% n233 p .0005; Q1g +14.9% n270; Q1h +18.4% n193; Q1k Pinnacle +10.3% n334;
    Q1m +29.1% n39. Q6a/b/c +6.2% n171 / +8.6% n112 / +9.7% n233. Q8a-c +4.8% / +0.5% / +10.5%. Q9a-c +13.9% n106 / -1.1% n61 / -4.6% n17.
    Q10 +12.6% n34. Q11a +10.1% n69, Q11b +18.9% n164 p .003. Q15a +5.3% n33, Q15b +15.8% n12. Q16a 3 bets -41%, Q16b 4 bets -7.3%
    (one 3-game night). Q2a/b 0 bets. Oct 30 was a 3-game night: Q1b moved +13.4% -> +13.1%.
  16 historical variants (~0.8 false positives expected), all-time 420; forward 31. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing new passed.** Referees, score-state roles, rebound control and coaching changes are all inside Hard Rock's price; history
  with free data stays exhausted (420 variants). Q1b (run 15 candidate) still holds at n322; the open question for the Sharp is still timing
  (Q16a-b need weeks).
  Next: (1) Q16b to n 300 (can the 90-min read keep the 1 PM edge?); (2) register forward: Q1b split by minutes from the read to the first
    goalie confirmation; (3) Q1c to n 300 (~Nov 4-5).
- 2026-10-30 ~8:20 AM ET (Researcher run 15, daily; SHOTS ON GOAL ONLY). **CANDIDATE FOR SHARP: forward Q1b.**
  - Rule (registered 2026-10-19, run 5, unchanged): at any Hard Rock read (1 PM A, 90-min B, 45-min C) with >= 1 other book, bet the Hard Rock
    shots side whose EV vs the median of the other books' proportional no-vig fair is >= +1.0%, price -200 or better, first qualifying read
    per side, before puck. n 312 graded (74 games, 11 nights Oct 19-29), 181-131, +41.8u, ROI +13.4%, 90% CI +6.2..+20.5% (game-clustered,
    20k), one-sided p .0011 (registered bar .05/15 = .0033; also under the strict .05/29 = .0017), mean CLV +3.4% (> 0). Folds = nights:
    10 of 11 positive (Oct 20 -0.9% n45); leave-one-night-out +11.1..+15.8%. Placebo: same lines random side -6.5% (0/2000 >= actual);
    random 312 of all 2,624 priced sides -7.3% (0/2000). Walk-forward/lockbox: n/a (live-only idea, judged on the forward bar per RESEARCH.md).
  - Caveats the Sharp must weigh: (1) the edge sits at the 1 PM read: A +20.2% n188 vs B/C +3.2% n124 (p .35); the product picks only at
    B/C today. (2) Unders +16.3% n260, overs -1.3% n52. (3) Realised ROI is ~4x the mean EV (+3.45%): luck on top; plan on ~+3%, not +13%.
    (4) 11 early-season nights. (5) Lines 1.5 +12.8% n181, 2.5 +17.5% n104, 3.5 +1.2% n27; 1-3 books +2.1% n47 vs 4+ books +15%.
    Code check of new Q16b on the SEEN nights (descriptive, not a result): flag at 1 PM, bet at the 90-min price +12.6% n173 p .021, so much of
    the 1 PM edge may still be there at B. Script research/code/r15/check_q1b.py, output check_q1b.txt.
  - CC1 slate size: best T=.01 -10.7% n204; UNDER on 11+ game slates -9.5% n4,086, every fold negative. Small stable weight: Hard Rock's
    fair is slightly too flat on big slates, but it never beats the book's log loss.
  - CC2 last slate's surprise (league/team over-rate vs fair the night before): -9.3% n206 / +6.4% n35 (Nov only); UNDER after an over-heavy
    slate -11.3% n740. Weights ~0.
  - CC3 team PDO luck (own and opponent): -11.7% n149 to -1.8% n66; OVER on low-PDO teams -9.3% n1,184. Weights ~0.
  - Forward re-score (all scorers, 11 nights Oct 19-29; clone unshallowed): Q1a +7.3% n423 p .043 (bar not met); Q1b above; Q1c +16.3% n229
    p .0015; Q1g +15.4% n265; Q1h +18.5% n191; Q1k Pinnacle +10.3% n327 p .029 (CLV only +1.3%); Q1m +29.1% n39. Q6a/b/c +6.8% n165 /
    +7.9% n105 / +10.9% n222. Q8a-c -0.6% / -2.0% / +13.0%. Q9a-c +14.6% n98 / -0.8% n57 / -8.2% n16. Q10 +12.6% n34. Q11a +10.1% n69,
    Q11b +19.0% n160 p .002. Q15a (Q1c at 1 PM) +8.6% n32, Q15b (B/C) +2.8% n9. Q2a/b 0 bets. New Q16a-b start tonight.
  - Points (Q12-Q14) not scored (this task is shots only; CEO still to give points its own run).
  12 historical variants (~0.6 false positives expected), all-time 404; forward 31. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: one forward candidate (Q1b) for the Sharp; nothing passed in history.** The Sharp's real question is timing: the gap is mostly a
  1 PM, under-side, pre-news gap; Q16a (1 PM unders) and Q16b (flag at 1 PM, bet at B) start tonight to say whether the product can use it.
  Next: (1) Q16b to n 300 (does the B price keep the A edge?); (2) Q1c to n 300 (~Nov 4); (3) a forward test splitting Q1b by minutes
    from the read to the first goalie confirmation, registered before looking.
- 2026-10-29 ~8:15 AM ET (Researcher run 14, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. BB1-BB3 + forward Q15a-b registered
  and pushed (399b42c) before any test ran. Free NHL stats REST skater per-game logs fetched to scratch (r14/fetch14.py; Feb 28 cut-off,
  lockbox not fetched). Script research/code/r14/bb14.py, output bb14_results.txt. 10,413 graded Nov-Feb lines.
  - BB1 team bounce-back after a bad game (lost by 3+, outshot): best T=.02 -14.7% n92; OVER after a 3+ goal loss -3.0% n1,953 [-6.6,+0.4],
    p .92. Small stable weight: a team that outshot its last opponent leans over (+0.05..0.08 std), far below the hold.
  - BB2 streak vs his own Hard Rock number (3+ straight overs/unders): -19.4% n120 to -60% n16; UNDER after 3+ straight overs -3.7% n1,401.
  - BB3 road trip / homecoming: best T=.02 -4.7% n98; UNDER on the 4th+ straight road game -9.3% n963 [-14.5,-4.1], every fold negative.
  - Forward re-score (score_fwd.py + Q6/Q8/Q9/Q10/Q11 scorers, 10 nights Oct 19-28; clone unshallowed): Q1a (Hard Rock >= consensus fair)
    +9.6% n354 [+1,+18] p .025, n now past 300 but p misses its bar (.0033): not a pass; Q1b (EV >= 1%) +14.8% n258 p .001; Q1c (EV >= 2%)
    +18.2% n188 [+9,+28] p .001; Q1k Pinnacle +10.4% n274; Q1m +28.2% n36; mean CLV ~= EV (+2.4..4.2%). Q6a (1 PM) +12.2% n112, Q6b (B/C)
    +9.9% n89, Q6c (unders) +17.0% n165. Q8a-c +17.9% n17 / -5.5% n28 / +20.7% n72. Q9a-c +24.7% n57 / +4.2% n34 / +0.2% n11. Q10 +14.4% n29.
    Q11a (both goalies confirmed) +8.9% n57 p .22; Q11b (not both) +22.3% n131 p .003. Q2a/b 0 bets. Q15a-b (Q1c at 1 PM vs at B/C) start
    tonight, 0 bets. Oct 28 (2 nights' worth of games at 1 PM only) pulled Q1c from +20.4% to +18.2%: still strong, but shrinking toward Q1a.
  - Points (Q12-Q14) not scored: this task's prompt is shots only; RESEARCH.md says points also runs daily, so the CEO should either widen
    this task's prompt or give points its own run.
  12 variants (~0.6 false positives expected); all-time historical 392; forward 29. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Bounce-backs, over/under streaks and road-trip length are all inside Hard Rock's
  price; history with free data stays exhausted (392 variants). Q1a is the first forward test past n 300 and it does NOT clear its bar
  (p .025 vs .0033); Q1b/Q1c (the stricter EV cuts) are the live leads, ~300 by about Nov 4-7.
  Next: (1) Q1b to n >= 300 (~Nov 2) and Q1c (~Nov 6), judged at the forward bar, CLV checked; (2) Q15a vs Q15b from tonight: if the edge sits
  at the 1 PM read the product cannot use it yet (CEO decision on an earlier read); (3) a forward test of Q1c on Pinnacle-present lines only
  vs Pinnacle-absent, registered before looking.
- 2026-10-28 ~8:10 AM ET (Researcher run 13, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. AA1-AA4 + forward Q11a-b registered
  and pushed (9bc8805) before any test ran. Free NHL stats REST skater + goalie per-game logs fetched to scratch (r13/fetch13.py; Feb 28
  cut-off, lockbox not fetched). Script research/code/r13/aa13.py, output aa13_results.txt. 10,413 graded Nov-Feb lines.
  - AA1 player fatigue load (minutes in the last 3 days, 3rd game in 4 nights, heavy last game): best T=.03 -11.8% n238; UNDER on a
    player's 3rd game in 4 nights -7.3% n2,116 [-10.7,-3.8], every fold negative. Tired legs are not an under at Hard Rock's price.
  - AA2 board depth (how many Hard Rock lines the team/game has = trader attention): -14.1% n211 to -25.9% n71; weight ~0.
  - AA3 own goalie (weak/backup own goalie -> trailing -> more shots): -3.3% n1,094 to -4.0% n1,204 (Nov only); OVER when his team starts
    its backup -7.6% n4,036 [-9.9,-5.3]. The weight even points the other way (backup -> slightly fewer shots).
  - AA4 position calibration (book too extreme/flat on defensemen): -8.8% n274; D x book weight -0.03..-0.05 every fold (real, tiny).
  - Forward re-score (score_fwd.py, 9 nights Oct 19-27; clone unshallowed): Q1a (Hard Rock >= consensus fair) +9.0% n332 [-0,+18] p .053;
    Q1b (EV >= 1%) +15.3% n241 [+6,+24] p .0025; Q1c (EV >= 2%) +20.4% n177 [+11,+30] p < .001; Q1k Pinnacle +10.2% n254; Q1m +31.9%
    n35; mean CLV ~= EV (+2.5..4.1%). Q6a (1 PM) +14.9% n98, Q6b (B/C) +5.0% n81, Q6c (unders) +16.3% n147. Q8a-c +42.6% n13 / -21.6% n22
    / +19.8% n60. Q9a-c +20.3% n45 / +1.4% n28 / +31.2% n7. Q10 returners' overs +15.8% n27. Q2a/b 0 bets.
    New Q11 (Q1c by goalie status at the read): both goalies confirmed +10.6% n53 p .20; NOT both confirmed +24.6% n124 [+13,+37] p .002
    (78 of the 124 from the 1 PM read). Fits the idea that Hard Rock's edge-sides appear before news, but n is far below 300.
    Nothing has n >= 300 with p under its bar yet (Q1a n332 has p .053 vs .0033).
  14 variants (~0.7 false positives expected); all-time historical 380; forward 27. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Player fatigue, board depth, own-goalie score effects and position calibration
  are all inside Hard Rock's price. History with free data stays exhausted (380 variants). The live Q1 gap keeps strengthening: Q1c
  +20.4% on 177 bets with CLV matching EV; at ~20 bets/night it reaches n 300 around Nov 3-4.
  Next: (1) Q1c to n >= 300 (~Nov 4), then the Sharp decision is a forward-bar call, not a lockbox one; (2) Q11 split keeps running
  (does the gap live mostly at the 1 PM read before goalies? the product picks only at B/C); (3) a forward Q1c-at-1-PM-only variant
  if the Sharp would consider moving picks earlier, registered before looking further.
- 2026-10-27 ~8:15 AM ET (Researcher run 12, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. Z1-Z4 + forward Q10 registered
  and pushed (3100297) before any test ran. Free NHL stats REST skater summary + realtime logs fetched to scratch (r12/fetch12.py; Feb 28
  cut-off, lockbox not fetched). Script research/code/r12/z12.py, output z12_results.txt. 10,413 graded Nov-Feb lines.
  - Z1 team-level shot form (team's last-5 shots vs its season; opponent's last-5 shots allowed): best T=.03 -12.4% n247; fixed OVER rule
    -3.8% n758 [-9.6,+1.8], p .87. Hard Rock already folds team form into each player's number.
  - Z2 accuracy luck (recent shots-on-target rate above his norm should regress): best T=.02 -2.8% n90; UNDER on the luckiest -4.3% n505
    [-11.2,+3.0]. Recent accuracy partly carries over; nothing to fade.
  - Z3 role instability (ice-time swings): -9.7% n353 to -11.7% n168; weight ~0. The book is no worse on volatile-role players.
  - Z4 stuck line (same integer line 4+ straight games while his volume drifts): -11.0% n223; fixed rule -9.6% n1,716, every fold -8..-11.
    Hard Rock moves the price instead of the line, and does it well.
  - Forward re-score (score_fwd.py, 8 nights Oct 19-26; clone unshallowed first so Q2 lineup events count): Q1a (Hard Rock >= consensus
    fair) +8.8% n269 [-1,+19] p .07; Q1b (EV >= 1%) +12.7% n192 p .024; Q1c (EV >= 2%) +15.6% n140 [+4,+27] p .022; Q1k Pinnacle +9.2%
    n206; Q1m +25.1% n29; mean CLV ~= EV. Q6a (1 PM) +16.5% n65, Q6b (B/C) +3.3% n51, Q6c (unders) +17.4% n94. Q8a-c n6/n4/n22, Q9a-c
    n10/n5/n2 (1-2 nights). Q2a/b 0 bets. Q10 returners' overs (new, all shadow nights Oct 12-26): +20.3% n26, p .14. All too small
    (bar n >= 300 and p < .0020).
  15 variants (~0.75 false positives expected); all-time historical 366; forward 25. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Team shot form, shooting-accuracy luck, ice-time volatility and stuck lines are
  all inside Hard Rock's price. History with free data stays exhausted (366 variants); the live Q1 gap (Hard Rock at or above the other
  books' fair price) is still the only lead and is trending the right way (Q1c p .022 at n140), but needs ~2 more weeks for n 300.
  Next: (1) Q1c run to n >= 300 (about Nov 10 at this pace) and check CLV stays ~EV; (2) Q10 forward, ~2 bets per night (slow, judge by
  season end); (3) a forward test of Q1c split by goalie status at read time (both goalies confirmed vs not), registered before looking.
- 2026-10-26 ~8:10 AM ET (Researcher run 11, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. Y1-Y4 + forward Q9a-c registered
  and pushed (55727c6) before any test ran. Free NHL stats REST skater logs fetched to scratch (r11/fetch11.py; Feb 28 cut-off, lockbox not
  fetched). Script research/code/r11/y11.py, output y11_results.txt. 10,413 graded Nov-Feb lines.
  - Y1 opponent's missing regulars (D and F who usually play but sat the opponent's last game): best T=.02 -6.7% n149; OVER vs an opponent
    missing 20+ min of D -3.0% n2,025 [-6.3,+0.7], p .92. Hard Rock prices short-handed opponents.
  - Y2 schedule-strength-adjusted form (recent raw shots deflated by tough defenses): -11.6% n230; weight ~0.
  - Y3 first Hard Rock postings (call-ups/new names the book has least attention on): -9.9% n209; UNDER on first lines -16.1% n93.
  - Y4 line-specific calibration (is the fair too steep at the tails of 1.5/2.5/3.5?): -8.0% n145; tails a touch extreme, far below the hold.
  - Forward re-score (score_fwd.py, 7 nights Oct 19-25): Q1a (Hard Rock >= consensus fair) +7.3% n252 [-2,+17] p .10; Q1b (EV >= 1%)
    +10.8% n180 p .048; Q1c (EV >= 2%) +15.9% n132 [+3,+28] p .03; Q1k Pinnacle +8.0% n192; Q1m +23.4% n28; mean CLV ~= EV. Q6a (1 PM)
    +10.0% n60, Q6b (B/C) +2.4% n39, Q6c (unders) +12.7% n78. Q8a-c n3/n2/n10 (1 night). Q9a-c start tonight. Q2a/b 0 bets.
    All too small (bar n >= 300 and p < .0021-.0033).
  14 variants (~0.7 false positives expected); all-time historical 351; forward 24. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Opponent injuries, schedule-adjusted form, new-name attention and tail calibration
  are all inside Hard Rock's price. Main-line shots history with free data is exhausted 351 variants deep; the live Q1 gap is the only lead.
  Next: (1) Q9a-c forward from tonight (`python3 -I research/code/r11/score_q9.py .` after score_fwd.py); (2) Q7 returners' overs forward
  (missed-games field per live shadow line from NHL boxscores; register a start date); (3) Q1c by read time vs news (goalie confirmation
  window), registered forward before looking.
- 2026-10-25 ~8:05 AM ET (Researcher run 10, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. X1-X3 + forward Q8a-c registered
  and pushed (8077cba) before any test ran. Free NHL stats REST skater logs fetched to scratch (r10/fetch10.py; Feb 28 cut-off, lockbox not
  fetched). Script research/code/r10/x10.py, output x10_results.txt. 10,405 graded Nov-Feb lines.
  - X1 book chasing its own number (Hard Rock moves a player's number after a big/small game): best T=.02 +2.1% n96 [-13.9,+18.2], T=.01
    -6.2% n199; fade-the-raise rule -1.9% n99. Hard Rock's moves overshoot a hair (small stable negative weight), not enough to beat the hold.
  - X2 public nights (Saturday/Fri/Sun): -8.2% n732; Saturday UNDERS -9.9% n2,588, every fold negative. No weekend shading.
  - X3 prior-season anchor (book over-trusting the new season early): -15.5% n163; weight small and stable, far below the hold.
  - Forward re-score (score_fwd.py, 6 nights Oct 19-24): Q1a (Hard Rock >= consensus fair) +7.3% n237 [-2,+18] p .12; Q1c (EV >= 2%)
    +13.4% n124 [+0,+26] p .048; Q1k Pinnacle +5.4% n178; Q1m gap lookalike +23.4% n28; mean CLV ~= EV. Q6a (1 PM read) +8.2% n55,
    Q6b (B/C) +5.3% n29, Q6c (unders) +15.1% n68. Q2a/b 0 bets. Q8a-c (Q1a by book count) start tonight. All too small (n >= 300, p < .0024).
  11 variants (~0.55 false positives expected); all-time historical 337; forward 21. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Hard Rock's own line moves, weekend public money and last-season anchoring are
  all inside its price. The live Hard Rock-vs-consensus test (Q1) stays the only lead; it is positive 6 nights in but far from the bar.
  Next: (1) Q8a-c forward from tonight (`python3 -I research/code/r10/score_q8.py .` after score_fwd.py); (2) Q7 returners' overs forward
  (needs a missed-games field per live shadow line, derived in research code from NHL boxscores; register a start date first); (3) a
  forward Q1 split by line (1.5 vs 2.5 vs 3.5, 3.5 live since Oct 23), registered before looking.
- 2026-10-23 ~8:04 AM ET (Researcher run 9, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. W1-W5 + forward Q6a-c registered
  and pushed (fa577da) before any test ran. Free NHL stats REST logs fetched to scratch (r9/fetch9.py: team summary, skater summary, team
  powerplay, skater timeonice + realtime; Feb 28 cut-off, lockbox not fetched). Script research/code/r9/w9.py, output w9_results.txt.
  10,405 graded Nov-Feb lines.
  - W1 penalty environment x PP role (PP specialists vs opponents that take lots of penalties): -3.4% n301 [-11.4,+4.4] best; weight ~0.
  - W2 hot shooter (goal streaks / shooting luck; public chases goals): -13.1% n190; UNDER after 3+ goals in 3 games -4.8% n714. No shading.
  - W3 new to the league (374 rookie lines): -3.5% n128 to -9.6% n419. Hard Rock prices rookies as well as vets.
  - W4 rematch (same opponent within 3 days, anchoring to the last game): -15.1% n240; fixed rule -21.3% n21.
  - W5 frozen stack of earlier small stable weights (skew/hold, division, attempts): beats the book's log loss every month Dec-Feb (a real
    calibration fix) but bets still lose: -4.6% n615 [-10.8,+1.2], folds -11.0/-6.4/-7.8/+18.7.
  - Forward re-score (score_fwd.py, nights Oct 19-22): Q1a (Hard Rock >= consensus fair) +7.4% n153 [-5,+20] p .16; Q1f (4+ books) +9.1%
    n121; Q1k Pinnacle +11.8% n118 [-2,+27] p .08; mean CLV ~= EV. Q2a/b 0 bets. Q6a-c 0 bets (start tonight). Too small (n >= 300, p < .0033).
  17 variants (~0.85 false positives expected); all-time historical 326; forward 18. Lockbox looks: 2 (unchanged; next needs p < 0.0167).
  **Verdict: nothing passed; no candidate for the Sharp.** Penalty/PP environment, hot hands, rookies, rematches and a stack of every small
  stable weight seen so far are all inside Hard Rock's price; the stack improves calibration but not by the ~3.5 pts per side of hold.
  Next: (1) Q6a-c forward from tonight (A-read vs B/C, unders) via `python3 -I research/code/r9/score_q6.py .` after score_fwd.py;
  (2) Q7 returners' overs forward (derive missed games per live shadow line from NHL boxscores in research code, register a start date);
  (3) live-only idea: does Q1a's edge concentrate in lines where only Hard Rock and 1-3 books post (thin market) vs 6+ books? register
  as a forward split before looking at results by book count.
- 2026-10-22 ~8:10 AM ET (Researcher run 8, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. U1-U5 registered and pushed
  (902c4a0) before any test ran. Free NHL stats REST logs refetched to scratch (r6/fetch6.py; lockbox months not fetched). Script
  research/code/r8/u8.py, output u8_results.txt. 10,405 graded Nov-Feb lines.
  - U1 template prices (lines posted at Hard Rock's most common default price pairs = untouched by a trader?): -15.3% n147. No.
  - U2 start time (matinee / late West-coast games): logistic -9.0% n119; matinee UNDERS -6.8% n1,141 [-12.1,-1.5]. Priced in.
  - U3 opponent positional allowance (does the opponent give its shots to defensemen or forwards?): -10.6% n194; weight ~0.
  - U4 division games: -13.0% n178. Division games lean slightly over (stable small weight) but nowhere near the hold.
  - U5 player vs this opponent ("he owns this team"): logistic -7.3% n171; fading the "owner" +8.5% n50 [-12.5,+29.8] (tiny n).
  - Forward re-score (score_fwd.py, nights Oct 19-21; Oct 21 = 2 games): Q1a (Hard Rock >= consensus fair) +7.4% n90 [-8,+24] p .23;
    Q1f (4+ books) +13.8% n70 p .14; Q1k Pinnacle +3.0% n74; mean CLV ~= EV (+2.9%). Q2a/b 0 bets. Too small (bar n >= 300, p < 0.0033).
  17 variants (~0.85 false positives expected); all-time historical 309. Lockbox looks: 2 (unchanged; next needs p < 0.0167). Forward 15.
  **Verdict: nothing passed; no candidate for the Sharp.** Start time, divisions, opponent positional mix, head-to-head history and
  default-price lines are all inside Hard Rock's price; the book's own fair keeps weight ~1.0 and nothing moves it 3.5 pts.
  Next: (1) Q6, registered with a clean start date before looking: Q1a split by read (A vs B/C) and by side (unders), scored from the
  first night after registration; (2) Q7 returners' overs forward (needs a missed-games field per live shadow line: derive in research
  code from NHL boxscores + data/shadow); (3) a frozen stack of the small STABLE weights seen so far (K9 attempts, N1 team gap, N3 skew,
  U4 division) walk-forward, stated as using already-seen features, lockbox only if n >= 300 and positive.
- 2026-10-21 ~8:15 AM ET (Researcher run 7, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. T1-T5 registered and pushed
  (810c48b) before any test ran; LB2 frozen and pushed (9da1bcb) before the lockbox was looked at. Free NHL stats REST logs refetched to
  scratch (r6/fetch6.py; Mar-Apr logs only after LB2 was frozen, r7/fetch_lb.py). Script research/code/r7/t7.py, output t7_results.txt.
  10,405 graded Nov-Feb lines.
  - T1 return from absence (UNDER on players back from missed games): -13.0% n161 / -21.8% n95. The logistic found the opposite:
    returners go OVER (T1c T=.03 +23.3% n84, all 4 folds positive, p .0085 before correction, ~0.18 after 21 variants, n < 300). Lead only:
    queued as Q7, forward only (history now seen).
  - T2 star tax (unders on last season's top-25/50 scorers): -5.5% n1,038 / -7.7% n2,077. No retail shading of stars.
  - T3 time-zone travel (unders after a 2+ zone trip within 2 days): +1.5% n498 [-5.8,+8.0] / east +0.5% n256; logistic -9.4%. Noise.
  - T4 big-slate calibration: -11.1% n363 (Nov only). Hard Rock is not sloppier on 10+ game nights.
  - T5 new team (book anchoring to last season for movers): T=.01 +1.8% n405 [-5.8,+9.3], folds -10.3/+25.2/+6.8/+22.7; T=.02 +15.9% n148.
    Placebo 0/200 >= real. Frozen as LB2 -> **lockbox look #2: -7.5% n179 [-18.6,+4.3], p 0.85. Failed.**
  - Forward re-score (score_fwd.py, nights Oct 19-20, 6 games + 13 games): Q1a +5.5% n82 [-13,+23], Q1f +12.8% n65, Q1k Pinnacle +3.4%
    n70, Q1m -1.4% n8; mean CLV ~= EV (+2.6%). Q2a/b 0 bets. Oct 20: 117 of 1,096 side-reads at/above consensus (10.7%), 5 stale events.
    Too small to judge (bar n >= 300, p < 0.0033).
  21 variants (~1.05 false positives expected); all-time historical 292. Lockbox looks: 2 (next needs p < 0.0167). Forward variants 15.
  **Verdict: nothing passed; no candidate for the Sharp.** The one variant that reached the lockbox (movers) was negative there.
  Next: (1) Q7 returners' overs, forward (needs a missed-games field on live shadow lines; ask the DS/Builder via the CEO, or derive from
  data/state/lineup_history and NHL boxscores in research code); (2) Q6 Q1 split by read (A vs B/C) and unders, registered with a clean
  start date; (3) T5 movers and T3 travel re-checked forward on the shadow log only if Q1's consensus feed shows Hard Rock lagging those spots.
- 2026-10-20 ~8:30 AM ET (Researcher run 6, daily; SHOTS ON GOAL ONLY). No key used, no historical odds pull. N1-N5 registered and pushed
  (ae64445) before any test ran. Free NHL stats REST per-game logs (skater, team, goalie; 2024-25 + 2025-26 through Feb 28 only, lockbox
  never fetched). Scripts: research/code/r6/ (fetch6.py, n6.py; output n6_results.txt). 12,952 pre-lockbox two-way lines.
  - N1 team coherence (do Hard Rock's player lines add up to the team's expected shots?): best T=.02 +0.7% n110 [-12.8,+13.8]; T=.01
    -5.4% n259. The gap has a real, stable positive weight, but it is far too small to clear ~3.5 pts of hold per side.
  - N1b within-team share vs history: -4.4% n109; weight ~0. N2 starting goalies (opp save %, backups): best T=.02 +3.2% n230
    [-5.7,+11.4], T=.01 -6.1% n519. N3 vig placement (skew/hold, a better de-vig): -9.6% n204; skew is a real calibration fix but loses.
  - N4 player home/road split: -9.9% n211, weight 0. N5 close game -> OT: 0 bets, weight 0.
  - As in run 4, the walk-forward logistics bet almost only in November (Oct-only training); from December nothing moves P past BE.
  - Forward (score_fwd.py, all nights to date = 2026-10-19 only; Oct 20 not played yet): all 13 Q1a bets now graded 7-6 +0.9u (+7.2%);
    Q1f +12.2% n11; Q1k Pinnacle +0.3% n14; Q1m 1-1; Q2a/b 0 bets. Too small to judge (bar n >= 300).
  18 variants (~0.9 false positives expected); none positive with n >= 300, so no placebo and no lockbox look. All-time historical 271;
  forward 15. Lockbox looks: 1 (unchanged).
  **Verdict: nothing passed; no candidate for the Sharp.** Team-level coherence, goalies, de-vig shape, home/road and OT chance are all
  already in Hard Rock's price to within its hold. Free-data features on main-line shots are exhausted; the live consensus feed is the
  only live route.
  Next: (1) daily forward re-score (Q1/Q2) as nights land; (2) Q6 A-read vs B/C split and an unders-only split, registered from a
  clean start date before looking once ~2 weeks are in; (3) N1 gap as a guard input for Gap + Guard picks (descriptive only on the live
  shadow log first: does a Gap pick with a negative team-coherence gap hit less?).
- 2026-10-19 ~11:55 PM ET (Researcher run 5, extra: night 1 of the live 9-book consensus; SHOTS ONLY; forward tests). No key used,
  no historical pull. Registered Q1a-m (13 variants) + Q2a-b (2) and pushed (0c0ce82) BEFORE any EV or result was computed; then
  built research/code/fwd/score_fwd.py, which re-scores every registered forward variant on ALL nights to date (output
  research/fwd/scores.md + .json). Forward bar fixed in HYPOTHESES.md: n >= 300 graded, ROI > 0, one-sided p < 0.0033, CLV > 0.
  - Night 1 = 4 games, 66 Hard Rock shots lines, 143 line-reads; 141 reads (64 lines) had a consensus (median 5 books).
  - Hard Rock at or better than the consensus fair on a side: 15 of 282 side-reads, 13 distinct lines (20% of lines), up to +5.7%
    EV (median side -8.2%, 90th pct -1.6%, 99th +3.6%). History said 0 of 100; difference = median of ~5 live books vs a mean of
    8-9 then, and/or one night's luck. 11 of the 15 were UNDERS at plus money. Hard Rock hold on these lines 9.4%.
  - Q1 (bet when Hard Rock beats consensus fair by >= X), graded so far (PIT@UTA's 3 bets not final at 11:40 PM): X=0 6-4 +1.7u
    (+17%, CI -26..+46); X=.01 +8% n7; X=.02 +26% n6; X=.03 -39% n3; X=.05 0-1. Pinnacle-only X=0 7-4 +3.0u n11. Gap lookalike
    1-1. CLV ~= EV (prices barely moved between reads). 4 games of results: noise, not evidence.
  - Stale events (Hard Rock frozen while consensus moved >= 3 pts): 0. Goalies: all 8 confirmed by the 2 PM check. Lineups: 4
    Daily Faceoff group changes (PHI 6:40 PM, PIT 8:50 PM), only Rakell had a Hard Rock line and no read came after the news before
    puck, so Q2 had 0 bets and no latency could be timed. 6 of the 13 Q1a bets came from the 1 PM read (before lineups/goalies).
  - Ops note for the CEO (not research): the two 7 PM games (ANA@NYR, COL@PHI) got B (5:30) but no 45-min C read (no 6:10 run;
    6:00 then 6:20). Gap + Guard only picks at B/C, so a missing C is a missed chance.
  15 forward variants (all-time historical still 253). Lockbox looks: 1 (unchanged).
  **Verdict: nothing passes; too small to judge (n 13 at best vs 300 needed).** First live sign that Hard Rock sometimes sits at or
  above the market on shots (mostly plus-money unders), which history never showed; needs weeks.
  Next: (1) daily run: `git fetch --unshallow origin` then `python3 -I research/code/fwd/score_fwd.py .`, append the table line;
  (2) Q6 split Q1 by read (A vs B/C) and by side (unders) once ~2 weeks are in, register any split before looking;
  (3) Q5 / Q2 latency as news events land between reads.
- 2026-10-19 ~2:50 PM ET (Researcher run 4, SHOTS ON GOAL ONLY; resumed after a session restart at 2:34 PM). Registrations K1-K9
  were written ~12:55-1:15 PM and committed (a96d06a) before any test ran; K10-K12 were registered and pushed (00b9a4b) after K1-K9
  ran and before K10-K12 were built. No odds key used, no historical odds pulled. Free NHL data only (team/skater logs, realtime
  attempts/blocks, TOI/PP TOI, and 2025-26 shift charts for the 945 pre-lockbox games). Scripts: research/code/r4/ (feats4.py,
  k_tests.py, k7.py, k_own.py, fetch_rest.py, fetch_shifts.py). Script fixes to match the registration before scoring: one-sided
  lines skipped (2 of 18,383), K1r on every line (the draft script had limited it to 1.5/2.5).
  - K1 arena scorekeeper: logistic -13.7% n153; road overs in top-5 arenas -1.7% n747, road unders bottom-5 -5.8% n832. Arena
    effect does not persist across seasons (corr 0.11).
  - K2 moneyline game script: 0 bets (no side within 1 pt of an edge). K3 player residual history: -12.6% n240.
  - K4 distribution shape (VMR): -10.2% n287. K5 last-game overreaction: +0.0% n246 [-8.7,+9.0]; rules -9.1% n616 / -2.8% n1,024.
  - K6 price-band rules (plus-money overs/unders): -6.7% to -10.6% on 1,390-4,563 bets, every fold negative; selector -8.9%.
  - K7 LightGBM on book + 24 prior-only features: no better than the book (Nov worse, Dec-Feb equal); -11.0% n76. K8 top-k -8% to -9%.
  - K9 attempts surplus -14.3% n237 (weight real and positive, too small). K10 PP TOI change -7.7% n534. K11 opp block rate
    -13.2% n235. K12 shift-chart linemate change -7.2% n369.
  46 variants (~2.3 false positives expected); none positive with n >= 300, so no placebo and no lockbox look. All-time 253.
  Lockbox looks: 1 (unchanged).
  **Verdict: nothing passes; no candidate for the Sharp.** On 12,877 pre-lockbox Hard Rock shots lines, no free pre-game
  information (arena, game script, player history, shape, form, attempts, PP role, opponent blocks, linemates, boosted trees)
  moves the probability past Hard Rock's ~3.5-pt-per-side hold. History is exhausted for main-line shots with free data; what is
  left is timing/news, which only the live feed can test.
  Next: (1) Q2 lineup/PP1 news latency on the live shadow log (Hard Rock shots prices are sticky: 81% unchanged 1 PM to -45);
  (2) Q5 Hard Rock vs the 9-book consensus on live shots reads by read time and news window; (3) first-posted Hard Rock shots line
  vs the -45 price on the live feed (history only had 1 PM and -45): does the opening number drift predictably?
- 2026-10-19 ~12:45 PM ET (Researcher run 3: attack Hard Rock as a retail book). Credits: 1,860 of 2,051 spent (191 left; ledger in
  research/data/hist_addon_2026-10-19_h2h_saves.tgz): 50 featured probes, 1,670 featured moneyline (10 books, 22:30Z on all 167 game
  days = every game's late price + most games' day-ahead price), 140 saves with 10 books (14 games). Scripts: research/code/r3/.
  - S1/S1e stale moneyline vs the other books (late 1,102 games, early 685): Hard Rock sits within 0.5 pts of consensus; EV >= 0 on
    0.1-0.5% of sides; n <= 5 bets per variant. Timing: Hard Rock's early-to-late move copies the market (slope 0.94); no lag.
  - S2 Florida bias: none. FLA +0.12 pts dearer, TBL 0.15 pts cheaper, same overround (4.4%). Fading locals n86 +0.5% [-20,+21].
  - S3 ML calibration: -0.1% n187. S6 back-to-back/rest on the ML: -3.8% n364.
  - S7 saves vs 2-5 other books: 44 of 44 Hard Rock sides EV < 0 (mean -6.6%). Hard Rock saves = market + heavy vig.
  - P1-P6 product-priced same-game parlays: teammates' shots barely correlate (lift x1.03 overs, x0.98 unders), so -10% to -15%.
    The real correlation is goalie saves vs the opposing skaters' shots: P5 (saves Under + opp skater Under) lift x1.21, +4.6% Nov-Feb
    on 1,676 pairs / ~140 games, CI -6.7..+15.7; placebo -11.5%. Pays only if Hard Rock's SGP pays >= 0.95x the product of singles;
    no API shows SGP prices, so it is a lead (Q4), not a candidate. No lockbox look (price unverifiable; ~56 lockbox saves games = no power).
  26 variants (~1.3 false positives expected); all-time 207. Lockbox looks: 1 (unchanged). Process note: S7-probe's registration
  commit landed just after its pull (script error), before any analysis.
  **Verdict: nothing passes; no candidate for the Sharp.** Every Hard Rock market checked (shots, alt shots, points, assists, saves,
  moneyline, team totals, alt totals, BTTS) is the market price plus vig, at every fixed time sampled, with no Florida shading.
  Next: Q4 one in-app SGP price check (saves Under + opp skater Under vs product), Q5 live Hard Rock-vs-9-books on the Q1 feed by read
  time / news window, Q2 lineup-news latency (forward).
- 2026-10-19 ~11:20 AM ET (Researcher run 2, first run). Credits: 1,120 of 3,182 spent (2,062 left; ledger
  hist/ledger_research.jsonl): 150 on 1-game/1-snapshot probes (multi-book shots, points/assists/PPP/goals, team totals/alt
  totals/BTTS, 1 PM and -70 min shots), 970 on Hard Rock alt-shots ladders at -45 for the 104 pre-lockbox games with 1 PM prices
  (97 had ladders; Oct games empty and free). Scripts: research/code/. Ideas (HYPOTHESES.md run 2):
  - R1 Hard Rock vs 8-9 other books (Pinnacle, FD, DK, MGM, Caesars, ESPN, BetRivers, BetOnline): 0 of 100 probed lines had any
    Hard Rock side at or above the others' de-vigged fair, at 1 PM, -70 and -45 min, shots and points/assists, same line or
    cross-line (NB conversion). Hard Rock = market price + ~3.5 pts per side. No bets to test; R5 (sides/totals) skipped for this.
  - R2 calibration refit + model/book stack: best -0.4% n47, -5.4% n188. Book carries the weight; model adds ~nothing.
  - R3 book + pre-game form/TOI/opponent/rest features: -5.6% n1,567 [-9.7, -1.8]; folds Nov -9.7 / Dec -3.9 / Jan +1.8 / Feb -6.9.
  - R4 alt ladder vs NB tails from the main line: every rung -12.3% (n 4,676; NB predicted -12.9%, so the tails are priced as
    modelled plus heavy vig). R4b stale ladder (alt pays more than the main over, same outcome): ~1% of player-games, mean EV vs
    Hard Rock's own fair -0.2%: no mechanical edge (n10 +41% is luck).
  - R6 game script (goal-diff strength): -15.4% n337. R7 teammate absence: -13.6% n235. R10 follow Hard Rock's own 1 PM->-45 move:
    -8.0% n210. R11 saves vs shots props: +2.0% n42, no signal.
  - R8 (post-hoc, found while screening): 1.5 overs at +110 or better +6.4% n293 [-4.8, +17.6] in Nov-Feb incl. the months I looked at;
    n < 300 and CI spans 0, so not frozen and no lockbox look.
  25 variants tested (~1.25 false positives expected); placebo not run because nothing reached n >= 300 with ROI > 0.
  Lockbox looks: 1 (unchanged). **Verdict: nothing passes. No candidate for the Sharp.** Shots main lines, alt ladders, saves and
  derived markets at Hard Rock all look like market price + vig; every model or feature tried so far is worse than or equal to the
  book's own price. The only untested route left is speed on news (forward only).
  Next: Q1 multi-book live pulls at no extra credit (shadow-log Hard Rock vs consensus every pull; catches stale moments),
  Q2 lineup-news latency (PP1 / top-6 promotions, teammate scratches vs an unchanged Hard Rock price), Q3 does consensus keep
  moving after -45 (100-game -5 min pull, 1,000 credits).
- 2026-10-19 (CEO, setup): role created. Starting point: TEAM.md item 20. Lockbox looks used: 1.
