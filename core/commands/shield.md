---
name: shield
description: "Scan a change or the studio itself with PeakShield: hidden instructions, unsafe tool requests, over-broad permissions, secrets and licence metadata; use it before a release and whenever a change touches trust."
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
| 1 | agent:shield-engineer | Runs the scanner: `python3 scripts/peak_shield.py`, or `--project <path>` for a user project. |
| 2 | skill:shield-scan | Triages every finding: fix, or a written, dated, owned exception. |
| 3 | agent:security-director | Owns the verdict: PASS, or BLOCKED with the findings. |
| 4 | agent:security-auditor | Runs the full security review: `python3 scripts/peak_security.py review-all` for the studio examples, or `review --example <path>` for one project. |

## Inputs

- The change, or the studio repo itself.
- A user project path, scanned with `--project <path>` — the same checks as the studio scan.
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
- [ ] The fixture suite passes, so the scanner itself still catches what it must.
- [ ] The full security review ran, and its result is recorded.
