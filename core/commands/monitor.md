---
name: monitor
description: "Set up monitoring for a service: what is measured, what alerts, and who is woken; use it when a service ships and before it matters."
cost: low
model_tier: default
group: ship
---

## Purpose

Set up monitoring for a service: what is measured, what alerts, and who is woken; use it when a service ships and before it matters.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:monitoring-engineer | Owns the measurements: signals, dashboard, and alert rules. |
| 2 | skill:monitoring-setup | Sets up the dashboard and the alert rules from the template. |
| 3 | skill:uptime-slo | Sets the uptime target and the error budget the alerts guard. |

## Inputs

- The service and its performance budget.
- The alert rules and who they reach.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: monitoring written — measures named, alerts named, owner named.
```

## Done means

- [ ] Every measure answers a real question.
- [ ] Alerts fire on symptoms users feel, not on noise.
- [ ] Every alert has a named owner.
