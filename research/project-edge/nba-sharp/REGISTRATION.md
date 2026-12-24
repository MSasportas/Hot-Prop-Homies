# NBA Sharp Project Edge cycle 1 - pre-registration (written before any rule test ran)
Population: Hard Rock main-line sides at read C (about 45 min before tip), price -200..+200, one row per game/player/market/side, flat 1u at posted price, DNP/push = void.
Data: sports/nba/data/odds (props only: pts/reb/ast/3s; combos from 2026-12-07 at C), state/box (player+team box 2026-10-26..12-23), schedule. NO totals/sides/halves stored.
Split: explore = slates before 2026-12-01, validate = 2026-12-01..12-23. Parameters fixed below, not tuned on validate. Cuts (quintiles) taken from explore data only.
Tiers: CANDIDATE = explore ROI > 0, validate ROI > 0 with n_val >= 100, pooled night-clustered z >= 2.0. SURVIVOR = candidate and pooled z >= 3.2 (Bonferroni, ~64 tests, one-sided .05) and CLV not negative where computable. Everything else = FAILED/NO SAMPLE. Baseline to beat: HR hold ~6.3% (all sides -6.3%; overs -8.5%, unders -4.1%).
Tests (singles = points, rebounds, assists, threes unless noted):
T1 b2b unders: team rest == 1 day, under.
T2 opp-fatigue overs: opponent rest == 1 and own rest >= 2, over.
T3 3-in-4 unders: team's 3rd game in 4 nights, under.
T4 return-from-absence unders: player missed >= 2 straight team games before this one, under.
T5 big-favorite starters under: season-to-date margin gap >= +8 (team minus opp), starter rate >= .7, under.
T6 blowout bench overs: |margin gap| >= 8, starter rate < .3, trailing-10 minutes 8..20, over.
T7 high-pace overs (points, threes): expected possessions (mean of both teams' season avg) in explore top quintile, over.
T8 low-pace unders (points, threes): bottom quintile, under.
T9 weak-defense points overs: opponent points-allowed in explore top quintile, over.
T10 strong-defense points unders: bottom quintile, under.
T11 minutes surge overs: trailing-3 minutes minus season minutes >= +4, over.
T13 teammate-star-absent overs: a teammate with season minutes >= 28 missed team's last 2 games; own minutes 15-32; over.
T14 combo unders (P+R, P+A, R+A, PRA; 2026-12-07 on): under. (validate-only sample; no explore.)
T15 price-band scan: 4 HR price bands x 2 sides (8 tests).
T16 market x side (8 tests, descriptive).
T17 line-bucket x side scan (28 tests, descriptive; bucket edges below).
T18 EV-vs-Pinnacle calibration bands (descriptive, 6 bands): does realised ROI track EV vs Pinnacle's fair 1:1?
T19 rule review: pin_solo/NP1/threes unders/points/assists economic review from record.json (no new test; descriptive).
Untestable here (needs logging): totals/sides/team totals/halves/quarters; alt lines; lineup-confirm timing; live blowout; HR line-posting latency after injury news; hold by time of day.
T17 buckets: assists <=2.5 / 3.5-6.5 / >=7.5; rebounds <=4.5 / 5.5-9.5 / >=10.5; points <=12.5 / 13.5-20.5 / 21.5-27.5 / >=28.5; threes 0.5 / 1.5 / 2.5 / >=3.5. T15 bands: -200..-150, -149..-111, -110..+109, +110..+200. T18 bands of EV vs Pinnacle fair (price vs Pinnacle de-vigged, same line): <-8%, -8..-6, -6..-4, -4..-2, -2..0, >=0.
Added before running (T20-T26): T20 NP1 replication on stored B and C reads, rule as in rules.json np1 (sharp=pinnacle,novig,prophetx>=2, soft=DK,FD,MGM,ESPN,BetOnline,BetRivers>=3, hold<=.15, |sf-tf|>=.03, bet side sf favors at HR price, EV vs sharp fair >=0). T21 same with no EV filter. T22 same with min_split .05. T23-T25 NP1 by market (pts, reb/ast, threes) combined. T26 NP1 EV-filtered by side. Combo unders extras T27 (PRA only), T28 (combo unders & rest==1).
