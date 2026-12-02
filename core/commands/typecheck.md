---
name: typecheck
description: "Run the type checker on the changed files and fix every error in the code, not by weakening the types; use it when a change is ready for review."
cost: low
model_tier: fast
group: quality
---

## Purpose

Run the type checker on the changed files and fix every error in the code, not by weakening the types; use it when a change is ready for review.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:build-fixer | Reads the actual type errors and fixes their cause. |
| 2 | skill:build-fix | Runs the fix flow: read the failure, fix the cause, verify green. |

## Inputs

- The changed files.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: type check clean — zero errors on the changed files.
```

## Done means

- [ ] The type checker passes with zero errors.
- [ ] No error was fixed by weakening a type or adding an unreasoned escape.
- [ ] Erasable TypeScript rules hold where the project runs .ts files directly.
