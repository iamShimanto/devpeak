<!--
When to use: for one AI feature's budget — copy it, set the numbers, and make the audit read from the telemetry.
When not to use: for a feature with no users; the budget is set before the feature scales, not after the bill arrives.
-->

# AI cost budget — <feature>

## Budget

- Per call: <cost>
- Per day: <cost>
- Per user per month: <cost>

## Telemetry

- Logged per call: <latency / tokens / cost / model / outcome>
- Never logged: <the user's data in full>
- Aggregated: <per feature, per day>

## Alerts

| Signal | Line | Action |
| --- | --- | --- |
| Latency | <above the budget> | <page the owner> |
| Cost | <above the budget> | <page the owner> |
| Error rate | <above the line> | <page the owner> |

## Audit

- Next audit: <date>
- Last audit: <date, and what it found>
