---
name: brainstorm
description: "Explore options for a goal before committing to one: approaches, trade-offs and a recommendation; use it when the goal is clear but the shape is not."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Explore options for a goal before committing to one: approaches, trade-offs and a recommendation; use it when the goal is clear but the shape is not.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Frames the goal and the constraints that rule approaches out. |
| 2 | skill:brainstorm | Explores two or three approaches with honest trade-offs and one recommendation. |
| 3 | skill:project-brief | Records the chosen approach in the brief once the user picks it. |

## Inputs

- The goal and what is already known about it.
- Constraints that rule approaches out.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: approaches compared, one recommended, choice recorded in the brief.
```

## Done means

- [ ] At least two real approaches were compared, not one dressed up.
- [ ] Trade-offs name what is lost, not only what is gained.
- [ ] The recommendation is one approach, and the user picked it.
