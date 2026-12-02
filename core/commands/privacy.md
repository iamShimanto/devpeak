---
name: privacy
description: "Review one feature for privacy: what personal data it collects, where it goes, how it is deleted; use it when a feature touches personal data in any form."
cost: low
model_tier: strong
group: security
---

## Purpose

Review one feature for privacy: what personal data it collects, where it goes, how it is deleted; use it when a feature touches personal data in any form.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the privacy verdict. |
| 2 | skill:security-review | Runs the security-review flow on the data handling. |

## Inputs

- The feature and the personal data it touches.
- The privacy-baseline rule, which is always on.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: privacy review printed — data collected, where it goes, how it is deleted, or the gap named.
```

## Done means

- [ ] Collection is as little as possible, and stated.
- [ ] No personal data lands in logs, analytics or memory.
- [ ] Deletion on request is a real path, tested, not a promise.
