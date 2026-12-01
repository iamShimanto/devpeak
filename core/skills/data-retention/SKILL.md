---
name: data-retention
description: Set the retention rule for one dataset — how long rows live, when they are archived or deleted, and the proof the deletion ran; use it when a dataset gains a lifetime rule and on review after that.
invoked-by: both
cost: low
---

## Purpose

Data kept forever is a liability nobody chose, and data deleted early is evidence nobody can recover. The retention policy says, for exactly one dataset, how long each kind of data lives, when it is archived or deleted, and how the deletion is proven to have run. This skill writes that policy and the job that enforces it — one dataset per run, with a named owner and a review date.

Every period in the policy has a reason: the contract, the tax law, the debugging window, the undo window. The longest period is the ceiling — nothing in the dataset lives longer than it. Deletion is a hard delete by a scheduled job, logged with what was deleted, how many rows, and when — without the deleted content itself. And the policy says plainly that deleted data survives in backups until the backup retention expires, because pretending otherwise is how a deletion request is answered dishonestly.

The neighbours draw the boundary of this skill. backup-plan keeps copies; retention deletes originals, and the two retentions are decided together so a backup does not resurrect what retention deleted. soft-delete keeps the row for the undo window; retention decides when it is really deleted, and the purge job is where the two meet. data-anonymise keeps the shape without the person; retention deletes the row, and anonymise is what happens when the data must stay useful after the person is gone.

## Inputs

- The dataset: its tables, its owner, and the legal or contract basis for its longest period.
- The kinds of data inside it, and what each kind is for.
- The data-retention template from core/templates/data-retention.md.
- The backup retention, so the two are decided together.

## Steps

1. Define the scope: the dataset, its tables, its owner by name, and the legal basis for the longest period. This policy covers this dataset only — other datasets have their own.
2. Set a period for each kind of data, with a reason: user accounts until deletion is requested, activity logs 90 days for debugging, invoices 7 years for tax law, session tokens 30 days after expiry, deleted content 30 days in soft-delete then purged. A period with no reason is a guess, and guesses do not survive review.
3. Name the ceiling: the longest period in the policy. Nothing in the dataset lives longer than it, and any data kind that would outlive it is cut down or moved to another dataset.
4. Define how deletion works: a nightly job that hard-deletes rows older than the period — a flag is not a deletion. The job logs what was deleted, how many rows, and when, without the deleted content. Derived data — aggregates and search indexes — is rebuilt or purged with the source rows.
5. State the backup truth plainly: deleted data survives in backups until the backup retention expires. Write the date it will really be gone, so a deletion request can be answered honestly.
6. Define exceptions: a legal hold pauses deletion for the named data, recorded with who ordered it, why, and until when. An exception needs approval from a named role, recorded in the policy, not in chat.
7. Define user requests: a deletion request is handled within a stated number of days, covers this dataset plus the other places the same data lives, and the user is told what was deleted and what survives in backups until when.
8. Set the review: every 6 months, with the next review date written down, and prove the deletion ran — the job's log is the proof, checked on a schedule. A policy whose job silently stopped is a policy that lies. Save the policy from the template.

## Outputs

- One data-retention policy from the template: scope, periods with reasons, ceiling, deletion method, exceptions, user requests, review date.
- The deletion job named, with its log as the proof it ran.
- The backup-survival statement, with the date the data is really gone.
- Current legal holds, or "none" stated plainly.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Keep everything, storage is cheap | Storage is cheap and liability is not — data kept past its reason is data that can leak, be requested, and be held against the project |
| A soft-delete flag is a deletion | A flag hides a row; the data is still there, still readable, still leaked — retention means a hard delete by a job |
| Deleted data is gone, backups do not count | Backups hold the data until their own retention expires — a deletion request answered without that is answered dishonestly |
| The policy can be reviewed when someone remembers | A policy nobody reviews drifts past its law and its contract; the review date is written down, or it does not happen |

## Red flags

- A data kind has a period with no reason, or no period at all.
- The longest period is unstated, so nothing caps how long data lives.
- Deletion is a flag instead of a hard delete by a scheduled job.
- The deletion job has no log, or its log is never checked.
- The backup-survival statement is missing, so deletion requests are answered wrongly.
- A legal hold exists but is recorded only in chat.

## Golden run

- **Input:** the lending dataset holds `loans`, `payments`, and `activity_logs`: invoices must live 7 years for tax law, activity logs 90 days, soft-deleted loans 30 days then purged, and a borrower asks for their data to be deleted.
- **Expected output:** a retention policy naming 7 years as the ceiling, the nightly job deleting `activity_logs` older than 90 days and purging soft-deleted loans after 30 days, a log entry proving the last run deleted 1,240 log rows, and the borrower's request answered with what was deleted and the backup-survival date.
- **Pass criteria:** every data kind has a period with a reason, the ceiling is stated, deletion is a hard delete by a job with a log, the backup truth is written down, and the user request is handled within the stated days.
- **Cost:** low — one policy and one job log check, no code.
- **Context:** ~1731 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The scope names the dataset, its tables, its owner, and the legal basis.
- [ ] Every data kind has a retention period with a reason.
- [ ] The ceiling — the longest period — is stated.
- [ ] Deletion is a hard delete by a scheduled job, logged with count and date, and derived data is rebuilt or purged with the source rows.
- [ ] The backup-survival statement gives the date the data is really gone.
- [ ] Legal holds and exceptions are recorded in the policy with approver and expiry.
- [ ] User deletion requests have a stated deadline and a confirmation rule.
- [ ] The next review date is written down, and the job's log is checked on a schedule.
