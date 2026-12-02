---
name: team-design
description: "Run the design crew for a feature: the frontend lead owns the system, the UI engineer builds the shared pieces; use it when a feature needs new shared UI."
cost: medium
model_tier: default
group: team
---

## Purpose

Run the design crew for a feature: the frontend lead owns the system, the UI engineer builds the shared pieces; use it when a feature needs new shared UI.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:frontend-lead | Owns the frontend architecture, the component system and UI quality. |
| 2 | agent:ui-engineer | Builds the reusable components the feature needs. |
| 3 | skill:build-component | Runs the component flow from the component template. |

## Inputs

- The spec section for the feature and the components it needs.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: design crew finished — shared pieces built, pages use them, tests pass, handed to review.
```

## Done means

- [ ] The lead reviewed the system before new pieces were added.
- [ ] New pieces are shared, not one-off.
- [ ] Tests pass and the work is handed to review.
