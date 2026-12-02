---
name: team-docs
description: "Run the docs crew for a release: the technical director owns accuracy, the producer owns the shape; use it when docs must ship with the code."
cost: low
model_tier: default
group: team
---

## Purpose

Run the docs crew for a release: the technical director owns accuracy, the producer owns the shape; use it when docs must ship with the code.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Owns the docs: structure, accuracy, examples that run. |
| 2 | agent:producer | Owns the shape: what a new reader needs first. |
| 3 | skill:spec-writer | Keeps the docs tied to the spec they describe. |

## Inputs

- The code and the release it ships with.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: docs crew finished — guides, references, examples, all true and runnable, shipped with the code.
```

## Done means

- [ ] Docs changed with the code, in the same step.
- [ ] Every example runs.
- [ ] No dead links.
