---
name: regression
description: "Run the regression set for a change: the tests that guard what already worked; use it when a change touches shared code or a fix claims to be safe."
cost: medium
model_tier: default
group: quality
---

## Purpose

Run the regression set for a change: the tests that guard what already worked; use it when a change touches shared code or a fix claims to be safe.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:e2e-engineer | Runs the regression journeys end to end. |
| 2 | skill:regression-test | Runs the regression set that guards what already worked, and names the first break. |

## Inputs

- The change and the journeys it could affect.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: regression printed — journeys run, pass or the first break named.
```

## Done means

- [ ] Every affected journey ran, not only the changed one.
- [ ] A break names the journey and the change that broke it.
- [ ] Nothing that worked before is broken now.
