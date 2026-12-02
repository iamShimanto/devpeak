---
name: scope
description: "Fix the scope of a milestone: what is in, what is out, and what would expand it; use it when a milestone keeps growing."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Fix the scope of a milestone: what is in, what is out, and what would expand it; use it when a milestone keeps growing.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Writes the in-list and the out-list for the milestone, and names the expansion trigger. |
| 2 | skill:milestone-plan | Checks the scope against the milestone's exit criteria and records in, out, and the trigger. |
| 3 | skill:project-brief | Records the scope against the brief milestones. |

## Inputs

- The milestone and the spec section behind it.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: scope written — in, out, and what would expand it.
```

## Done means

- [ ] The out-list is as explicit as the in-list.
- [ ] Expansion needs a named trigger, not a quiet addition.
- [ ] Anything added later is measured against this scope.
