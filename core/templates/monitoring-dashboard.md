<!--
When to use: when a service ships — copy it, fill in the signals and their budget lines, and keep it where the on-call person reads it.
When not to use: as a dashboard nobody looks at; each panel must carry its budget line, and each alert behind it must name an action.
-->

# Monitoring dashboard — <service>

## Panels (one per signal, with the budget line)

| Panel | Signal | Budget line | Source |
| --- | --- | --- | --- |
| Errors | error rate | <rate, e.g. under 1% over 5 minutes> | <logs / metrics> |
| Latency | response time at the slow end | <time, e.g. p95 under 300ms> | <logs / metrics> |
| Saturation | the resource that runs out first | <line, e.g. CPU under 70%> | <metrics> |
| Business | <the signal that says the service works, e.g. orders per hour> | <line, e.g. above <n> per hour> | <metrics> |

## Alert rules

| Alert | Signal | Line | Duration before firing | Reaches |
| --- | --- | --- | --- | --- |
| <name> | <signal> | <line> | <minutes> | <person / rotation> |
| <name> | <signal> | <line> | <minutes> | <person / rotation> |

Every alert names a real action. An alert that fires and nobody acts on
is removed at the next review.

## Proof

- [ ] Each panel shows the current value, the budget line, and recent history.
- [ ] Firing proof: <date, signal driven over its line, right person reached>
- [ ] On-call rotation behind the alerts: <rotation, named person at every hour>

