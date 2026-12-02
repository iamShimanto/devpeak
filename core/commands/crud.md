---
name: crud
description: "Build one CRUD module module-wise: route, service, repository, schema and test; use it when the spec calls for a create/read/update/delete feature."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one CRUD module module-wise: route, service, repository, schema and test; use it when the spec calls for a create/read/update/delete feature.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:backend-developer | Builds the module layer by layer. |
| 2 | skill:crud-module | Runs the module flow from the module template. |

## Inputs

- The spec section for the module, with its data model and contract.
- The module template from core/templates/module.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: module built — 201 on create, 200 on read/update, 204 on delete, 400 on invalid input, 404 on a missing record.
```

## Done means

- [ ] Route, service, repository, schema and test all exist and follow the template.
- [ ] No route calls the database directly.
- [ ] Tests cover every operation and the error cases, and they pass.
