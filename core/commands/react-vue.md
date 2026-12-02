---
name: react-vue
description: "Build one React or Vue feature the standard way: components, hooks or Composition API, state and data fetching, with a test; use it when the spec calls for a feature in React or Vue."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one React or Vue feature the standard way: components, hooks or Composition API, state and data fetching, with a test; use it when the spec calls for a feature in React or Vue.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:react-vue-specialist | Owns the feature: which framework fits, component structure, state shape. |
| 2 | skill:react-patterns | Runs the feature flow for React. |
| 3 | skill:vue-patterns | Runs the feature flow for Vue. |

## Inputs

- The spec section for the feature.
- The framework the feature uses: React or Vue.
- The stack doc core/stacks/react-vue.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: feature built in the chosen framework — components, state, data fetching, test passes.
```

## Done means

- [ ] The feature uses one framework, chosen for a stated reason.
- [ ] State lives where the framework expects it.
- [ ] A test covers the feature and it passes.
