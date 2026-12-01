---
name: incident-response
description: "Run the incident response when an incident happens: detect, contain, eradicate, recover, learn; use it the moment an incident is declared."
invoked-by: user
cost: high
---

## Purpose

Incident-response is the skill for the moment an incident is declared: it runs the plan — confirm, contain, eradicate, recover, learn — in that order, and it does not skip a step because the pressure is on. Containment before fixing, evidence before cleanup, verification before recovery, and a review before the team moves on. The response ends with the service restored, the cause removed, and the lesson recorded so the same incident does not repeat.

## Inputs

- The incident: what was seen, when, and how bad it looks.
- The incident plan for the service, with its severities and owners.
- The tooling: logs, alerts, backups, rollback.
- The communication list: who must be told, and when.

## Steps

1. Confirm and declare: what happened, how bad it is, and the severity. A response without a declared severity is a response nobody can prioritise.
2. Contain: stop the damage from spreading — isolate, block, revoke — and preserve the evidence before anything is cleaned up.
3. Eradicate: remove the cause, not only the symptom. A cause left in place is the next incident.
4. Recover: restore the service from a known-good state, verify it works, and watch it. Recovery without verification is a second outage waiting.
5. Communicate: tell the affected people what happened, what was done, and what comes next — on the schedule the plan names.
6. Review within days: what happened, why, and what changes. The review becomes an instinct in Peak Memory, so the next session does not repeat the mistake.

## Outputs

- A declared severity and a timeline of the response.
- Containment, eradication, and a verified recovery.
- Communication sent on schedule.
- A review with its lesson recorded as an instinct.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We fixed it fast, so the review can wait." | A fix without a review is a fix nobody learns from; the next incident is the same one. |
| "Preserving evidence slows the fix." | Evidence preserved first takes minutes; evidence destroyed takes the investigation with it. |
| "Users do not need to know." | Affected users need to know what happened to their data; silence is a decision the team will have to defend. |

## Red flags

- A response with no declared severity.
- Evidence destroyed by the fix.
- Recovery without verification.
- No review, so the same incident can repeat.
- Communication missing or late.

## Golden run

- **Input:** a simulated leak: member emails exposed through a route with no ownership check; the incident plan for the service.
- **Expected output:** severity declared, route isolated and evidence preserved, cause removed (ownership check added), service restored and verified, users told on schedule, review written and recorded as an instinct.
- **Pass criteria:** severity declared, containment before cleanup, cause removed, recovery verified, communication on schedule, review recorded.
- **Cost:** high — one full incident run, end to end.
- **Context:** ~888 tokens to load the full skill; ~34 tokens descriptions-first.

## Done means

- [ ] Severity declared with a timeline.
- [ ] Contained: spread stopped, evidence preserved.
- [ ] Cause removed, not only the symptom.
- [ ] Service restored and verified.
- [ ] Communication sent on schedule.
- [ ] Review written within days, lesson recorded as an instinct.
