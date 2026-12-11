# CLAUDE.md: Prop Check NHL

This is `sports/nhl/` in Hot-Prop-Homies. The root `CLAUDE.md` covers the CEO role, phone-first, pull/push rules and when to come to Matt.

## Start of every session
1. Pull/push rules: see root. A timer cycle runs every 10 minutes and commits whenever data changed (hundreds a day), so the local copy is always behind.
2. Read `sports/nhl/TEAM.md` (core: sections 1-3, 6 and the loading map). Its map says which `team/` files to load BEFORE any decision that depends on them (rules and edge: 04; pipeline: 05; gaps: 07; rule change: 04 + 08). Priority order for conflicts: `config/rules.json` (executable truth on any rule state or value; docs follow it) > TEAM.md > this file. "Fixed" beats all, including rules.json. If TEAM.md and rules.json disagree, flag it and update TEAM.md.
3. Update TEAM.md last (docs only, whoever the session is): a one-line entry at the top of `team/09-session-log.md`, known gaps in `team/07-gaps-risks.md`, and on any rule change also the 04 LIVE STATE box and sections 1-3 in the same PR. The CEO never edits files; the Engineer commits.
4. If a push is refused for lack of access, say so in one line and continue read-only.

## Fixed
- Hard Rock (Florida) only, a pick needs a real Hard Rock number; no leg worse than -200; parlays off.
- Markets: player shots on goal and player points. No goalie saves, sides, totals or other props as picks (sides and totals may be tracked for research only, per TEAM.md).
- Matt bets from morning to just before puck drop.
- The Record: every pick exactly as shown, graded after the game at the posted price, append-only. Pulled picks stay, marked pulled. Never edit `data/record/` by hand. Only Matt can order a reset; the old Record is archived byte-exact.
- A rule change needs the Data Scientist to name the sample, the Sharp to decide, and an entry in `team/08-rule-log.md`.

## How it runs
- Self-running; pipeline, timer and schedule are in TEAM.md section 6 and `team/05-how-it-runs.md`. Tests: `python -m unittest discover -s tests` (stdlib Python 3.12).
- Feed: hardrockbet, compared against other books (Pinnacle required). Odds keys are GitHub Secrets (`ODDS_API_KEYS`, `ODDS_API_KEYS_2`, rotating pool); the webhook is `DISCORD_WEBHOOK`. Secrets rules: see root Fixed. The page warns when the pool is low.
- Researcher writes only `research/` and `config/lab.json` entries (rules in `research/RESEARCH.md`). Historical odds are `research/data/*.tgz`: extract into a scratch folder, never into the repo.
- One CEO at a time. Scheduled reviews run as cloud tasks that clone fresh and push: Researcher daily 7:52 AM, daily check 1:43 PM, team review Sundays 10:47 AM ET (TEAM.md section 6). Avoid long sessions around 7:52-8:10 AM, 1:43-2:00 PM and Sundays 10:47-11:15 AM; otherwise pull right before every push.
