# Orchestration: routing, ownership, QA proof, spawn log

CEO policy lives in the root `CLAUDE.md`; this page holds the detail. Nothing here changes any agent's authority.

## Task routing matrix

| Task | Spec owner (one) | Builds | Must sign off | Merge needs |
|---|---|---|---|---|
| NHL/NBA rule, threshold, eligibility | that sport's Sharp, after DS names the sample | Engineer | DS (math), QA | QA SHIP + attestation |
| Record, model, grading, evidence | Data Scientist | Engineer | QA | QA SHIP + attestation |
| New edge idea / `lab.json` entry | Researcher | Researcher (research/, lab.json); code via Engineer | Sharp decides promotion | QA if code or rules change |
| Page, layout, copy, Discord format | UX Expert (spec) | Engineer | UX, QA at 320/380/430 | QA SHIP + Page check green |
| Pipeline, workflow, scripts, tests | Engineer (self-spec, or the requesting agent) | Engineer | QA | QA SHIP + attestation |
| Agent files, orchestration, CLAUDE.md | CEO decides, Engineer builds | Engineer | QA | QA SHIP + attestation |
| Docs only (`docs/`, `ideas/`) | requesting agent | Engineer | light QA (read and consistency check by a real QA spawn) | QA SHIP (light) + attestation |
| Brand | Brand Strategist, then UX | Engineer | UX, QA | QA SHIP + Page check |
| Project Edge research loop (standing process, weekly) | Researcher, per `research/project-edge/LOOP.md` | Researcher (research files); logging or code via Engineer | DS gate (pre-registration, BH over the one registry); QA validates in a separate activation; Sharps decide rule changes; Matt approves anything live | QA SHIP + attestation (light for docs only, full for code or logging) |

## One owner, one PR
The CEO names one spec owner per task. The Engineer checks open PRs for the same task before opening one and pushes to the existing PR if found (this stopped duplicates like PRs 39-42). Same-day small changes from one owner share one PR. CEO closes any duplicate.

## QA proof (what is enforced)
`.github/workflows/qa-gate.yml` runs `scripts/check_qa_attestation.py` on every PR. A PR passes only when its body has:

`<!-- qa-attestation: {"agent":"qa","activation_id":"a…","reviewed_sha":"<40-hex>","verdict":"SHIP","depth":"full","instruction_version":"<qa.md blob>"} -->`

with `reviewed_sha` equal to the PR head, a harness-shaped activation id, and the current `qa.md` blob. Any push after QA changes the head and voids it; the check re-runs on push and on body edits. The CEO generates the line with `scripts/spawn_log.py attest`, copying the QA subagent's id from the Agent tool result.

**Limits (stated plainly):**
- The check proves the verdict is bound to one commit and carries an activation id. It cannot prove the id is real: the id is a string the CEO writes. Genuine-execution evidence is the harness `agentId` in the session's tool result.
- The check only blocks merging if it is a *required* status check. That is a GitHub setting (Settings > Branches > require "QA gate (attestation)"); it needs Matt.
- No PR type bypasses QA. `depth` is `light` or `full`; CI allows `light` only when every changed file is under `docs/` or `ideas/` (from the PR file list), otherwise `full` is required. CI cannot measure how deep the review really was; it relies on QA's report.

## Spawn log (what is observable)
Verified in a Claude Code Projects cloud thread (Dec 13 2026, controlled test, see `docs/orchestration-verification.md`):

| Item | Observable? | Source |
|---|---|---|
| Subagent launch, distinct activation id | Yes | Agent tool result `agentId`, plus `tool_uses`, `duration_ms`, `subagent_tokens` |
| Separate execution | Yes | subagent's own shell PID differs from the parent's |
| Reference files read | Only subagent's own report | no transcript file is exposed in the container |
| Runtime model | **No.** Only the subagent's self-report | stored as `model_source: self_report`, `runtime_model_verified: null` |
| Hooks / transcript records | Not exposed here | none available in the thread container |

`scripts/spawn_log.py` appends one JSONL line per activation to `.claude/spawn-log.jsonl` (gitignored, so no commit per event; 256 KB cap rotating to one `.1` file; fixed short fields; no prompts, file contents or secrets; no AI calls). Fields: task, agent, activation_id, configured_model, runtime_model, runtime_model_verified (null unless harness-sourced), model_source, instruction_version (git blob of the agent core), ref_files, status, tool_uses, duration_ms, reviewed_sha, verdict, depth. Search: `spawn_log.py search --task T --agent qa --sha S`. The log is per-session storage: it is not durable across containers; the durable record of QA is the attestation line in the PR body.

## Make the QA gate block merges (Matt, once, GitHub settings)
The exact check name (verified from the check-runs API on PR 63, GitHub Actions) is **`QA gate (attestation)`**; that is the string branch protection matches and what the PR checks list shows. `main` has no protection today, so the check is advisory until this is done.

The data bot pushes straight to `main` every 10 minutes. A required status check also rejects direct pushes whose commit has not passed it, so protect with a **ruleset that lets GitHub Actions bypass** (steps not tested against the live UI; wording may differ slightly):
1. github.com/MSasportas/Hot-Prop-Homies > Settings > Rules > Rulesets > New ruleset > New branch ruleset.
2. Name it `QA gate`. Enforcement status: Active.
3. Bypass list > Add bypass > choose **GitHub Actions** (the bot). If it is not offered, stop and tell the CEO: do not enable the rule.
4. Target branches > Add target > Include default branch.
5. Tick "Require status checks to pass". Add checks > search `QA gate` > pick **QA gate (attestation)**. If it is not listed, open any PR once so GitHub has seen it, then search again. Optionally add `Page check (phone widths)`.
6. Create.
7. Within 20 minutes confirm the data bot still pushes (a new `run:` commit on main). If not, set the ruleset to Disabled and tell the CEO.
