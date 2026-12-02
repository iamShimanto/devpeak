---
name: estimate
description: "Estimate a spec in writing: size per milestone and what could move it; use it when someone asks how big a job is before committing to it."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Estimate a spec in writing: size per milestone and what could move it; use it when someone asks how big a job is before committing to it.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Sizes each milestone from the spec and names the uncertainty on each. |
| 2 | skill:estimate | Writes the estimate: size per milestone with its reason and uncertainty, what would move each number, and the biggest risk. |
| 3 | skill:spec-writer | Records the estimate against the spec tasks it sizes. |

## Inputs

- The approved spec.
- The rigor profile from project.yaml, if the project sets one.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: estimate written — size per milestone, uncertainty stated, biggest risk named.
```

## Done means

- [ ] Every milestone has a size and a reason for it.
- [ ] The estimate says what would make it wrong.
- [ ] No milestone is sized from memory alone; each cites its spec section.
