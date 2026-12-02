---
name: tasks
description: "List the tasks for a milestone from the spec: one job per task, in build order; use it when the plan exists and the next run needs its task list."
cost: low
model_tier: default
group: start-plan
---

## Purpose

List the tasks for a milestone from the spec: one job per task, in build order; use it when the plan exists and the next run needs its task list.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Splits the milestone into one-job tasks in build order. |
| 2 | skill:task-breakdown | Writes each task's inputs, outputs, and done-checklist, and checks the order against the dependency-map. |
| 3 | skill:project-brief | Keeps the task list tied to the brief milestones. |

## Inputs

- The milestone and the spec section behind it.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: task list written — one job per task, in build order, each with its done-checklist.
```

## Done means

- [ ] Each task is one job, finishable in one run.
- [ ] Tasks are ordered so each one builds on the last.
- [ ] No task hides two jobs behind one name.
