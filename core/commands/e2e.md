---
name: e2e
description: "Write an end-to-end test for one user journey: seeded data, stable selectors, the real app running, no flaky waits; use it when a journey must be proven from the user's side."
cost: medium
model_tier: default
group: quality
---

## Purpose

Write an end-to-end test for one user journey: seeded data, stable selectors, the real app running, no flaky waits; use it when a journey must be proven from the user's side.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:e2e-engineer | Writes the journey test: seeded data, stable selectors, flaky-test triage. |
| 2 | skill:e2e-test | Runs the end-to-end flow. |

## Inputs

- The user journey, step by step.
- The app running, with seeded data.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: journey test written — passes from first click to final confirmation, no flaky waits.
```

## Done means

- [ ] The journey passes from the user's side, not from a mock.
- [ ] Selectors are stable, not tied to layout text.
- [ ] The test passes twice in a row without flakiness.
