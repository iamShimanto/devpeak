---
name: golden
description: "Run a skill's golden run and record the result: cost, context used and pass or fail; use it when a skill must be proven, or when a skill has already lost once."
cost: medium
model_tier: default
group: quality
---

## Purpose

Run a skill's golden run and record the result: cost, context used and pass or fail; use it when a skill must be proven, or when a skill has already lost once.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:eval-engineer | Owns golden runs: writes them, runs them, records cost. |
| 2 | skill:unit-test | Provides the test the golden run is judged by. |
| 3 | skill:tdd | Keeps the golden run test-first where it builds behaviour. |
| 4 | skill:context-measure | Records the context the golden run used, full load and descriptions-first. |
| 5 | skill:eval-set | Writes the eval set the golden run is judged by, when the skill is an AI or RAG skill. |

## Inputs

- The skill and its golden run, as written in the skill file.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: golden run recorded — pass or fail, cost and context used, next action named.
```

## Done means

- [ ] The golden run ran as written in the skill file.
- [ ] Cost and context used are recorded.
- [ ] A skill that loses twice is deleted or rewritten, per the eval rule.
