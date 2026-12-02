---
name: start
description: "Guided onboarding for a new project: ask the goal, stack and constraints, then write the project brief; use it when starting anything new."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Guided onboarding for a new project: ask the goal, stack and constraints, then write the project brief; use it when starting anything new.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Asks the goal, stack and constraints, one round of questions first. |
| 2 | skill:start | Runs the onboarding flow and writes the project brief. |

## Inputs

- The goal in one sentence, from the user.
- The stack and constraints, once the producer asks for them.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: brief written at design/project-brief.md — goal, stack, constraints, milestones.
```

## Done means

- [ ] The brief exists and states the goal in the user's own words.
- [ ] Stack and constraints are recorded, not assumed.
- [ ] Milestones are listed and the next step is named.
