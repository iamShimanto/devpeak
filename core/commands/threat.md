---
name: threat
description: "Model the threats for one feature: what can go wrong, who can do it, and what stops it; use it before building a feature that touches auth, money, secrets or user data."
cost: medium
model_tier: strong
group: security
---

## Purpose

Model the threats for one feature: what can go wrong, who can do it, and what stops it; use it before building a feature that touches auth, money, secrets or user data.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-auditor | Owns the threat model: assets, actors, mitigations. |
| 2 | skill:threat-model | Builds the model: assets, actors, entry points, mitigations, accepted risks. |
| 3 | skill:security-review | Turns the model into reviewable findings. |

## Inputs

- The feature and what it touches: auth, money, secrets, user data.
- The spec section for the feature.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: threat model written — assets, actors, mitigations, and what is accepted as residual risk.
```

## Done means

- [ ] Every asset names who can reach it.
- [ ] Every threat names its mitigation or its accepted risk.
- [ ] Accepted risks are written down, not assumed.
