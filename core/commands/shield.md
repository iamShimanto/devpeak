---
name: shield
description: Scan a change or the studio itself with PeakShield: hidden instructions, unsafe tool requests, over-broad permissions, secrets and licence metadata; use it before a release and whenever a change touches trust.
cost: medium
model_tier: strong
group: security
---

## Purpose

Scan a change or the studio itself with PeakShield: hidden instructions, unsafe tool requests, over-broad permissions, secrets and licence metadata; use it before a release and whenever a change touches trust.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the PeakShield policy and the verdict. |
| 2 | skill:security-review | Runs the security-review flow on what Shield flags. |

## Inputs

- The change, or the studio repo itself.
- The PeakShield scan in scripts/peak_shield.py.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: Shield printed — 0 BLOCK, 0 WARN, or every finding listed with its fix.
```

## Done means

- [ ] The scan ran over the full file set, not a sample.
- [ ] A red Shield result blocks the release; no tag ships on red.
- [ ] Every finding names its file and its fix.
