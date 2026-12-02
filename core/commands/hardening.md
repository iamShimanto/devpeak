---
name: hardening
description: "Harden one surface: tighten its defaults, remove what it does not need, and prove the tightening with a test; use it when a surface is about to face the internet."
cost: medium
model_tier: strong
group: security
---

## Purpose

Harden one surface: tighten its defaults, remove what it does not need, and prove the tightening with a test; use it when a surface is about to face the internet.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the hardening list: what tightens, what is removed. |
| 2 | skill:security-review | Reviews the hardened surface. |
| 3 | skill:build-fix | Applies the tightening and verifies it. |

## Inputs

- The surface to harden and what it must still do.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: hardening printed — what tightened, what was removed, test proving the surface still works.
```

## Done means

- [ ] Defaults are tight, not permissive.
- [ ] Everything removed was unused, with the proof written down.
- [ ] A test proves the surface still does its job.
