---
name: module
description: "Build one module of any shape: route, service, repository, schema and test, in template order; use it when a feature needs a module that is not plain CRUD."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one module of any shape: route, service, repository, schema and test, in template order; use it when a feature needs a module that is not plain CRUD.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:backend-developer | Builds the module layer by layer. |
| 2 | skill:crud-module | Runs the module flow for the CRUD parts. |
| 3 | skill:build-api | Runs the endpoint flow for the non-CRUD parts. |

## Inputs

- The spec section for the module.
- The module template from core/templates/module.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: module built — layers in template order, tests pass, handed to review.
```

## Done means

- [ ] Layers were built in template order: schema, repository, service, route, test.
- [ ] No layer does another layer's job.
- [ ] Tests pass and the module is handed to review.
