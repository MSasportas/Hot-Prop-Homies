# Orchestration tracking: verification run (2026-12-13)

Controlled test from the implementation thread: one real `qa` subagent was spawned with a fixed probe (run `echo $$`, read 5 lines of `.claude/agent-ref/qa.md`, report its model).

| Evidence | Value | Class |
|---|---|---|
| Activation id | `a52cac29ea007627e` | harness-provided |
| Tool uses / duration / tokens | 1 / 4053 ms / 54411 | harness-provided |
| Subagent shell PID vs parent shell PID | 570 vs 574 (separate processes) | observed output |
| Ref file read | first lines of qa.md quoted back, match the file | subagent report, checkable |
| Model | "Sonnet 5.5 (claude-sonnet-5-5)", matches the configured model | **self-report only; not verified** |
| Session/agent id visible to the subagent | "not visible" | |

Conclusions: genuine independent execution is demonstrable (distinct activation id, separate process, harness metrics). Runtime model is NOT observable by tooling; no transcript or hook records are exposed in the cloud container (`~/.claude` holds no per-agent transcript). Activation ids cannot be validated by CI; the gate binds QA's verdict to the exact head SHA and requires an id, which blocks accidental role simulation and stale approvals, not deliberate forgery by the CEO.
