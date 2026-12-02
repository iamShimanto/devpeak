---
name: fix
description: "Fix one bug: reproduce it first, find the root cause, make the minimal fix, add a regression test, verify the original report is resolved; use it on every bug report."
cost: medium
model_tier: default
group: quality
---

## Purpose

Fix one bug: reproduce it first, find the root cause, make the minimal fix, add a regression test, verify the original report is resolved; use it on every bug report.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:debugger | Reproduces first, narrows the cause, fixes the cause. |
| 2 | skill:bug-fix | Runs the fix flow with a regression test. |

## Inputs

- The bug report, with steps to reproduce.
- The code the report points at.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: bug fixed — reproduced, root cause found, minimal fix, regression test passes, original report resolved.
```

## Done means

- [ ] The bug was reproduced before any fix was written.
- [ ] The fix is minimal and at the cause, not the symptom.
- [ ] A regression test proves it cannot return silently.
