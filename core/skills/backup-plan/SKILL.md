---
name: backup-plan
description: Write the backup plan for one project's data — what is copied, how often, where it lives, and how long it is kept; use it before the data matters and on a schedule after that.
invoked-by: both
cost: low
---

## Purpose

Data that is not backed up is data already lost — it just does not know it yet. Backup-plan writes down what is copied, how often, where the copies live, and how long each copy is kept, so the backup is a plan with a schedule and not a hope. A backup taken by hand when someone remembers is a backup that stops the week the person is away.

The plan also names the proof. Every backup is proven by restoring it — see the restore-runbook skill — because a backup that has never been restored is a backup that has never been tested. A copy that cannot restore is not a backup; it is a file that takes up space and gives false comfort.

## Inputs

- The data that matters: database, files, and config.
- The schedule the data needs, and how long each copy is kept.
- Where the copies live — a different place from the original, always.

## Steps

1. List the data that matters: the database, the uploaded files, and the config that cannot be rebuilt from code. Data that can be rebuilt from the repository does not need a copy; data that cannot does.
2. Set the schedule from how much loss the project can bear: how often a copy is taken, and how far back the copies reach. The schedule is a decision with a number, not a feeling.
3. Pick the copy's home: a different machine, a different store, a different region where one exists — never the same disk as the original. A backup on the same disk dies with the disk.
4. Write the plan: what is copied, when, where it lives, how long it is kept, and who owns it. The owner is a person, not a team.
5. Prove the plan by restoring a copy — the restore-runbook skill runs the proof — and record the restore time. A plan whose restore was never proven is a plan assumed.
6. Put the schedule on the calendar or the scheduler, so the copy happens without anyone remembering, and check the copies on a schedule too — a backup that silently stopped is worse than no backup, because it lies.

## Outputs

- A backup plan naming what is copied, how often, where it lives, and how long it is kept.
- A named owner for the plan.
- A restore proof with the time it took, recorded with the plan.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The database is small, we can copy it when we need to." | A copy taken when needed is a copy taken after the loss; the schedule runs before anyone needs it. |
| "The backup on the same disk is fine, the disk is reliable." | A reliable disk still fails, and the backup on it fails with it; the copy lives somewhere else. |
| "We will test the restore when we need it." | A restore tested when needed is a restore tested during the loss; the proof runs now, on a schedule. |
| "The plan is obvious, it does not need writing down." | A plan nobody wrote down is a plan nobody can check; the written plan is what the schedule follows. |

## Red flags

- Some data that cannot be rebuilt has no copy.
- The copy lives on the same disk or machine as the original.
- The schedule has no owner, or the copies are never checked.
- A restore was never proven, so the backup is assumed to work.
- The retention is unstated, so copies pile up or vanish without a decision.

## Golden run

- **Input:** a project with a Postgres database and uploaded files, and no backup of either.
- **Expected output:** a plan naming the database and the files, a daily copy to a separate store, a 30-day retention, a named owner, and a restore proof with its time.
- **Pass criteria:** every irreplaceable data set has a copy, the copy lives away from the original, and the restore proof is recorded.
- **Cost:** low — plan, schedule, restore proof.
- **Context:** ~1105 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] Every data set that cannot be rebuilt has a copy in the plan.
- [ ] The schedule states how often and how far back, as numbers.
- [ ] Every copy lives away from the original data.
- [ ] Retention is stated, so copies neither pile up nor vanish unnoticed.
- [ ] The plan has a named owner.
- [ ] A restore was proven and its time recorded with the plan.
- [ ] The schedule runs without anyone remembering, and the copies are checked on a schedule.
