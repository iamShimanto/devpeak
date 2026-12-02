---
name: health
description: "Check the health of a running service: its health endpoint, its dependencies and its recent errors; use it when a deploy lands and whenever something feels wrong."
cost: low
model_tier: fast
group: ship
---

## Purpose

Check the health of a running service: its health endpoint, its dependencies and its recent errors; use it when a deploy lands and whenever something feels wrong.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:monitoring-engineer | Owns the health answer: endpoint, dependencies, and what healthy means. |
| 2 | skill:health-check | Defines the endpoint, the probes, and the three states. |
| 3 | skill:smoke-check | Runs the smoke-check flow against the live service. |

## Inputs

- The service and its health endpoint.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: health printed — endpoint, dependencies, recent errors: healthy or the first problem named.
```

## Done means

- [ ] The health endpoint answers quickly and honestly.
- [ ] Dependencies are checked, not assumed up.
- [ ] Recent errors are listed, not hidden.
