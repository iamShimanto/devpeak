---
name: compliance
description: "Check a feature against the rules it must meet: privacy, data handling and the project's own baselines; use it when a feature touches personal data or a regulated flow."
cost: medium
model_tier: strong
group: security
---

## Purpose

Check a feature against the rules it must meet: privacy, data handling and the project's own baselines; use it when a feature touches personal data or a regulated flow.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:compliance-engineer | Owns the compliance verdict. |
| 2 | skill:compliance-check | Checks each applicable rule with evidence; gaps get a fix and an owner. |
| 3 | skill:privacy-audit | Traces personal data end to end where the feature touches it. |
| 4 | agent:shield-engineer | Runs the automated review: `python3 scripts/peak_security.py review --example <path>`; the compliance checklist pass/fail is the evidence. |

## Inputs

- The feature and the rules it must meet.
- The privacy-baseline and security-baseline rules, which are always on.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: compliance printed — each rule met, or the gap listed with its fix.
```

## Done means

- [ ] Every applicable rule is checked, not assumed met.
- [ ] Gaps name their fix and owner.
- [ ] Personal data handling is stated, not implied.
- [ ] The automated review ran, and its checklist result is recorded.
