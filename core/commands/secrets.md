---
name: secrets
description: "Sweep a change or a repo for secrets: keys, tokens and passwords in code, logs, tests and config; use it on every change and before every release."
cost: low
model_tier: strong
group: security
---

## Purpose

Sweep a change or a repo for secrets: keys, tokens and passwords in code, logs, tests and config; use it on every change and before every release.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:secrets-engineer | Owns the sweep and every rotation plan. |
| 2 | skill:secrets-audit | Sweeps code, logs, tests, config, and history; each find gets a rotation plan, never a value. |
| 3 | skill:security-review | Reviews the sweep for gaps before the verdict. |

## Inputs

- The change or repo to sweep.
- The hook in core/hooks/studio-check.py, which blocks secrets on write.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: sweep printed — zero secrets found, or each secret listed with its rotation plan.
```

## Done means

- [ ] The sweep covered code, logs, tests and config.
- [ ] A found secret is rotated at once, not only removed.
- [ ] No secret is ever printed back in a message or a report.
