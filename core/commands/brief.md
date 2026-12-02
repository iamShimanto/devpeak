---
name: brief
description: "Turn a goal into a one-page project brief: milestones and a task list; use it after start or whenever a goal needs pinning down before any spec work."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Turn a goal into a one-page project brief: milestones and a task list; use it after start or whenever a goal needs pinning down before any spec work.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Asks one round of questions first, then writes the brief. |
| 2 | skill:project-brief | Writes design/project-brief.md from the answers. |

## Inputs

- The goal, with the stack and constraints already known.
- The brief template from core/templates/brief.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: brief written — goal, milestones, task list, risks noted.
```

## Done means

- [ ] The brief fits on one page and a stranger could pick it up cold.
- [ ] Milestones have owners in the flow, not just names.
- [ ] Open questions are listed, not hidden.
