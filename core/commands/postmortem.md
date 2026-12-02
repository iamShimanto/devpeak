---
name: postmortem
description: "Write the postmortem for an incident: timeline, cause, what worked, what failed, and the fixes with owners; use it after every incident, while the facts are fresh."
cost: medium
model_tier: default
group: ship
---

## Purpose

Write the postmortem for an incident: timeline, cause, what worked, what failed, and the fixes with owners; use it after every incident, while the facts are fresh.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:incident-engineer | Owns the timeline and the cause, backed by evidence. |
| 2 | skill:root-cause | Runs the root-cause flow and guards against return. |
| 3 | skill:postmortem | Writes the postmortem and records the lesson as an instinct. |

## Inputs

- The incident record: timeline, actions taken, impact.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: postmortem written — timeline, cause, what worked, what failed, fixes with owners.
```

## Done means

- [ ] The timeline is facts, not reconstructions.
- [ ] The cause is backed by evidence.
- [ ] Every fix has an owner and a date; blame has no place here.
