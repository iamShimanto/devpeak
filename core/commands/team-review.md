---
name: team-review
description: "Run the review crew for a change: the code reviewer checks it, the quality director makes the final call; use it when a change claims to be done."
cost: medium
model_tier: strong
group: team
---

## Purpose

Run the review crew for a change: the code reviewer checks it, the quality director makes the final call; use it when a change claims to be done.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:code-reviewer | Reviews from a fresh context: scope, correctness, security basics, readability, coverage. |
| 2 | agent:quality-director | Makes the final shippable-or-not call. |
| 3 | skill:code-review | Runs the review flow and records the verdict. |

## Inputs

- The finished change and its test results.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: review crew finished — verdict printed: SHIPPABLE, or NOT SHIPPABLE with what is missing.
```

## Done means

- [ ] The review was done from a fresh context.
- [ ] The quality director weighed tests, reviews and evals together.
- [ ] A NOT SHIPPABLE verdict names exactly what is missing.
