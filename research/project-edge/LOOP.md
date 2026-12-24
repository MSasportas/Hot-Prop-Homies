# Project Edge loop (standing process)

Continuous, weekly. Owner: Researcher. Gate: Data Scientist. Independent validator: QA (a separate spawned activation). Sharps decide rule changes. Matt approves anything that goes live. This reuses the existing Researcher and Lab; it adds no new agent and no new authority. Rules, code, the Record and `CLAUDE.md` are never changed by the loop itself.

## Roles

| Role | Does | Cannot |
|---|---|---|
| Researcher | Runs the cycle, owns this folder, appends registry rows, proposes Lab entries | Promote a finding to a rule |
| Data Scientist | Names samples, pre-registers, computes counts and BH, classifies | Change a rule |
| NHL / NBA Sharp | Supply hypotheses, review results, decide whether a rule changes | Skip the DS sample or the registry |
| QA (separate activation) | Adversarially recomputes headline claims from raw records, own code | Share code or numbers with the author beforehand |
| CEO | Routes, merges after QA SHIP, brings live changes to Matt | Merge without QA SHIP |
| Engineer | Builds logging, scripts, PRs | Originate logic |
| Matt | Approves any live rule or posting change | |

## Cycle (one per week, or when a trigger fires)

1. **Review.** Pull main. Read [README.md](README.md), the Record, status.json, and what logged since the last cycle (prospective closes, watch cards, Lab tracks). Update the classification inputs.
2. **Hypothesize.** Each Sharp adds ranked hypotheses (prior x testability). Anything not testable with stored data becomes a logging spec in [BACKLOG.md](BACKLOG.md), not a guess.
3. **Pre-register.** Before any outcome is read: the DS writes the test list, the split, the pass bar and the count it charges against, and appends rows to [REGISTRY.md](REGISTRY.md). Amendments are logged, not hidden. Strict standard: Hard Rock posted price, flat 1u, night-clustered errors, BH at q < 0.10 over the full registry, no alpha reset.
4. **Test.** Run the registered tests once. Scripts live in this folder and read repo data read-only. Nothing is tuned on the holdout.
5. **Adversarial validation.** QA, in its own activation, recomputes the headline claims from the raw files with its own code and reports CONFIRMED, REFUTED or PARTIAL per claim ([validation/](validation/)). The cycle is not closed until this exists. A REFUTED claim is corrected in the docs before anything else moves.
6. **Document.** DS classifies ([STRATEGY_CLASSIFICATION.md](STRATEGY_CLASSIFICATION.md)), Researcher updates README status and BACKLOG. Docs-only PRs get light QA; any code or logging PR gets full QA.
7. **Decide.** The Sharp decides whether a finding becomes a rule proposal. A proposal goes CEO, then Matt if it affects live betting. Default is no change.

## Holdout rule
- The only clean holdout is data from **2026-12-25** onward. Everything before it has been seen by the team, including the December downswing.
- Each holdout is evaluated once. If a rule is amended after the holdout is read, the holdout is spent and a new forward window starts the day of the amendment.
- Pseudo-holdouts inside old data are labelled as such and never count as validation.
- A rule is VALIDATED only on post-registration live data: n >= 300 bets, >= 30 nights, BH q < 0.10, CLV >= 0 with >= 70% close coverage, calibration slope CI containing 1, no unexplained defect ([ds/PREREG.md](ds/PREREG.md)).

## Resume triggers (start an off-cycle run)
- Prospective true-close coverage reaches 70% in either sport (X2): run the CLV test.
- Any forward watch reaches its judged n (W1 150, W2 100 each, X5 300, X6 100).
- A new data series lands from a logging spec with n >= 300 sides per cell.
- A Lab track reaches 100 graded bets or trips its leash.
- A pipeline defect changes what the data means (for example a stats-source failure).
- Matt or the CEO names a new edge idea (routed through `ideas/inbox.md`).
- Four weeks pass with none of the above: run a light review cycle anyway.

## Guardrails
- No paid data, no odds keys or secrets in any file ([CLAUDE.md](../../CLAUDE.md) Fixed items).
- Research files here are never the Record and never append to it.
- NHL has no true close; never present the 45-minute read as CLV.
