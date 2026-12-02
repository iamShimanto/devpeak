---
name: compare
description: "Compare two or more approaches for one decision — stack, library, or shape — on the same criteria; use it when a choice is contested or expensive to reverse."
cost: low
model_tier: default
group: start-plan
---

## Purpose

Compare two or more approaches for one decision — stack, library, or shape — on the same criteria; use it when a choice is contested or expensive to reverse.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Scores each option on the same criteria: fit, cost, risk, reversibility. |
| 2 | skill:compare-options | Scores every option on the agreed criteria, in one table, and records the decision with its reversal cost. |
| 3 | skill:spec-writer | Records the comparison and the decision in the spec. |

## Inputs

- The options and the decision they serve.
- The criteria, agreed before scoring.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: comparison written — same criteria for every option, one decision recorded.
```

## Done means

- [ ] Every option is scored on the same criteria.
- [ ] The decision names its reason and its reversal cost.
- [ ] No option is scored on criteria invented after the fact.
