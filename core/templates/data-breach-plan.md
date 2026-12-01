<!--
When to use: when personal or sensitive data may have been exposed — this plan runs the detection, containment, notification, and review for a breach.
When not to use: do not use it for a service outage with no data exposure (use incident-runbook.md), or for a single vulnerability with no evidence of access (use vulnerability-report.md).
-->

# Data Breach Plan — <Project or service name>

The plan for a data breach in <service name>: how it is detected, contained, notified, and reviewed afterwards.

## When this plan applies

- <What counts as a breach here: unauthorised access to, loss of, or exposure of personal or sensitive data.>
- <Who decides the plan applies: the named role, e.g. the security lead or the incident commander.>
- <What does not count: a failed login, a scan with no access, or an outage with no data exposure.>

## Roles

| Role | Who | Job in a breach |
| ---- | --- | --------------- |
| Incident commander | <Name or role> | <Owns the response, the decisions, and the timeline.> |
| Security lead | <Name or role> | <Investigates what was reached and how.> |
| Communications lead | <Name or role> | <Writes and sends every external message.> |
| Legal / privacy lead | <Name or role> | <Decides what must be reported, to whom, and by when.> |

## Detection

- <How a breach is detected: alerts, logs, a user report, or a third-party notice — and where each signal goes.>
- <First step on suspicion: preserve the evidence — logs, snapshots, and access records — before anything is cleaned up.>
- <What to record from the start: times, systems, accounts, and data types involved.>

## Containment

1. <Stop the access: revoke the credential, close the entry point, or isolate the affected system.>
2. <Stop the spread: check whether the same entry point exists elsewhere, and close it there too.>
3. <Preserve evidence: do not delete logs or rebuild the affected system until the investigation says so.>

## Investigation

- <What data was reached: the types, the records, and the number of people affected — with how each number was counted.>
- <How it happened: the entry point, and whether it is fixed or only contained.>
- <Whether data left the system: what left, where it went, and the evidence for it.>

## Notification

| Who | When | How |
| --- | ----- | --- |
| <Affected users> | <e.g. without undue delay, and within <N> hours of confirming the breach.> | <The channel, and what the message must say: what happened, what data, what to do.> |
| <Regulator, if required> | <e.g. within 72 hours under GDPR, or the local rule that applies.> | <The form or channel, and who files it.> |
| <Internal team> | <Immediately on declaration.> | <The channel, and what is shared.> |

## Recovery

- <How the service comes back safely: the fix, the verification, and the order of restoration.>
- <What is checked before reopening: the entry point is closed, credentials are rotated, and monitoring is in place.>

## Review afterwards

- <Postmortem within <N> days of the breach ending — see incident-postmortem.md.>
- <What the review must answer: what failed, what would have caught it sooner, and which change prevents a repeat.>
- <What changes: the policy, the code, or the monitoring — recorded as action items with owners and dates.>
