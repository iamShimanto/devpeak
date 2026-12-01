<!--
When to use: within days of an incident, after service is restored — to record what happened, why, and what changes so it does not happen again.
When not to use: do not use it during an incident (use incident-runbook.md), or as a live status update (use the incident comms channel instead).
-->

# Postmortem — <Incident title>

Postmortem for the incident on <date> that affected <service or users>. Written after the service was restored, so the record is calm and complete.

## Summary

- **Date and time:** <Start and end, with timezone.>
- **Duration:** <How long the incident lasted.>
- **Severity:** <e.g. SEV-1 / SEV-2 — and what that severity means here.>
- **Impact:** <Who was affected, and what they could not do — with numbers where known.>
- **Detection:** <How it was found: alert, user report, or routine check.>

## Timeline

| Time | What happened |
| ---- | ------------- |
| <Time> | <First signal: the alert, error, or report that started it.> |
| <Time> | <What was checked first, and what it showed.> |
| <Time> | <The containment step: what stopped the bleeding.> |
| <Time> | <The fix, and the check that proved service was back.> |
| <Time> | <Incident declared over, and who was told.> |

## Root cause

<The cause, stated plainly: what actually broke, and why — not the symptom, and not a person's name. Include the chain of events that led to it.>

## What went well

- <Something that worked: detection, a runbook step, a communication, or a rollback that behaved.>

## What went badly

- <Something that failed or slowed the response: a missing alert, an unclear owner, a step that did not work.>

## Action items

| Action | Owner | Due | Status |
| ------ | ----- | --- | ------ |
| <The change that prevents a repeat — at the cause, not the symptom.> | <Name> | <Date> | <Open / Done> |
| <The detection improvement: the alert or check that would have caught it sooner.> | <Name> | <Date> | <Open / Done> |
| <The docs or runbook fix, if the runbook was wrong or missing.> | <Name> | <Date> | <Open / Done> |

## Lessons

<One or two sentences: what the team will do differently next time, and what this incident proved about the system.>
