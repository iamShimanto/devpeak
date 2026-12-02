---
name: build
description: "Build one feature from its spec section: the developers build it task by task, one module at a time, then hand it to review; use it when the spec is approved and building starts."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one feature from its spec section: the developers build it task by task, one module at a time, then hand it to review; use it when the spec is approved and building starts.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Points at the spec section and its done-checklist for this feature. |
| 2 | agent:backend-developer | Builds the server-side work for the feature. |
| 3 | agent:frontend-developer | Builds the user-facing work for the feature. |
| 4 | skill:code-review | Reviews the finished change before it merges. |

## Inputs

- The approved spec section for the feature.
- The project's stack and conventions.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: feature built, tests pass, handed to code-review.
```

## Done means

- [ ] The feature matches its spec section.
- [ ] Tests pass and the change is handed to review, not merged first.
- [ ] No layer does another layer's job.
