---
name: sprint
description: "Plan one sprint from the task list: what fits, what waits, and the done line; use it when the team works in fixed-length sprints."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Plan one sprint from the task list: what fits, what waits, and the done line; use it when the team works in fixed-length sprints.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Picks the tasks that fit the sprint and says plainly what waits. |
| 2 | skill:sprint-plan | Checks the fill against capacity, writes the done line, and orders the dependencies inside the sprint. |
| 3 | skill:project-brief | Records the sprint against the brief milestones. |

## Inputs

- The task list and the sprint length.
- What is already in flight, if anything.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: sprint planned — tasks in, tasks waiting, done line stated.
```

## Done means

- [ ] The sprint holds what fits, not what is wished for.
- [ ] Waiting tasks are named, not dropped silently.
- [ ] The done line is a testable state, not a date alone.
