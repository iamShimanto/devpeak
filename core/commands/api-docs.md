---
name: api-docs
description: Write the API documentation for a service: endpoints, request and response shapes, status codes and errors; use it when an API is added or changed.
cost: low
model_tier: default
group: memory-docs
---

## Purpose

Write the API documentation for a service: endpoints, request and response shapes, status codes and errors; use it when an API is added or changed.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:api-developer | Owns the API docs: endpoints, shapes, status codes, errors. |
| 2 | skill:build-api | Keeps the docs tied to the contract the endpoint was built from. |

## Inputs

- The API contract for each endpoint.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: API docs written — every endpoint, its shapes, its status codes, its errors.
```

## Done means

- [ ] Every endpoint in the service is documented.
- [ ] Shapes and status codes match the contract.
- [ ] Error cases are documented, not only the happy path.
