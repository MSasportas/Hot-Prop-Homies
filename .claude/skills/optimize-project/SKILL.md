---
name: optimize-project
description: Audit and optimize a software project's AI tokens, context, agents, repository, code, workflows and tests. Use for project efficiency audits, maintenance and approved optimization work.
disable-model-invocation: true
---
# Project optimization

Optimize total resources per correctly completed task, not raw token count or code length. Adapt to the actual project; do not impose an architecture, agent team, language or toolchain. Preserve correctness, security, behavior, data integrity, accessibility, reliability, maintainability and existing approval gates.

## Invocation and modes
- `/optimize-project` or `audit`: read-only comprehensive assessment, followed by one prioritized approval request. No project modifications, PRs, installs or setting changes.
- `apply`: implement only a previously approved, identifiable plan; if absent, audit first. Respect exact scope, exclusions and existing authority chain. Approval of an audit is not approval to implement or merge.
- `recheck`: inspect existing baselines, safeguards and changed areas; do not repeat the full audit without evidence of need.
- `status`: summarize the last verified results, limitations and pending decisions; no new expensive investigation.
Interpret natural-language equivalents. If the project coordinator has no checkout, delegate ONE scoped thread with this skill and ask it to confirm the skill and references are accessible. Never simulate an agent or claim a tool ran. Use available tools only. If this skill is not loaded, stop and report the installation issue.

## Workflow
1. **Preflight:** Identify execution surface (local, cloud, coordinator, worker), target repositories, remote/default branch, checkout SHA, dirty state, user decisions, authority chain and task/usage scope. Verify freshness against remote, respecting uncommitted work; do not reset or force-push. If freshness cannot be verified, mark findings provisional. Inspect current capabilities rather than assuming a file is honored. Read [references/01-context.md](references/01-context.md).
2. **Baseline and audit:** Use deterministic inventory, existing metrics, static analysis and targeted reads before AI review. Optional dependency-free inventory helper: `python scripts/inventory.py --repo <repo-root>` relative to this skill folder; locate the actual skill directory rather than assuming it is in the project. Run only if Python and a Git checkout are available. Never read secrets or dump broad logs. Evaluate every audit category in the three references below, using a compact coverage ledger (checked / not applicable / blocked, with evidence). Load one reference at a time, skip clearly inapplicable branches, and do not start redundant threads or agents. Use existing test and audit evidence when current.
   - [references/01-context.md](references/01-context.md): settings, memory, instruction loading, contradictions, agents and orchestration.
   - [references/02-repository.md](references/02-repository.md): structure, historical data, Git, automation, environment, code, performance and tests.
   - [references/03-delivery.md](references/03-delivery.md): prioritization, implementation, verification, permanent standards and measurement.
3. **Decide:** Provide one consolidated, ranked plan with evidence, recurrence, estimated/measured benefit, effort, risk, affected files, validation, exclusions and blockers. Separate documentation drift from operational policy changes. Preserve useful existing practices. Defer marginal/cosmetic changes. Ask once for plan approval; do not require approval for every audit finding. Use a compact report (normally <=400 words, expand for essential evidence).
4. **Implement:** After explicit approval, use one implementation owner/thread unless isolation or parallelism clearly improves total cost. Follow [references/03-delivery.md](references/03-delivery.md). Preserve all mandatory QA, security and shipping requirements; stop if a fundamental discrepancy, unsafe change or new scope needs owner input. No new paid services, credential changes, history rewriting, deletion of valuable data, permission weakening, or production behavior changes without explicit approval. Do not auto-merge unless the user authorized it and every existing gate passes on the final head.
5. **Validate and maintain:** Use deterministic checks first, then proportionate independent review as required. Confirm exact reviewed commit; changes after approval invalidate the approval. Establish minimal persistent standards and regression guards only if justified. Report before/after metrics, unverified items, deferred work and next action. If the environment cannot enforce or observe a requirement, say so; do not invent evidence. Stop when additional benefit no longer justifies cost/risk.

## Universal execution discipline
Use the smallest adequate model/effort, escalate when warranted; do not force low effort for high-risk work. Use relevant existing context and references, avoid repeated exploration, keep logs and output bounded, prefer deterministic operations, avoid speculative fixes. Keep responses direct: confirmation <=15 words, progress <=50, routine <=100, completion <=150, complex <=300; audit plans normally <=400. These are soft user-facing budgets, not limits on reasoning, tests, code or essential disclosures. Do not repeat the request, narrate routine actions, add pleasantries or repeat conclusions. If a report needs more detail, provide it.
