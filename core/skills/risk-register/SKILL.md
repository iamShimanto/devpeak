---
name: risk-register
description: Keep the living list of what could go wrong — each risk with its likelihood, impact, owner, mitigation, and trigger; use it from the first plan and on every status update, so a risk is never discovered twice.
invoked-by: model
cost: low
---

## Purpose

A risk nobody wrote down is a risk nobody owns, and it is always discovered at the worst moment — the week it happens. The risk register is the project's memory of what could go wrong: each risk named plainly, scored for likelihood and impact, given an owner, given a mitigation, and given a trigger — the observable sign that says the risk is now happening. It is a living list: reviewed on every status update, retired when it passes, promoted when it grows.

The neighbours draw the boundary of this skill. assumption-log records what the plan takes as true and how each assumption is tested; a risk is something that may go wrong, an assumption is something taken as true — they are different lists, and mixing them hides both. sprint-status reports what is blocked right now; the register tracks what may block later, and a risk whose trigger has fired becomes a status item, not a second entry. When a risk has already happened, it leaves the register and becomes a blocker in sprint-status.

## Inputs

- The brief, the spec, and the plan, so risks are drawn from the real work.
- The assumption-log, because every untested assumption is a risk in disguise.
- The current sprint status, so risks that have already fired are not listed twice.
- The owners who can actually mitigate each risk.

## Steps

1. Walk the plan milestone by milestone and ask, for each one, what could go wrong here.
2. For each risk, write it as one sentence: the event, not the worry — "the PDF library fails on large statements", not "PDFs are risky".
3. Score likelihood (low, medium, high) and impact (low, medium, high), and say why in one line each.
4. Give every risk an owner — a person, not a team — and a mitigation: what is done now to make it less likely or less harmful.
5. Give every risk a trigger: the observable sign that it is happening, so nobody has to guess.
6. Order the register by impact first, then likelihood; the top three are the ones the next status update must mention.
7. Review the register on every sprint-status: retire what passed, promote what grew, add what is new.

## Outputs

- The register: each risk with likelihood, impact, owner, mitigation, and trigger.
- The top three risks, named for the next status update.
- Retired risks, kept with the date they passed, so the history is not lost.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Naming risks is pessimism, the team should stay positive | A named risk with a mitigation is optimism with a plan; an unnamed one is just hope |
| Risks can be handled when they happen | When they happen there is no time to invent a mitigation — that is what the register is for |
| The owner can be the team | A risk owned by a team is owned by nobody; the trigger fires and everyone waits for someone else |
| Small risks do not need writing down | Small risks are the ones that combine — three small ones firing together are one big one |

## Red flags

- A risk is written as a worry ("PDFs are risky") instead of an event.
- A risk has no owner, or its owner is a team.
- A risk has no trigger — nobody can tell when it has fired.
- The register was written once and never reviewed.
- A risk that has already fired is still listed as a risk instead of a blocker.
- The top three risks never change, even as the project does.

## Golden run

- **Input:** the plan for monthly statements in the loans app: statement data, rendering, delivery — with the PDF library unproven and borrower emails incomplete.
- **Expected output:** a register with each risk scored, owned, mitigated, and triggered, and the top three named for the next status.
- **Pass criteria:** every risk is one event sentence with likelihood, impact, owner, mitigation, and trigger; the top three are ordered by impact; no fired risk is still listed as a risk.
- **Cost:** low — a living list, reviewed each sprint.
- **Context:** ~1189 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] Every risk is one sentence naming the event, not a worry.
- [ ] Every risk has likelihood and impact, each with its reason.
- [ ] Every risk has one named owner — a person, not a team.
- [ ] Every risk has a mitigation and an observable trigger.
- [ ] The register is ordered by impact, then likelihood.
- [ ] The top three risks are named for the next status update.
- [ ] Retired risks are kept with the date they passed.
- [ ] The register is reviewed on every sprint-status, not written once.
