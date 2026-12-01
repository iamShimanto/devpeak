<!--
When to use: at every rotation change and before any holiday — copy it, fill it in, walk through it together, and file it with both names.
When not to use: as a name change with no walkthrough; the handover is read, questioned, and confirmed, or it did not happen.
-->

# On-call handover — <date>

- **From:** <name>
- **To:** <name>

## Services and their state

| Service | State | Notes |
| --- | --- | --- |
| <service> | healthy / degraded / down | <one line, with the evidence> |

## Already broken or degraded

- <What is normal-broken, so new breakage is visible.>

## Fragile areas

- <What is most likely to break, and why.>

## Recent changes

- <Deploys, config changes, and migrations since the last handover.>

## Open incidents

- <Anything open, with its severity and its state.>

## Escalation

| Service | Second person | How to reach them |
| --- | --- | --- |
| <service> | <name> | <contact> |

## Confirmation

- [ ] The incoming person read the handover and asked what was unclear.
- [ ] The incoming person can receive alerts.
- [ ] The incoming person can reach the dashboards and the logs.
- [ ] The incoming person can run a rollback.

