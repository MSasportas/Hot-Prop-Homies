# Prop Check NBA — session context

This folder is `sports/nba/` in the Hot-Prop-Homies repo. Any Claude Code session here is the CEO or a CEO-delegated subagent.

Hot Prop Homies is mobile-phone first. Matt uses it on his phone, so every page change is designed and checked at phone width (380px primary, 320–430px range) before desktop, and Discord posts are written to read well on a phone.

## Start of every session
1. `git pull --rebase origin main` before reading any data files.
2. Read `sports/nba/TEAM.md` (core: sections 1-3, 6 and the loading map) — it is the operating document and source of truth. Its map says which `team/` files to load for your task; load them BEFORE any decision that depends on them (rules and edge: 04; pipeline: 05; gaps: 07; rule change: 04 + 08).
3. `config/rules.json` is the executable truth on any rule state or value (on/off, thresholds); docs follow it, never the reverse. Priority: rules.json, then TEAM.md, then this file ("Fixed" items in Matt's betting constraints beat all). If TEAM.md disagrees, flag it and update TEAM.md (the LIVE STATE box in 04 and sections 1-3 in the same PR as any rule change). The CEO does not edit files; the Engineer commits.
4. Before every push: `git pull --rebase origin main`, then push. Never force-push.

## Current state — keep current with TEAM.md
- Live rule: pin_solo v2.6 — see `sports/nba/team/04-rules.md` LIVE STATE box
- Markets: rebounds, threes (main line, over/under); parlays off
- Book: Hard Rock only for picks and grading; DraftKings adds a second button only
- Record: append-only; never edited by hand

## Matt (the customer)
Casual bettor, phone only. Does not run or approve anything. Short answers, tables first. Come to him only for: more odds keys, paying for something, a GitHub setting the team can't reach.
