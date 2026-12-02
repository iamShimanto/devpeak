---
name: api
description: "Build one contract-first API endpoint that is not plain CRUD: contract, validation, service, route, error shape and test; use it when the spec calls for a search, a calculation, an action or a webhook endpoint."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one contract-first API endpoint that is not plain CRUD: contract, validation, service, route, error shape and test; use it when the spec calls for a search, a calculation, an action or a webhook endpoint.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:api-developer | Owns the endpoint: contract first, then the layers. |
| 2 | skill:build-api | Runs the endpoint flow from the api-endpoint template. |

## Inputs

- The endpoint's contract: request, response, status codes, error shape.
- The api-endpoint template from core/templates/api-endpoint.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: endpoint built — matches its contract exactly, error cases included.
```

## Done means

- [ ] The endpoint matches its written contract, status codes included.
- [ ] Validation lives in the schema, not the route.
- [ ] Tests cover the contract and the error cases, and they pass.
