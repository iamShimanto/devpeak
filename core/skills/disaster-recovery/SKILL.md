---
name: disaster-recovery
description: Write and rehearse the disaster recovery plan — what counts as a disaster, how the service comes back, and in what order; use it before the service matters and rehearse it on a schedule.
invoked-by: both
cost: high
---

## Purpose

A disaster is the failure the normal plans do not cover: the region is down, the database is gone, the provider is unreachable. Disaster-recovery writes what happens then — what counts as a disaster, who declares it, what comes back first, and how long each part may take — so the recovery is a plan followed under pressure, not a meeting held during one.

The plan is rehearsed, because a plan never rehearsed is a plan assumed. The rehearsal runs on a schedule, against copies, and its result is recorded — what worked, what was slow, what was missing — and the plan is fixed from the rehearsal, not from the disaster. A team that rehearses once a year discovers its plan is out of date once a year, which is better than discovering it during the disaster.

## Inputs

- The service, its data, and where each part lives.
- The disasters the plan covers: region loss, data loss, provider loss.
- The backup plan and the restore runbook — see the backup-plan and restore-runbook skills.

## Steps

1. Name what counts as a disaster: the region is down, the database is gone, the provider is unreachable — each with the signal that declares it. A disaster with no declared signal is a disaster argued about while it runs.
2. Name who declares it, and who runs the recovery. One decider, one runner, named in advance — the recovery is not a committee.
3. Write the order of return: what comes back first, what waits, and what may take the longest. The order is a decision made now, not during the disaster.
4. Set the targets as numbers: how much data may be lost, and how long the return may take — for each part of the service. A target written as "as fast as possible" is a target that cannot be rehearsed.
5. Rehearse on a schedule, against copies: declare the disaster, run the plan, time each part, and record what worked, what was slow, and what was missing. The rehearsal is the proof the plan works.
6. Fix the plan from the rehearsal, and file it where the on-call person finds it in one read — next to the incident runbook. A plan fixed only after a real disaster is a plan that failed once already.

## Outputs

- A plan naming the disasters, the decider, the runner, and the order of return.
- Targets as numbers: data loss allowed, and time allowed, per part.
- A rehearsal record: what worked, what was slow, what was missing, and what changed.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "A disaster will not happen to us." | A disaster plan is for the failure the normal plans do not cover; the plan exists because the failure is possible, not because it is likely. |
| "We will figure it out if it happens." | Figuring it out during a disaster is a meeting held under pressure; the order and the targets are decided now. |
| "The rehearsal is expensive, we can skip this one." | A skipped rehearsal is a plan assumed; the rehearsal runs on a schedule, and its result fixes the plan. |
| "The targets can be "as fast as possible"." | As fast as possible cannot be rehearsed or measured; the targets are numbers, per part of the service. |

## Red flags

- No signal declares a disaster, so the disaster is argued about while it runs.
- No decider or runner is named in advance.
- The order of return is undecided, or the targets are not numbers.
- The plan was never rehearsed, or the rehearsal result never fixed the plan.
- The plan is filed where the on-call person cannot find it in one read.

## Golden run

- **Input:** a service with a database and uploaded files, running in one region, with daily backups to a separate store.
- **Expected output:** a plan naming region loss as a disaster, the decider and the runner, the order of return (database, then files, then service), targets as numbers, and a rehearsal record.
- **Pass criteria:** every disaster has a declaring signal, the order and the targets are numbers, and the rehearsal was run and its findings fixed the plan.
- **Cost:** high — plan, targets, rehearsal, fixes, filing.
- **Context:** ~1211 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Every disaster the plan covers has a declaring signal.
- [ ] One decider and one runner are named in advance.
- [ ] The order of return is written, with the targets as numbers per part.
- [ ] The plan was rehearsed on a schedule, against copies.
- [ ] The rehearsal record names what worked, what was slow, and what was missing.
- [ ] The plan was fixed from the rehearsal and filed next to the incident runbook.
- [ ] The backup plan and the restore runbook are named as the plan's inputs.
