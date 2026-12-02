---
name: refactor
description: "Refactor one module safely: tests green before, small behaviour-preserving moves, tests green after; use it when a module is hard to read, test or extend."
cost: medium
model_tier: default
group: quality
---

## Purpose

Refactor one module safely: tests green before, small behaviour-preserving moves, tests green after; use it when a module is hard to read, test or extend.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:refactor-engineer | Makes small behaviour-preserving moves, tests green throughout. |
| 2 | skill:refactor | Runs the refactor flow. |

## Inputs

- The module and why it is hard to read, test or extend.
- Tests that are green before the refactor starts.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: module refactored — behaviour unchanged, tests green throughout, cleaner at the end.
```

## Done means

- [ ] Behaviour is unchanged; the same tests pass before and after.
- [ ] Moves were small, one at a time.
- [ ] The module is measurably easier to read or test.
