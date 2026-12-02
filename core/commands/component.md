---
name: component
description: "Build one reusable component: clear props, one job, tests and a usage note; use it when a page or the component plan calls for a new shared piece."
cost: low
model_tier: default
group: build
---

## Purpose

Build one reusable component: clear props, one job, tests and a usage note; use it when a page or the component plan calls for a new shared piece.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:ui-engineer | Builds the component with one job and clear props. |
| 2 | skill:build-component | Runs the component flow from the component template. |

## Inputs

- The component's props and states.
- The component template from core/templates/component.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: component built — props clear, tests pass, usage note written.
```

## Done means

- [ ] The component does one job and its props say what it needs.
- [ ] Tests cover its states and they pass.
- [ ] A usage note shows how to use it.
