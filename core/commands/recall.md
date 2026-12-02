---
name: recall
description: "Recall what the studio already knows about a project before planning: decisions, conventions and past incidents, so the same mistake is not made twice; use it at the start of any plan or build."
cost: low
model_tier: fast
group: memory-docs
---

## Purpose

Recall what the studio already knows about a project before planning: decisions, conventions and past incidents, so the same mistake is not made twice; use it at the start of any plan or build.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:memory-keeper | Runs the memory search over sessions, facts, and approved instincts — pending instincts are never returned as rules. |
| 2 | skill:memory-search | Ranks the hits and hands the planner live instincts, governing facts, and rhyming incidents, each cited. |

## Inputs

- The work about to start.
- The memory in `.devpeak/memory/` for the project.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: recall printed — live instincts, governing facts, rhyming incidents, each cited.
```

## Done means

- [ ] The recall cites the record each item comes from.
- [ ] Past incidents that apply are listed, not forgotten.
- [ ] Anything the recall contradicts is raised before planning.
