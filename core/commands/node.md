---
name: node
description: "Set up the recurring patterns for one Node API service: layout, router and middleware shape, shared error shape, request validation and a health endpoint; use it when a new Node service starts or an existing one needs its patterns made consistent."
cost: medium
model_tier: default
group: build
---

## Purpose

Set up the recurring patterns for one Node API service: layout, router and middleware shape, shared error shape, request validation and a health endpoint; use it when a new Node service starts or an existing one needs its patterns made consistent.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:node-specialist | Owns the service: architecture, runtime, module layout. |
| 2 | skill:node-api-patterns | Runs the patterns flow with a health endpoint and a test. |

## Inputs

- The service's purpose and its first endpoints.
- The stack doc core/stacks/node.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: service patterns set — layout, router, error shape, validation, health endpoint, tests pass.
```

## Done means

- [ ] Every endpoint built afterwards follows the same patterns.
- [ ] The error shape is shared, not per-endpoint.
- [ ] The health endpoint answers without authentication.
