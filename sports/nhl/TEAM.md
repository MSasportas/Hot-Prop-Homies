# TEAM.md: Prop Check NHL operating doc

Read this first in every session. Update it last. It replaces the old roadmap, spec and briefs.

Live page: https://msasportas.github.io/Hot-Prop-Homies/ · Repo: MSasportas/Hot-Prop-Homies (public, sports/nhl/ subfolder)

<!-- TEAM-INDEX:START -->
## Loading map (this file is the core; the detail sections live in `team/`)
**Mandatory every session:** the CLAUDE.md files, then this file (sections 1-3, 6, this map). Nothing else is read by default.
**Task-specific:** load the file BEFORE deciding or editing anything that depends on it. Skipping a needed file is a miss, not a shortcut.

| File | Section | Holds | Load when |
|---|---|---|---|
| `team/04-rules.md` | 4 | live rule, LIVE STATE box, markets, thresholds | any pick, rule, edge or eligibility question; before any rule change |
| `team/05-how-it-runs.md` | 5 | pipeline, schedule, data, secrets, Record mechanics | pipeline, workflow, odds-feed, grading or reset work |
| `team/07-gaps-risks.md` | 7 | numbered known gaps and risks | something looks broken or stale; daily check; before calling a gap new |
| `team/08-rule-log.md` | 8 | rule-change log | before changing any rule (read), and to log it (append) |
| `team/09-session-log.md` | 9 | session log, newest first | append one line at the top at wrap-up; read only the top ~20 lines for recent context |

**Combinations:** rule change = 04 + 08. Weekly review = 04 + 07 + 08 + top of 09. Daily check = 05 + 07. Conflicts: `config/rules.json` beats TEAM.md beats CLAUDE.md (CLAUDE.md "Fixed" items beat all).
**Code and CLAUDE.md say "TEAM.md section N":** N is the file number above; sections 1-3 and 6 are in this file.
**Keep this file small:** only sections 1-3, 6 and this map belong here (hard cap 8 KB, one map row per file). New detail goes in the numbered file for its section. Run `python scripts/check_team_layout.py` (repo root) before committing any TEAM.md change; it also runs in `sports/nhl/tests`.
<!-- TEAM-INDEX:END -->

## 1. The product
Every NHL game day: every leg that qualifies at a real Hard Rock (`hardrockbet`) price, ranked best first, each
with the price, our chance vs the price's break-even and a one-line reason, (Parlays are off.)
The page updates through the day; each pick shows how settled it is (Early / Lineup confirmed / Locked), and
pulled picks stay visible with the reason. Dark, phone first (~380px). The Record is the scoreboard.

**Customer facts (fixed):** Matt; Hard Rock Florida only; no leg worse than -200 (plus money fine); parlays OFF;
live markets are player shots on goal and player points only (no goalie saves, sides, totals or other props); bets any time from morning to puck drop. **2026-10-28 (Matt): the second market became PLAYER POINTS, not goalie saves; 2026-11-12 (Matt): points went LIVE (section 4, section 8). Shots and points are the live markets.** **2026-11-03 (Matt): sides and totals (moneyline, puck line, game total) are TRACKED from the same books, research only, never picks (`data/featured/`, section 5).**
**Fixed:** the Record. Every pick and parlay exactly as shown, graded after the game at the posted price,
append-only, pulled picks kept and marked. Nothing edited or dropped. It is the only reporting Matt wants.
**Come to Matt only for:** more odds keys, paying for something, a GitHub setting we can't reach. Exact taps, one
short message.

## 2. How we are judged
1. Picks hit, at the price posted (a -200 leg must hit 66.7%+). An empty night beats picks that miss.
2. Always current; anything missing or stale is said plainly on the page.
3. A usable set of picks most nights.
4. Readable on a phone in seconds.

## 3. The team (subagents run by the CEO; any chat in the project is the CEO)
Sharp (betting method, final call) · Data Scientist (data, model, samples, judging the Record) · **Researcher (new 2026-10-19: tests new hypotheses every day to find an edge; rules in research/RESEARCH.md; writes research/ only)** · UX (page) ·
Engineer (all code) · QA (tests every change before it goes live, real browser at 380px, hasn't seen the build).
Rule changes: the Data Scientist names the sample first; the Sharp decides; log it in section 8.

## 6. Reviews (scheduled tasks; each reads this file first and updates it last)
- **Daily check, 1:43 PM ET:** is the chain alive, did pull A run, any failed steps, unmatched names, excluded teams,
  grading done for last night; fix what's broken; no rule changes.
- **Weekly team review, Sundays 10:47 AM ET:** full team (Sharp, Data Scientist, UX, Builder, QA) on the Record and
  the odds log: pick volume, closing-price check, calibration by bucket; ship agreed fixes through QA; log changes.

## Obsolete wording (v3.0 note, 2026-10-19)
Gap + Guard is the only live engine. Anywhere this file still says v1.0/v2.0 rules, picks paused, paper mode, parlays on, goal watch, or `ops.pause` / `ops.paper`, it is history; section 4 is the rule.