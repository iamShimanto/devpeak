---
name: security-review
description: "Review one change for security: auth, input validation, secrets, dependencies and error leakage, with blocking findings; use it on every change touching auth, secrets or user data."
cost: medium
model_tier: strong
group: quality
---

## Purpose

Review one change for security: auth, input validation, secrets, dependencies and error leakage, with blocking findings; use it on every change touching auth, secrets or user data.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the security verdict: auth, inputs, secrets, dependencies, leakage. |
| 2 | skill:security-review | Runs the security-review flow from the security-review template. |
| 3 | skill:threat-model | Supplies the threat model the change must hold against; a missing or incomplete model is itself a finding. |

## Inputs

- The change and what it touches: auth, secrets, user data, dependencies.
- The security-review template from core/templates/security-review.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: verdict printed — APPROVED, or BLOCKED with concrete fixes.
```

## Done means

- [ ] Zero blocking findings, or a BLOCKED verdict with concrete fixes.
- [ ] Secrets were checked in code, logs and tests.
- [ ] Error messages leak no internals.
- [ ] The threat model covers the change, or the gap is a finding.
