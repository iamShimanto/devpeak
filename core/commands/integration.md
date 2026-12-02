---
name: integration
description: "Test across module boundaries: service plus repository plus route against a real test database; use it when layers must be proven to work together, not just alone."
cost: medium
model_tier: default
group: quality
---

## Purpose

Test across module boundaries: service plus repository plus route against a real test database; use it when layers must be proven to work together, not just alone.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:test-engineer | Writes the integration test across the layers. |
| 2 | skill:integration-test | Runs the integration-test flow. |

## Inputs

- The modules and the boundary between them.
- A real test database.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: integration test written — service, repository and route proven together, all pass.
```

## Done means

- [ ] The test runs against a real test database, not a mock of everything.
- [ ] The layers are proven together, not only alone.
- [ ] All tests pass.
