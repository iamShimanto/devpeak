---
name: team-frontend
description: "Run the frontend crew for one feature: the frontend lead owns the architecture, the developers build it, the UI engineer builds the shared pieces; use it when a feature is mostly user-facing."
cost: medium
model_tier: default
group: team
---

## Purpose

Run the frontend crew for one feature: the frontend lead owns the architecture, the developers build it, the UI engineer builds the shared pieces; use it when a feature is mostly user-facing.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:frontend-lead | Owns the frontend architecture, the component system and UI quality. |
| 2 | agent:frontend-developer | Builds the pages and state for the feature. |
| 3 | agent:ui-engineer | Builds the reusable components the feature needs. |
| 4 | skill:build-page | Runs the page flow for the feature. |

## Inputs

- The spec section for the feature.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: frontend crew finished — pages built, components shared, tests pass, handed to review.
```

## Done means

- [ ] The lead reviewed the architecture before building started.
- [ ] Pages and components follow the same system.
- [ ] Tests pass and the work is handed to review.
