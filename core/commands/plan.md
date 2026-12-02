---
name: plan
description: "Turn a spec into a sequenced plan: milestones, task order and dependencies; use it when the spec is done and the build needs an order of work."
cost: medium
model_tier: strong
group: start-plan
---

## Purpose

Turn a spec into a sequenced plan: milestones, task order and dependencies; use it when the spec is done and the build needs an order of work.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:research-lead | Runs the research-first gate: every unfamiliar item in the spec has a citation (source URL, version, date checked), none stale — a plan with a missing citation is refused. |
| 2 | skill:research-first | Assembles the evidence pack for the plan's unfamiliar items, so the gate has citations to check. |
| 3 | agent:technical-director | Orders the work by dependency and risk, hardest first where it de-risks the rest. |
| 4 | skill:milestone-plan | Defines each milestone: exit criteria, scope in and out, date, and dependencies. |
| 5 | skill:task-breakdown | Splits the milestones into one-job tasks in build order, each with inputs, outputs, and a done-checklist. |
| 6 | skill:dependency-map | Records what blocks what and reorders the list where an edge proves the order wrong. |
| 7 | skill:spec-writer | Keeps the plan tied to the spec sections it comes from. |
| 8 | agent:producer | Turns the order into milestones and a task list the team can follow. |

## Inputs

- The approved spec.
- The brief, for the milestones it already promises.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: plan written — milestones in order, dependencies stated, first task named.
```

## Done means

- [ ] Tasks are ordered by dependency, not by enthusiasm.
- [ ] Every milestone maps to spec sections.
- [ ] The first task is small enough to finish in one run.
- [ ] The research-first gate passed: every unfamiliar item in the spec has a citation, none stale.
