---
name: team-backend
description: "Run the backend crew for one feature: the backend lead owns the boundaries, the developers build the modules, the API developer builds the endpoints; use it when a feature is mostly server-side."
cost: medium
model_tier: default
group: team
---

## Purpose

Run the backend crew for one feature: the backend lead owns the boundaries, the developers build the modules, the API developer builds the endpoints; use it when a feature is mostly server-side.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:backend-lead | Owns API and service boundaries, module architecture and backend quality. |
| 2 | agent:backend-developer | Builds the modules for the feature. |
| 3 | agent:api-developer | Builds the non-CRUD endpoints the feature needs. |
| 4 | skill:crud-module | Runs the module flow for the feature. |

## Inputs

- The spec section for the feature.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: backend crew finished — modules built, endpoints match their contracts, tests pass, handed to review.
```

## Done means

- [ ] The lead reviewed the boundaries before building started.
- [ ] Modules follow the template layering.
- [ ] Tests pass and the work is handed to review.
