---
name: python
description: "Set up one FastAPI service the standard way: layout, routers, Pydantic schemas, dependencies, error shape, health endpoint and a test; use it when the spec calls for a new FastAPI service or a new feature in one."
cost: medium
model_tier: default
group: build
---

## Purpose

Set up one FastAPI service the standard way: layout, routers, Pydantic schemas, dependencies, error shape, health endpoint and a test; use it when the spec calls for a new FastAPI service or a new feature in one.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:python-specialist | Owns the service: framework choice, architecture, layout. |
| 2 | skill:fastapi-setup | Runs the service flow with the test client. |

## Inputs

- The service's purpose and its first endpoints.
- The stack doc core/stacks/python.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: FastAPI service set up — validated by Pydantic, tests use the test client, health answers.
```

## Done means

- [ ] Requests are validated by Pydantic before they reach handlers.
- [ ] Tests use the test client, not the live server.
- [ ] The health endpoint answers without authentication.
