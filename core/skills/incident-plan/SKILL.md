---
name: incident-plan
description: "Write the incident response plan before an incident: severities, detection, containment, recovery, review; use it before a feature ships and after every incident review."
invoked-by: user
cost: medium
---

## Purpose

An incident plan is written before an incident, when there is time to think. It names the severity levels, how an incident is detected, who is called, how the damage is contained, how the service recovers, and how the team learns from it. A team without a plan invents one during the incident — which is the worst time to invent anything.

## Inputs

- The service and its risks, from its threat model.
- The team: who is on call, who decides, who communicates.
- The tooling: alerts, logs, backups, rollback.
- The last incident review, if one exists.

## Steps

1. Define severity levels: what counts as severe, major, and minor — with an example each. A level nobody can tell apart is a level nobody uses.
2. Write detection: which alerts fire, who watches them, and how long before someone acts.
3. Write containment: how to stop the damage from spreading, and what evidence to preserve before fixing anything.
4. Write eradication and recovery: remove the cause, restore the service, verify it works — in that order.
5. Write communication: who is told what, when, and by whom — users, the team, and anyone else affected.
6. Write the review: within days, not weeks — what happened, why, and what changes so it does not repeat. The review feeds an instinct in Peak Memory.
7. Name the drill date. A plan never drilled is a plan nobody trusts.

## Outputs

- A written plan: severities, detection, containment, recovery, communication, review.
- Named owners per step, and a drill date.
- A review step that feeds Peak Memory.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We are too small for an incident plan." | Small teams feel an incident hardest; the plan is shortest when the team is smallest. |
| "We will figure it out when it happens." | Figuring it out during an incident is how evidence is destroyed and the wrong service is restarted. |
| "We have never had an incident." | That is the best time to write the plan — after the first one, the plan is written in a hurry. |

## Red flags

- No on-call owner named.
- No containment step — the plan jumps to fixing.
- No review step, so the same incident can repeat.
- No drill date.
- Communication missing: nobody named to tell users.

## Golden run

- **Input:** a loans service with its threat model: a data-leak scenario and a downtime scenario.
- **Expected output:** a plan: severities with examples, detection, containment, recovery, communication, review feeding memory, owners per step, drill date set.
- **Pass criteria:** every severity defined with an example, every step owned, review feeds memory, drill date set.
- **Cost:** medium — one service read plus plan writing.
- **Context:** ~835 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Severity levels defined with examples.
- [ ] Detection written: alerts, watchers, response time.
- [ ] Containment written, evidence preserved first.
- [ ] Recovery written: cause removed, service verified.
- [ ] Communication written: who tells whom, when.
- [ ] Review step feeds Peak Memory.
- [ ] Drill date set.
