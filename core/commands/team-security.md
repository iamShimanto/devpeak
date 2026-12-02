---
name: team-security
description: "Run the security crew for a change: the security lead owns the verdict, the reviewer checks it fresh; use it when a change touches auth, secrets, money or user data."
cost: medium
model_tier: strong
group: team
---

## Purpose

Run the security crew for a change: the security lead owns the verdict, the reviewer checks it fresh; use it when a change touches auth, secrets, money or user data.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the security verdict and the PeakShield policy. |
| 2 | agent:code-reviewer | Reviews the change fresh, with security basics in scope. |
| 3 | skill:security-review | Runs the security-review flow. |

## Inputs

- The change and what it touches: auth, secrets, money, user data.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: security crew finished — verdict printed: APPROVED, or BLOCKED with concrete fixes.
```

## Done means

- [ ] Zero blocking findings, or a BLOCKED verdict with fixes.
- [ ] Secrets were checked in code, logs and tests.
- [ ] The review was fresh, not by the author alone.
