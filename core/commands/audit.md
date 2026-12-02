---
name: audit
description: "Audit one area of a project end to end: code, config and process against the rules; use it when a release, a client or an incident demands proof, not a claim."
cost: medium
model_tier: strong
group: security
---

## Purpose

Audit one area of a project end to end: code, config and process against the rules; use it when a release, a client or an incident demands proof, not a claim.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the audit: scope, evidence, verdict. |
| 2 | skill:security-review | Runs the security-review flow on what the audit finds. |

## Inputs

- The area to audit and the rules it must meet.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: audit written — scope, evidence, findings by severity, verdict.
```

## Done means

- [ ] Every finding cites its evidence.
- [ ] Findings are ordered by severity, not by discovery.
- [ ] The verdict is one word: pass, or fail with what must change.
