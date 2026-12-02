---
name: team-oncall
description: "Run the on-call crew for an incident: the debugger owns the cause, the performance engineer owns the measurements, the fix is recorded; use it when production is broken and someone must own the response."
cost: medium
model_tier: strong
group: team
---

## Purpose

Run the on-call crew for an incident: the debugger owns the cause, the performance engineer owns the measurements, the fix is recorded; use it when production is broken and someone must own the response.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:debugger | Reproduces and narrows the cause while service is restored. |
| 2 | agent:performance-engineer | Owns the measurements: what is slow, what is failing. |
| 3 | skill:root-cause | Runs the root-cause flow once service is back. |
| 4 | skill:smoke-check | Proves the service works again. |

## Inputs

- The incident: what is broken, since when, who is affected.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: on-call crew finished — service restored, cause found, fix recorded, follow-ups listed.
```

## Done means

- [ ] Service was restored before the cause was chased.
- [ ] The cause is backed by evidence and measurements.
- [ ] Follow-ups are listed with owners.
