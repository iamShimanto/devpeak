---
name: test
description: "Write tests for one module: unit tests for behaviour and edges, integration tests across boundaries; use it when a module needs tests or its tests are too weak."
cost: medium
model_tier: default
group: quality
---

## Purpose

Write tests for one module: unit tests for behaviour and edges, integration tests across boundaries; use it when a module needs tests or its tests are too weak.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:test-engineer | Writes unit tests for behaviour and edges, tests that can fail. |
| 2 | skill:unit-test | Runs the unit-test flow. |
| 3 | skill:integration-test | Runs the integration-test flow across module boundaries. |

## Inputs

- The module and the behaviours it must prove.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: tests written — unit and integration, every behaviour covered, all pass.
```

## Done means

- [ ] Every behaviour has a test that fails when the code is deleted.
- [ ] Edges and error cases are covered, not only the happy path.
- [ ] All tests pass.
