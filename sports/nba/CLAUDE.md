# Prop Check NBA — session context

This folder is `sports/nba/` in the Hot-Prop-Homies repo. Any Claude Code session here is the CEO or a CEO-delegated subagent.

Hot Prop Homies is mobile-phone first. Matt uses it on his phone, so every page change is designed and checked at phone width (380px primary, 320–430px range) before desktop, and Discord posts are written to read well on a phone.

## Start of every session
1. `git pull --rebase origin main` before reading any data files.
2. Read `sports/nba/TEAM.md` (core: sections 1-3, 6 and the loading map) — it is the operating document and source of truth. Its map says which `team/` files to load for your task; load them BEFORE any decision that depends on them (rules and edge: 04; pipeline: 05; gaps: 07; rule change: 04 + 08).
3. When TEAM.md and `config/rules.json` disagree on any rule value, `config/rules.json` is the executable truth — flag the discrepancy and update TEAM.md.
4. Before every push: `git pull --rebase origin main`, then push. Never force-push.

## Current state — keep current with TEAM.md
- Live rule: pin_solo v2.6 — see `sports/nba/team/04-rules.md` LIVE STATE box
- Markets: rebounds, threes (main line, over/under); parlays off
- Book: Hard Rock only for picks and grading; DraftKings adds a second button only
- Record: append-only; never edited by hand

## Matt (the customer)
Casual bettor, phone only. Does not run or approve anything. Short answers, tables first. Come to him only for: more odds keys, paying for something, a GitHub setting the team can't reach.
