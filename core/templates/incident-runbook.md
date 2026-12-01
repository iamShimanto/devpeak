<!--
When to use: for one service before it ships — copy it, fill in the severities and the first steps, and keep it where the on-call person finds it in one read.
When not to use: as a plan written during an incident; the runbook is written before, and followed during.
-->

# Incident runbook — <service>

## Severities

| Severity | Meaning | First response | Who is told |
| --- | --- | --- | --- |
| 1 — critical | Service down, or data at risk | <minutes> | <who> |
| 2 — major | A feature broken for many users | <minutes> | <who> |
| 3 — minor | A feature broken for few users | <minutes> | <who> |

## First steps (for any severity)

1. **Confirm and declare:** what is broken, since when, who is affected, and the severity. A response without a declared severity is a response nobody can prioritise.
2. **Contain:** stop the damage from spreading — isolate, block, revoke — and preserve the evidence before anything is cleaned up.
3. **Communicate:** first message within the minutes the plan names — what is broken, who is affected, what is being done, and when the next update comes.
4. **Eradicate:** remove the cause, not only the symptom.
5. **Recover:** restore from a known-good state, verify it works, and watch it.
6. **Review:** within days, blameless — what happened, why, and what changes.

## Where things are

- **Logs:** <where>
- **Dashboards:** <where>
- **Rollback plan:** <where>
- **Backups:** <where>
- **Escalation:** <who to wake, and how to reach them>

## After the incident

- [ ] Timeline written from logs and alerts.
- [ ] Postmortem scheduled within days.
- [ ] Lesson recorded as an instinct in Peak Memory.

