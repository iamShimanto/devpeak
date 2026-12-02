---
name: status
description: "Report where the project stands: done, in flight, blocked, and next; use it when someone asks for a status update."
cost: low
model_tier: fast
group: start-plan
---

## Purpose

Report where the project stands: done, in flight, blocked, and next; use it when someone asks for a status update.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Reads the brief, spec and task list and reports done, in-flight, blocked and next. |
| 2 | skill:sprint-status | Writes the cited status, reviews the risk-register, and judges the done line. |
| 3 | skill:project-brief | Keeps the status tied to the brief milestones, not to memory. |

## Inputs

- The brief, spec and current task list.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: status printed — done, in flight, blocked (with the blocker), next.
```

## Done means

- [ ] Every claim cites the task or milestone it comes from.
- [ ] Blocked work names its blocker and who can unblock it.
- [ ] The next step is one task, not a direction.
