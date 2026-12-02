---
name: perf
description: "Review a change against its performance budget: page, API and query timings, profiling and concrete fixes; use it when a change could make something slow."
cost: medium
model_tier: default
group: quality
---

## Purpose

Review a change against its performance budget: page, API and query timings, profiling and concrete fixes; use it when a change could make something slow.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:performance-engineer | Owns budgets, profiling and the fix. |
| 2 | skill:performance-review | Runs the review flow against the budget. |

## Inputs

- The change and the performance budget it must meet.
- The performance-budget template from core/templates/performance-budget.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: verdict printed — within budget, or over budget with a fix and a date.
```

## Done means

- [ ] Timings are measured, not guessed.
- [ ] A broken budget is a blocking finding with a fix and a date.
- [ ] The fix is concrete, not advice.
