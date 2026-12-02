---
name: summary
description: "Write the end-of-session summary: goal, decisions, files changed, tests, open risks; use it at the end of every session."
cost: low
model_tier: fast
group: memory-docs
---

## Purpose

Write the end-of-session summary: goal, decisions, files changed, tests, open risks; use it at the end of every session.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:memory-keeper | Writes the summary from the session log into `.devpeak/memory/sessions/`, with `scripts/peak_memory.py session`. |
| 2 | skill:session-summary | Checks the summary against the log: every file listed was changed, every test listed ran. |

## Inputs

- What the session did: goal, decisions, files, tests, risks.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: summary written — goal, decisions, files changed, tests, open risks.
```

## Done means

- [ ] The summary states the goal and whether it was reached.
- [ ] Files changed and tests run are listed.
- [ ] Open risks are listed with their owners.
