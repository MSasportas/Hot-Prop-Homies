# Prop Check NBA

This is `sports/nba/` in Hot-Prop-Homies. The root `CLAUDE.md` covers the CEO role, phone-first, pull/push rules and when to come to Matt.

- Read `sports/nba/TEAM.md` (core: sections 1-3, 6 and the loading map) first. Its map says which `team/` files to load BEFORE any decision that depends on them (rules and edge: 04; pipeline: 05; gaps: 07; rule change: 04 + 08).
- Priority: `config/rules.json` (executable truth on any rule state or value) > TEAM.md > this file. "Fixed" beats all. If TEAM.md disagrees, flag it and update it (04 LIVE STATE box and sections 1-3 in the same PR as any rule change). The CEO never edits files; the Engineer commits.
- Fixed: Hard Rock only for picks and grading (DraftKings adds a second button only); parlays off; Record append-only, never edited by hand.
- Markets: rebounds, threes (main line, over/under).
- Secrets: see root Fixed.
