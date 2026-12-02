---
name: roadmap
description: "Sketch the roadmap beyond the current milestone: what follows, in what order, and what would change it; use it when the next milestone is clear but the ones after it are not."
cost: medium
model_tier: default
group: start-plan
---

## Purpose

Sketch the roadmap beyond the current milestone: what follows, in what order, and what would change it; use it when the next milestone is clear but the ones after it are not.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Lays out the milestones after the current one, in order. |
| 2 | skill:roadmap | Orders the themes, names what each depends on and unlocks, and writes the change-triggers. |
| 3 | agent:technical-director | Flags the technical decisions each later milestone depends on. |
| 4 | skill:project-brief | Records the roadmap against the brief. |

## Inputs

- The brief and the current milestone.
- Known future goals, even if rough.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: roadmap written — later milestones in order, dependencies and change-triggers stated.
```

## Done means

- [ ] Later milestones are ordered, not a pile.
- [ ] Each milestone states what it depends on.
- [ ] Change-triggers are written down, so a pivot is a decision, not a surprise.
