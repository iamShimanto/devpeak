---
name: incident-comms
description: Run the communication during an incident — who is told what, when, and through which channel; use it the moment an incident is declared.
invoked-by: both
cost: medium
---

## Purpose

An incident with no communication is an incident where everyone guesses — users guess the service is gone for good, the team guesses someone else is handling it, and the manager guesses the impact. Incident-comms runs the communication on a schedule: the first message within minutes, updates at the interval the plan names, and the all-clear when the service is proven back. A message that says what is known, what is unknown, and when the next update comes is a message that stops the guessing.

The communication also separates the audiences. Users get the impact and the next update time, never the internal details; the team gets the timeline and the actions; the manager gets the impact and the decision points. A single message written for everyone serves no one, and a message that shares internal details with users creates a second problem while the first is still running.

## Inputs

- The incident: what is broken, since when, who is affected.
- The incident plan, with its communication schedule and its audiences.
- The channels: where users are told, where the team talks, where the manager reads.

## Steps

1. Send the first message within the minutes the plan names: what is broken, who is affected, what is being done, and when the next update comes. A first message that waits for certainty is a first message that never comes.
2. Separate the audiences: users get impact and the next update time; the team gets the timeline and the actions; the manager gets impact and decision points. One message for everyone serves no one.
3. Update on the schedule the plan names, even when nothing changed — "still working on it, next update at" is an update. Silence during an incident is read as nobody working on it.
4. Say what is unknown, plainly, next to what is known. A guess stated as fact is a fact that will be quoted when it turns out wrong.
5. Send the all-clear only after the service is proven back — health-check and deploy-verification green — and name what was fixed and what the follow-up is. An all-clear sent on hope is an all-clear that has to be taken back.
6. File the messages with the incident record, so the postmortem can read what was said, when, and to whom.

## Outputs

- A first message within minutes, naming impact, action, and the next update time.
- Updates on the plan's schedule, including when nothing changed.
- Separate messages per audience, with the all-clear sent only after proof.
- A filed record of what was said, when, and to whom.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We should wait until we know what happened before telling anyone." | Users already know something is broken; the first message says what is known and when the next update comes — certainty is not the price of honesty. |
| "One message to everyone is simpler." | Simpler for the writer, useless for the reader; each audience gets what it needs and nothing it should not have. |
| "No update is needed when nothing changed." | Silence reads as nobody working; an update that says still working, next update at, is an update. |
| "The all-clear can go out once the errors stop." | Errors stopping is not proof; the all-clear waits for the health and verification checks to pass. |

## Red flags

- The first message comes late, or never comes.
- Users receive internal details, or the team receives only the user message.
- Updates stop during the incident, leaving silence.
- A guess is stated as fact and later proven wrong.
- The all-clear goes out before the service is proven back.

## Golden run

- **Input:** a declared incident taking logins down, with an incident plan naming a 15-minute update interval.
- **Expected output:** a first message within minutes, updates every 15 minutes, separate messages for users, team, and manager, and an all-clear after the verification checks pass.
- **Pass criteria:** the first message is on time, the schedule held, the audiences are separate, and the all-clear waited for proof.
- **Cost:** medium — first message, scheduled updates, all-clear, filing.
- **Context:** ~1195 tokens to load the full skill; ~34 tokens descriptions-first.

## Done means

- [ ] The first message went out within the minutes the plan names.
- [ ] Every update kept the plan's schedule, including when nothing changed.
- [ ] Users, team, and manager each received the message meant for them.
- [ ] What was unknown was stated as unknown, never as fact.
- [ ] The all-clear went out only after health and verification passed.
- [ ] The messages are filed with the incident record.
