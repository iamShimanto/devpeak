---
name: lint
description: "Run the linter and formatter on the changed files and fix every warning: a warning the team ignores is a warning that will one day be the outage; use it when a change is ready for review."
cost: low
model_tier: fast
group: quality
---

## Purpose

Run the linter and formatter on the changed files and fix every warning: a warning the team ignores is a warning that will one day be the outage; use it when a change is ready for review.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:build-fixer | Reads the actual linter output and fixes its cause. |
| 2 | skill:build-fix | Runs the fix flow: read the failure, fix the cause, verify green. |

## Inputs

- The changed files.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: lint and format clean — zero warnings on the changed files.
```

## Done means

- [ ] The linter passes with no warnings on the changed files.
- [ ] The formatter passes; no file was reformatted by hand to dodge it.
- [ ] No warning was silenced without a written reason.
