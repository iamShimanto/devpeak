---
name: license
description: "Check the licences of the project's dependencies and the project's own licence: what is used, what it allows, and what is missing; use it before a release and when a dependency is added."
cost: low
model_tier: default
group: security
---

## Purpose

Check the licences of the project's dependencies and the project's own licence: what is used, what it allows, and what is missing; use it before a release and when a dependency is added.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:security-lead | Owns the licence verdict. |
| 2 | skill:security-review | Turns the licence check into reviewable findings. |

## Inputs

- The project's dependency list and its own licence file.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: licence check printed — every dependency's licence, what it allows, what is missing.
```

## Done means

- [ ] Every dependency has a known licence.
- [ ] The project's own licence exists and is non-empty.
- [ ] A licence that forbids the project's use is flagged, not ignored.
