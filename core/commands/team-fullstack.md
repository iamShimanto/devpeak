---
name: team-fullstack
description: "Run the full-stack crew for one feature: both leads own their sides, the developers build end to end, review closes the loop; use it when a feature spans the whole stack."
cost: high
model_tier: default
group: team
---

## Purpose

Run the full-stack crew for one feature: both leads own their sides, the developers build end to end, review closes the loop; use it when a feature spans the whole stack.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:backend-lead | Owns the server side: boundaries, modules, quality. |
| 2 | agent:frontend-lead | Owns the user-facing side: architecture, components, quality. |
| 3 | skill:crud-module | Runs the module flow for the server side. |
| 4 | skill:build-page | Runs the page flow for the user-facing side. |

## Inputs

- The spec section for the feature, end to end.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: full-stack crew finished — server and pages built, tests pass, handed to review.
```

## Done means

- [ ] Both leads reviewed their sides before building started.
- [ ] Server and pages agree on the contract.
- [ ] Tests pass on both sides and the work is handed to review.
