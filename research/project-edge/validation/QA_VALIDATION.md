# Project Edge independent validation (QA, 2026-12-24, repo HEAD at pull time)
Recomputed from raw record/events.jsonl, shadow/*.json, state/stats, git history. Own code, not DS/Sharp scripts.

| Claim | Verdict | Evidence |
|---|---|---|
| NHL 89-89 +11.67u 178 bets | CONFIRMED | events.jsonl: 89W 89L, +11.67u; 0 mismatch |
| NBA 111-104-3V -2.10u 215 bets; pin_solo 96-85 +3.23u (181); np1 15-19 -5.32u | CONFIRMED | events.jsonl |
| NHL explore +9.3% (90) / after +3.7% (88); max DD 16.4u | CONFIRMED (16.48) | |
| NBA pin_solo 127 +7.6% vs 54 -12.0% | CONFIRMED | split at 11-22; overs 32-25 +7.7u vs unders 64-60 -4.5u (not reported) |
| NHL over-tax 1.9/2.9/4.7pp | CONFIRMED (1.88/2.88/4.66, SE .71/.90/2.11; pts -0.26) | own de-vig matches shadow fair to 5e-6 |
| Power n 4,124 NHL @5% | CONFIRMED | ((1.645+.842)*1.085/.05)^2*1.416 |
| BH: 4 survivors, none edge | CONFIRMED | recomputed; EXPERIMENTS.csv has 1 NaN row (exp 83, n=0) |
| Defect 1 NHL silent zero picks | CONFIRMED real, cause PARTIAL | nhl_stats failed from Dec 17 ~21:00 ET; slate stats_state "behind", stats_through stuck 12-16 on Dec 19; Record last pick slate 12-15. 26 of 31 replay lines are Dec 18-22 (post-failure). Dec 17's 2 lines were while stats ok: unexplained |
| Defect 2 paper log gap Nov 5-9 | CONFIRMED | no events Nov 6-9; 14 absent shots picks 4-10 -5.0u (+1 grade-only = DS 15, -6.0u) |
| Defect 3 pseudo-CLV | CONFIRMED (by construction) | |
| Defect 6 AH2=AH6 | CONFIRMED but benign | nested filters that happen to select same 11 bets; not a code duplicate |
