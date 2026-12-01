---
name: recall
description: Recall what the studio already knows about a project before planning: decisions, conventions and past incidents, so the same mistake is not made twice; use it at the start of any plan or build.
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
| 1 | agent:producer | Reads the session log and memory files and lists what applies to this work. |
| 2 | skill:project-brief | Checks the recall against the brief before planning starts. |

## Requires

Peak Memory is Phase 6; until then this command reads the session log and the project's memory files by hand.

## Inputs

- The work about to start.
- The session log and memory files for the project.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: recall printed — decisions, conventions and incidents that apply to this work.
```

## Done means

- [ ] The recall cites the record each item comes from.
- [ ] Past incidents that apply are listed, not forgotten.
- [ ] Anything the recall contradicts is raised before planning.
