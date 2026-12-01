---
name: incident
description: Run an incident: stop the bleeding, restore service, record what happened, and hand the cause to the debugger; use it when production is broken.
cost: medium
model_tier: strong
group: ship
---

## Purpose

Run an incident: stop the bleeding, restore service, record what happened, and hand the cause to the debugger; use it when production is broken.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:debugger | Reproduces and narrows the cause while service is restored. |
| 2 | skill:root-cause | Runs the root-cause flow once service is back. |
| 3 | skill:release | Records the incident and its fix in the release notes. |

## Inputs

- The incident: what is broken, since when, who is affected.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: incident printed — service restored, cause found, fix recorded, follow-ups listed.
```

## Done means

- [ ] Service was restored before the cause was chased.
- [ ] The cause is backed by evidence.
- [ ] Follow-ups are listed with owners; the incident is not closed on a shrug.
