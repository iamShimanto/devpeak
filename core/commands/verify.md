---
name: verify
description: "Verify a change end to end before it ships: tests, reviews, evals and golden runs weighed together into a shippable-or-not call; use it when a change claims to be done."
cost: medium
model_tier: strong
group: quality
---

## Purpose

Verify a change end to end before it ships: tests, reviews, evals and golden runs weighed together into a shippable-or-not call; use it when a change claims to be done.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:quality-director | Makes the final shippable-or-not call. |
| 2 | skill:smoke-check | Proves the surface still works. |
| 3 | skill:code-review | Proves the change was reviewed. |

## Inputs

- The change, its tests and its reviews.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: verdict printed — SHIPPABLE, or NOT SHIPPABLE with what is missing.
```

## Done means

- [ ] Tests, reviews and evals were weighed together, not one alone.
- [ ] A NOT SHIPPABLE verdict names exactly what is missing.
- [ ] Nothing ships on a promise; every claim has evidence.
