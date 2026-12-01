---
name: rollback-plan
description: Write the rollback plan for one deploy — how the last good version comes back, in what order, and how the service is proven working again; use it before every deploy and the moment one fails.
invoked-by: both
cost: medium
---

## Purpose

A deploy without a rollback plan is a deploy with no way back. Rollback-plan writes the way back before the deploy starts: the last good version, the steps to restore it, the migrations to reverse, and the proof that the service works again — each step in order, each step with a named owner, and a time budget for the whole thing. A rollback written during the outage is a rollback written under pressure, and pressure is when steps get skipped.

The plan also names the decision. Who decides to roll back, and on what evidence — a failed live check, an error rate over the line, a missing dependency — so the decision is made by the evidence, not by the loudest voice in the room. A rollback that waits for a meeting is a rollback that lets the outage run.

## Inputs

- The deploy the plan covers, and its last good version.
- The migrations the deploy brings, with their rollback notes.
- The template in core/templates/rollback-plan.md.

## Steps

1. Name the last good version — the version, the artefact, and where it lives — before the deploy starts. A rollback with no named version is a rollback that has to be found first.
2. Write the steps from the rollback-plan template, in the order they run: stop the bad version, restore the good one, reverse the migrations it brought, prove the service works. Each step names its owner and its proof.
3. Name the decision: who calls the rollback, and on what evidence — the failed live check, the error rate, the missing dependency. The decision is evidence, not a vote.
4. Set the time budget: how long the whole rollback may take, and what happens if it runs over. A rollback with no budget is a rollback that drifts while users wait.
5. Rehearse the plan on a copy of the service where one exists, or walk it step by step with the team where it does not. A plan never rehearsed is a plan assumed.
6. File the plan with the release record, next to the deploy checklist, so the person on call finds it in one read instead of searching for it.

## Outputs

- A rollback plan from the template, with the last good version named.
- Steps in order, each with an owner, a proof, and a time budget.
- A named decider and the evidence that triggers the rollback.
- A rehearsal note, or a walked-through review where no copy exists.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The deploy will work, we do not need a way back." | Every deploy that ever failed was expected to work; the plan exists for the deploy that does not. |
| "We can write the rollback when the deploy fails." | A rollback written under pressure skips steps; the plan is written before, when the thinking is clear. |
| "Rolling back is obvious — put the old version back." | Obvious under no pressure is not obvious during an outage; the order, the migrations, and the proof are written down. |
| "The decision can wait until the team agrees." | A rollback that waits for agreement lets the outage run; the decider and the trigger are named in advance. |

## Red flags

- The last good version is not named, or its artefact cannot be found.
- A step has no owner, or no proof that it worked.
- The migrations have no rollback note, so the data cannot go back.
- No one is named to decide, or the trigger is a feeling rather than evidence.
- The plan was never rehearsed or walked through.

## Golden run

- **Input:** a deploy of version 0.3.0 over the good version 0.2.1, with one migration that adds a column.
- **Expected output:** a plan naming 0.2.1 and its artefact, steps in order (stop, restore, reverse the migration, prove), a named decider with the live-check trigger, and a time budget.
- **Pass criteria:** every step has an owner and a proof, the migration reversal is written, and the plan is filed with the release record.
- **Cost:** medium — plan, rehearsal, filing.
- **Context:** ~1188 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The last good version and its artefact are named before the deploy.
- [ ] Every step is in order, with an owner and a proof.
- [ ] Every migration the deploy brings has a written reversal.
- [ ] The decider and the trigger evidence are named in advance.
- [ ] A time budget is set for the whole rollback.
- [ ] The plan was rehearsed on a copy, or walked through with the team.
- [ ] The plan is filed with the release record, next to the deploy checklist.
- [ ] The plan came from the rollback-plan template, and any change to the template is named.
