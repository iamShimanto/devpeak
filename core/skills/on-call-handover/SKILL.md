---
name: on-call-handover
description: Hand over on-call duty cleanly — what is running, what is fragile, what is already broken, and who to wake; use it at every rotation change and before any holiday.
invoked-by: user
cost: low
---

## Purpose

On-call is a duty, not a name on a list. On-call-handover makes the handover a real transfer: the outgoing person writes down what is running, what is fragile, what is already broken, and what changed since the last handover — and the incoming person reads it, asks questions, and confirms they understand before the duty moves. A handover that is only a name changing hands leaves the new person to discover the fragile parts during the incident.

The handover also names the escalation. Who to wake when the incident is bigger than one person, and how to reach them — so the person on call never has to decide, alone at 3 a.m., whether to wake someone. A rotation with no escalation path is a rotation that leaves one person alone with the worst incident.

## Inputs

- The services the on-call person covers, and their state.
- What is fragile, what is already broken, and what changed recently.
- The escalation path: who to wake, and how to reach them.
- The template in core/templates/on-call-handover.md.

## Steps

1. Write the handover from the on-call-handover template: services and their state, open incidents, fragile areas, recent changes, and the known risks — each in one line, with the evidence behind it.
2. List what is already broken or degraded, even if it is being watched: the new person must know what is normal-broken and what is new-broken, or every alert looks like the incident.
3. Name the escalation path: the second person, the manager, and the specialist for each service — with how to reach each one. An escalation path with no contact details is not a path.
4. Walk through the handover together: the incoming person reads it, asks what is unclear, and confirms they can reach the dashboards, the logs, and the runbooks. A handover nobody reads is a handover that did not happen.
5. Confirm the tools: the incoming person can receive alerts, can reach the services, and can run the rollback. An on-call person who cannot roll back is an on-call person who can only watch.
6. File the handover with the date and both names, so the next rotation starts from the last one, not from scratch.

## Outputs

- A handover from the template: services, state, fragile areas, open incidents, recent changes.
- A named escalation path with contact details.
- A confirmation that the incoming person can receive alerts, reach the dashboards, and run the rollback.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Nothing is broken, so the handover can be short." | Nothing broken is still a state worth writing down — with the fragile areas, or the new person learns them during the incident. |
| "The new person can read the dashboards themselves." | Dashboards show numbers, not context; the handover says what is normal-broken and what changed, which no dashboard says. |
| "Escalation is obvious — wake the team lead." | Obvious at noon is not obvious at 3 a.m.; the path names the person and how to reach them. |
| "The tools worked last rotation, they will work now." | Access expires and rotations change; the handover confirms the new person can actually receive alerts and roll back. |

## Red flags

- The handover has no fragile areas, or no open incidents listed.
- The escalation path has no named person or no contact details.
- The incoming person never read the handover, or never confirmed they understood it.
- The incoming person cannot receive alerts or cannot run a rollback.
- The handover is not filed, so the next rotation starts from scratch.

## Golden run

- **Input:** a weekly rotation change, with one service degraded and one deploy landing the day before.
- **Expected output:** a handover naming the degraded service, the recent deploy, the escalation path with contacts, and a confirmation that the incoming person can receive alerts and roll back.
- **Pass criteria:** every fragile area is listed, the escalation path is named with contacts, and the incoming person confirms tools and access.
- **Cost:** low — handover, walkthrough, confirmation.
- **Context:** ~1234 tokens to load the full skill; ~40 tokens descriptions-first.

## Done means

- [ ] Services, state, fragile areas, open incidents, and recent changes are all listed.
- [ ] What is already broken is named, so new breakage is visible.
- [ ] The escalation path names a person and how to reach them, for each service.
- [ ] The incoming person read the handover and asked what was unclear.
- [ ] The incoming person confirmed they can receive alerts, reach the dashboards, and run a rollback.
- [ ] The handover is filed with the date and both names.
- [ ] The handover came from the on-call-handover template, and any change to the template is named.
