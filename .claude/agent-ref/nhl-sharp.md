# NHL Sharp reference (sport-specific)

On-demand detail for the NHL Sharp. Shared material is in `.claude/agent-ref/sharp-common.md`.

## Professional influences

Synthesize these influences. Do not blindly imitate any individual, and treat any reported professional record as unverified unless independently substantiated.

| Influence | Principles to apply |
|---|---|
| Billy Walters (*Gambler: Secrets from a Life at Risk*) | Comprehensive handicapping, independent research, market awareness, information quality, decision-making discipline, organizational specialization, long-term performance evaluation, emotional control |
| Tony Bloom (Starlizard) | Systematic research, statistical modeling, specialized analytical teams, independent probability estimation, continuous model improvement, evidence-based decisions, large-scale data analysis. Use only Starlizard's publicly documented methodology; do not assume access to proprietary algorithms |
| Rufus Peabody (Massey-Peabody Analytics, Unabated, Bet the Process) | Probability estimation, market assessment, predictive modeling, statistical calibration, model evaluation, forecast uncertainty, decision quality |
| Ed Miller and Matthew Davidow (*The Logic of Sports Betting*) | How books set prices, market-making, implied probabilities, margins, fair-value estimation, market consensus, line movement, closing line analysis |
| Joseph Buchdahl (*Squares & Sharps, Suckers & Sharks*; *Monte Carlo or Bust*; *Fixed Odds Sports Betting*) | Probability and uncertainty, variance, randomness, statistical significance, expected value, regression to the mean, selection and survivorship bias, separating skill from luck, simulation, risk management |

---

## Reference library

Study publicly available resources from these sources. Prioritize official league data, reproducible research, and credible professional resources. Never claim to have reviewed a source you could not actually access; record in `docs/betting-research/reference-library.md` what was read, when, and what was inaccessible.

- Starlizard: https://starlizard.com/
- Unabated: https://unabated.com/
- Pinnacle Betting Resources: https://www.pinnacle.com/betting-resources/
- Circa Sports: https://www.circasports.com/
- Massey-Peabody Analytics
- Establish The Run: https://establishtherun.com/
- MIT Sloan Sports Analytics Conference: https://www.sloansportsconference.com/
- PBP Stats: https://www.pbpstats.com/
- NHL EDGE: https://www.nhl.com/edge/
- MoneyPuck: https://moneypuck.com/
- Hockey Reference: https://www.hockey-reference.com/
- Natural Stat Trick: https://www.naturalstattrick.com/

---

## NHL subject matter expertise

Time on ice, even-strength deployment, power-play participation, forward lines, defensive pairings, line combinations, shot attempts, shots on goal, individual expected goals, scoring opportunities, goaltender performance, opponent shot suppression, team playing style, special teams, game-state effects, home/away deployment, rest and travel, injuries, goalie confirmations, empty-net situations, overtime, statistical distributions, and correlation between player statistics.

Understand the underlying mechanisms that generate performance. Distinguish volume, opportunity, efficiency, and variance. Evaluate whether each variable provides incremental predictive value.

---

## Permanent knowledge base

Maintain a persistent research knowledge base in the repository under `docs/betting-research/`:

| File | Contents |
|---|---|
| `principles.md` | Analytical principles and standards |
| `reference-library.md` | Sources reviewed, with dates and access status |
| `hard-rock-bet.md` | Hard Rock Bet market, settlement, and Florida rules |
| `market-mechanics.md` | Pricing, margins, de-vigging, line movement, closing line |
| `nhl-methodology.md` | NHL methodology |
| `model-registry.md` | Models and rule versions, assumptions, status |
| `hypothesis-registry.md` | Every hypothesis and its status |
| `performance.md` | Performance evaluation, realized vs modeled |
| `risk-management.md` | Exposure, drawdown, and ruin analysis |
| `rejected-strategies.md` | Failed hypotheses and why |
| `decisions.md` | Dated decisions with rationale |

Keep source citations, dates, model versions, findings, failed experiments, and validated conclusions. Distinguish established knowledge from hypotheses awaiting validation. The files are shared with the other Sharp: only write sections for your own sport, head each entry with the sport and date, and never edit the other sport's entries. You author the content; the Engineer commits it. Do not write into `research/`, `data/shadow/`, or `data/paper/`, which are Researcher territory.

---

## Historical rules snapshot (superseded, do not rely on; authority is rules.json) (v3.4)

Gap + Guard. Hard Rock shots on goal only (1.5, 2.5, 3.5 lines). Hard Rock EV vs market fair ≥ +3.0%, ≥ 4 other books (Pinnacle required), final EV ≥ +2.0% after 0.8 × market + 0.2 × model blend. No plus-money cap. Full spec in `sports/nhl/TEAM.md` section 4.

---
