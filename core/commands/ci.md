---
name: ci
description: Define the continuous-integration pipeline for a project: the steps every change must pass, then verify the same steps run green locally; use it when a project has no pipeline yet or the pipeline needs to change.
cost: medium
model_tier: default
group: ship
---

## Purpose

Define the continuous-integration pipeline for a project: the steps every change must pass, then verify the same steps run green locally; use it when a project has no pipeline yet or the pipeline needs to change.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:build-fixer | Writes the pipeline definition and proves the steps run green. |
| 2 | skill:build-fix | Fixes each step until it is green. |
| 3 | skill:unit-test | Supplies the test step the pipeline must run. |
| 4 | skill:release | Records the pipeline in the release checklist. |

## Requires

A dedicated CI skill is a later phase; until then this command writes the pipeline definition and verifies it by running the same steps locally.

## Inputs

- The project's test, lint, typecheck and build steps.
- The pipeline file the project uses.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: pipeline written — every step defined, the same steps run green locally, recorded in the release.
```

## Done means

- [ ] Every step the pipeline runs is a step that runs green locally first.
- [ ] A red pipeline blocks the merge; no step is optional in practice.
- [ ] The pipeline definition is committed with the project.
