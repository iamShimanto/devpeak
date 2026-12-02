---
name: nextjs
description: "Build one Next.js route or page group the right way: route, layout, loading and error states, Server Component data fetching, metadata and the caching choice; use it when the spec calls for a new route in Next.js."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one Next.js route or page group the right way: route, layout, loading and error states, Server Component data fetching, metadata and the caching choice; use it when the spec calls for a new route in Next.js.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:nextjs-specialist | Owns the route: App Router structure, rendering and caching. |
| 2 | skill:nextjs-app-router | Runs the route flow with a test. |

## Inputs

- The spec section for the route.
- The stack doc core/stacks/nextjs.md.
- Erasable TypeScript only, where the project runs .ts files directly under Node's type stripping (see the crud-module skill): no parameter properties, no enums, no namespaces; use the .ts extension in relative imports.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: route built — renders with its states, metadata set, caching decision written.
```

## Done means

- [ ] Server Components first; client components only where interactivity needs them.
- [ ] Loading and error states exist and are tested.
- [ ] The caching and revalidation choice is written down.
