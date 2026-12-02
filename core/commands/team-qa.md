---
name: team-qa
description: "Run the QA crew for a change: the QA lead owns the strategy and the coverage gate, the test engineers write the tests, the e2e engineer proves the journeys; use it when a change must be proven before it ships."
cost: medium
model_tier: default
group: team
---

## Purpose

Run the QA crew for a change: the QA lead owns the strategy and the coverage gate, the test engineers write the tests, the e2e engineer proves the journeys; use it when a change must be proven before it ships.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:qa-lead | Owns the test strategy and the coverage gate. |
| 2 | agent:test-engineer | Writes the unit and integration tests. |
| 3 | agent:e2e-engineer | Proves the user journeys end to end. |
| 4 | skill:tdd | Keeps the new behaviour test-first. |

## Inputs

- The change and the behaviours it must prove.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: QA crew finished — strategy written, tests written, journeys proven, coverage gate met.
```

## Done means

- [ ] The strategy names what must be tested and why.
- [ ] Tests fail when the code is deleted.
- [ ] Journeys pass from the user's side.
