---
name: review
description: "Review a change before merge: scope, correctness, security basics, readability and test coverage, with findings by severity and an APPROVED or NEEDS CHANGES verdict; use it on every change before it merges."
cost: medium
model_tier: strong
group: quality
---

## Purpose

Review a change before merge: scope, correctness, security basics, readability and test coverage, with findings by severity and an APPROVED or NEEDS CHANGES verdict; use it on every change before it merges.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:code-reviewer | Reviews from a fresh context: scope, correctness, security basics, readability, coverage. |
| 2 | skill:code-review | Runs the review flow and records the verdict. |

## Inputs

- The finished change and the spec section it serves.
- The test results for the change.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: verdict printed — APPROVED, or NEEDS CHANGES with findings by severity.
```

## Done means

- [ ] Every finding names the file, the line and the severity.
- [ ] No change merges on a NEEDS CHANGES verdict.
- [ ] The review was done from a fresh context, not by the author alone.
