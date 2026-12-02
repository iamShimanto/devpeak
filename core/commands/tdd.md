---
name: tdd
description: "Build one behaviour test-first: a failing test before the code, the minimal code to green, then refactor; use it for a new behaviour or a bug fixed with a test."
cost: medium
model_tier: default
group: quality
---

## Purpose

Build one behaviour test-first: a failing test before the code, the minimal code to green, then refactor; use it for a new behaviour or a bug fixed with a test.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:test-engineer | Writes the failing test first, then the minimal code to green. |
| 2 | skill:tdd | Runs the test-first flow. |

## Inputs

- The behaviour to build, stated as what it does.
- The test plan template from core/templates/test-plan.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: behaviour built test-first — the test failed before the code and passes after, nothing else broke.
```

## Done means

- [ ] The test failed before the code existed.
- [ ] The code is the minimal code that makes the test pass.
- [ ] Refactor happened with tests green throughout.
