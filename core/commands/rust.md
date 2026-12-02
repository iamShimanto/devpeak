---
name: rust
description: "Build one Rust service the standard way: modules, handlers, error shape and graceful shutdown; use it when the spec calls for a service in Rust."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one Rust service the standard way: modules, handlers, error shape and graceful shutdown; use it when the spec calls for a service in Rust.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:rust-specialist | Owns the service: structure, ownership and concurrency. |
| 2 | skill:rust-services | Runs the service flow with a test. |

## Inputs

- The spec section for the service.
- The stack doc core/stacks/rust.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: Rust service built — modules, handlers, error shape, graceful shutdown, test passes.
```

## Done means

- [ ] Handlers are thin; business rules live in services.
- [ ] Shutdown is graceful on SIGTERM as well as SIGINT.
- [ ] Tests pass and the linter is clean with no warnings.
