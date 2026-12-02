---
name: integrate
description: "Integrate one external service: client, contract, error handling and a test that does not hit the live service; use it when a feature needs a third-party API, queue or store."
cost: medium
model_tier: default
group: build
---

## Purpose

Integrate one external service: client, contract, error handling and a test that does not hit the live service; use it when a feature needs a third-party API, queue or store.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:api-developer | Owns the integration: contract, client, error shape. |
| 2 | skill:build-api | Runs the endpoint flow for the integration's surface. |

## Inputs

- The external service's contract and credentials plan (env only, never in code).
- The spec section for the integration.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: integration built — contract matched, errors handled, tests pass without hitting the live service.
```

## Done means

- [ ] Credentials live in env only, never in code.
- [ ] The integration's failures are handled, not hidden.
- [ ] Tests run without the live service.
