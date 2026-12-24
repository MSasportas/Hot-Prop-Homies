# TEAM.md: Prop Check NBA operating doc

Read this first in every session. Update it last. This project lives in the Hot-Prop-Homies repo under sports/nba/.

Live page: https://msasportas.github.io/Hot-Prop-Homies/ · Repo: MSasportas/Hot-Prop-Homies (public)
Sister product: Prop Check NHL (sports/nhl/ in the same repo). Both share the same repo; NHL code is READ ONLY from here.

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
Every NBA game day: every rebounds and 3-pointers made leg that qualifies at a real Hard Rock (`hardrockbet`) price, ranked best first, each with
the price, our chance vs the price's break-even and a one-line plain reason. The page updates through the day; each pick shows how
settled it is (Early / Injury report clear / Starters confirmed, then Locked) and pulled picks stay visible with the reason and what it
means if Matt already bet. **Page (2026-11-04 redesign, copied from NHL): Ballpark theme, light only, phone first (~380px), six rail tabs Picks · Live · Games · Record · Lab · Info; Hard Rock only for picks, prices and grading; a DraftKings link is a convenience bet-slip link only (see the 2026-11-20 log row).** The Record is the scoreboard. Parlays are not offered (Matt, setup).
**Tap-to-bet (Matt, 2026-11-02 8:43 PM; since 2026-11-04 the PAGE shows the Hard Rock button only, Discord still sends both):** every OPEN pick (not pulled, started, graded or stale) has a "Hard Rock +115" button that
fills the Hard Rock slip and a "DraftKings -110" button (DK's own price), on the page and in Discord as masked links. Links come from
the NEWEST odds read (`includeLinks=true` on B/C/D reads, same credits; links kept for Hard Rock and DraftKings only). Hard Rock: the
feed's `app.hardrock.bet/?deep_link_value=betslip/<id>` only opens the app, so we build `share.hardrock.bet/Pt0T/bet?deep_link_value=hardrock://betslip/<id>`
(NHL, tested on Matt's phone). No link from the feed = no button; a full URL is never shown. Code: `odds.bet_links`, `run.publish`
(`links`), `notify.bet_buttons`, root `index.html` `betRow`. DraftKings is untested on a phone: Matt taps the first one.

**Reads (2026-12-24):** extra checks X135 and X75 dropped; closing reads (every game holding a pick) draw from their own reserve and no longer wait for spare credits; the 11 AM read counts as a base read the pool must always cover.

**Customer facts (fixed; locked in the setup interview 2026-10-25, Matt):**
| Fact | Locked value |
|---|---|
| Book | **Hard Rock** Florida. A pick needs a real Hard Rock number. DraftKings adds a second button when it passes the same check (Matt, 2026-11-03 9:46 AM) |
| Markets | **Player rebounds and 3-pointers made (threes added 2026-10-26; points and assists removed 2026-11-30). Main line only. Over and under, except threes UNDERS are pulled (2026-12-24, 27 bets -6.85u, recent 5-15; threes overs stay live).** Everything else is out |
| Price | No single leg worse than -200. Plus money is fine |
| Parlays | **Off** |
| When Matt bets | **The last hour before tip** (the page must be sharpest then) |
| Games | Regular season only (NBA Cup games count as regular season; play-in and playoffs are not covered) |
| Alerts | Discord, a NEW NBA channel (secret `DISCORD_WEBHOOK`) |

**Fixed:** the Record. Every pick exactly as shown, graded after the game at the posted price, append-only, pulled picks kept and marked.
Nothing edited or dropped. It is the only reporting Matt wants.
**Come to Matt only for:** more odds keys, paying for something, a GitHub setting we can't reach. Exact taps, one short message.

## 2. How we are judged
1. Picks hit, at the price posted (a -200 leg must hit 66.7%+). An empty night beats picks that miss.
2. Always current; anything missing or stale is said plainly on the page.
3. A usable set of picks most nights.
4. Readable on a phone in seconds.

## 3. The team (subagents run by the CEO; any chat in the project is the CEO)
Sharp (betting method, final call) · Data Scientist (data, model, samples, judging the Record) · **Researcher (2026-10-28, Matt: find
an honest way to get winning bets; rules in research/RESEARCH.md; writes research/ only)** · UX (page) · Engineer (all code) ·
QA (tests every change before it goes live, real browser at 380px, hasn't seen the build).
Rule changes: the Data Scientist names the sample first; the Sharp decides; log it in section 8. Standing tight-leash order (Matt): a market or side that goes cold is pulled on the Sharp's call with the CEO's approval, no new sign-off from Matt. Customer facts (section 1) never change
without Matt.

## 6. Reviews (scheduled tasks; each reads this file first and updates it last)
- **Daily check, 2:07 PM ET** (scheduled task "Prop Check NBA daily check"): chain alive, A read ran, failed steps, unmatched names, grading done for last night; fix what's broken; no
  rule changes.
- **Weekly team review, Mondays 11:13 AM ET** (scheduled task "Prop Check NBA weekly team review"): Sharp, Data Scientist, UX, Builder, QA on the Record and the odds log; first one ran 2026-10-26.

- **Researcher: PAUSED (Matt, 2026-10-28 12:21 PM: "keep the research paused"); one run on Matt's ask 2026-10-29 (Run 7, cutting pick counts).** No scheduled task. Forward ideas in
  research/HYPOTHESES.md stay registered; the shadow log keeps collecting. Resume only when Matt asks.

