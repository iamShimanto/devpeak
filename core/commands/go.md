---
name: go
description: "Build one Go HTTP service the standard-library-first way: module layout, handler, middleware, config, graceful shutdown, health endpoint and test; use it when the spec calls for a new Go service or a new feature inside one."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one Go HTTP service the standard-library-first way: module layout, handler, middleware, config, graceful shutdown, health endpoint and test; use it when the spec calls for a new Go service or a new feature inside one.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:go-specialist | Owns the service: architecture, module layout, standard-library-first choices. |
| 2 | skill:go-services | Runs the service flow with a test. |

## Inputs

- The service's purpose and its first endpoints.
- The stack doc core/stacks/go.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: Go service built — starts from config, answers health, drains on shutdown, tests pass.
```

## Done means

- [ ] The server starts from validated config, not defaults.
- [ ] Graceful shutdown handles SIGTERM as well as SIGINT.
- [ ] Tests pass with the race detector green.
