<!--
When to use: when a service is offered to users or other teams with promised availability and response times — one SLA per service, with numbers and consequences.
When not to use: do not use it for an internal tool with no users waiting on it; a health check is enough there. An SLA is a promise with a cost when it breaks.
-->

# Service-level agreement — <Service>

<One or two sentences: the service this covers, who it serves, and the period this agreement runs for.>

## Availability

- Target: <e.g. 99.9% per month — about 43 minutes of downtime>
- Measured: <how uptime is measured, and what counts as down>
- Excluded: <e.g. scheduled maintenance with <notice period> notice>

## Latency

| Operation | Target |
| --------- | ------ |
| <e.g. API read> | <e.g. p95 under 200 ms> |
| <e.g. API write> | <e.g. p95 under 500 ms> |

## Support response

| Severity | First response | Update frequency |
| -------- | -------------- | ---------------- |
| <e.g. Sev 1 — service down> | <e.g. 30 minutes> | <e.g. every hour> |
| <e.g. Sev 2 — degraded> | <e.g. 4 hours> | <e.g. daily> |

## When the SLA is missed

<What happens: who is told, what remedy applies — e.g. service credit, a written review, or a fix deadline — and who owns the follow-up.>

## Review

- Reviewed: <e.g. quarterly>
- Owner: <name>
- Next review: <YYYY-MM-DD>
