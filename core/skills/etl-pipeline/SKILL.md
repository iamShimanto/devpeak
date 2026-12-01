---
name: etl-pipeline
description: Build one repeatable extract-transform-load pipeline — source, transform, load, schedule, and failure handling; use it when the same data must move on a schedule, not once.
invoked-by: both
cost: low
---

## Purpose

Some data moves once; some data moves every night. A pipeline is the second kind: the same extract, the same transforms, the same load, on a schedule, with an owner who is paged when it fails. Etl-pipeline builds one such pipeline — a single named movement of data from a source to a destination — so the nightly report, the dashboard, or the downstream service reads data that arrived on time, in the shape it expects, with the bad rows quarantined instead of silently dropped.

The pipeline is repeatable or it is not a pipeline. Re-running a load creates no duplicates, a failed run leaves the previous good data in place, and a missed window can be backfilled by a named person. A pipeline that must be re-run by hand, or that corrupts the destination when it fails halfway, is a script with a schedule, not a pipeline.

The neighbours draw the boundary of this skill. data-import is one load, done once, with a human approving the dry run; etl-pipeline is the repeatable scheduled movement of the same data. data-quality checks the data; the pipeline moves it — and the pipeline's own quality checks fail the run when the data does not hold. data-export is one extract for one use; etl-pipeline is the whole pipeline — extract, transform, and load together, on a schedule.

## Inputs

- The ETL pipeline document template from core/templates/etl-pipeline-doc.md.
- The source: system, tables or endpoints, access, and volume.
- The destination: system and table, load mode, deduplication key, and retention.
- The transforms: the rules, and the rules that must never change silently.
- The schedule, the owner, and the alert channel.

## Steps

1. Fill in the pipeline document from the template: purpose, owner, consumers, source, transforms, destination, schedule, failure handling, and monitoring.
2. Name the owner — a person, not a team — who is paged when the pipeline fails, and the consumers who read the destination.
3. Define the source: the system, the tables or endpoints, the fields taken from each, the read-only access, and the volume per run.
4. Write the transforms as numbered steps, each with its reason: filter, join, normalise formats and timezones, aggregate. Name the rules that must never change silently — such as the definition of an active loan — and send changes to them through review.
5. Define the destination: system and table, load mode — full refresh or incremental on a watermark column — the deduplication key, and how long rows live there.
6. Decide failure handling before the first run: retries with a limit, then stop and wait for a human; partial loads never committed — the load is transactional, or staged then swapped; failed rows quarantined with their reason, never dropped silently.
7. Build the quality checks into the run: row count within the agreed band of yesterday, no nulls in the key column, no duplicates on the deduplication key. A failed check fails the run.
8. Schedule the run and its backfill: when it runs, how long it should take, the alert if it exceeds that, and how a missed window is re-run and by whom.
9. Run it once end to end on real-shaped data, prove the counts reconcile, prove a re-run creates no duplicates, prove a forced failure leaves the previous good data in place, and record the duration.

## Outputs

- A completed pipeline document: source, transforms, destination, schedule, failure handling, monitoring.
- The pipeline itself, scheduled, with its owner and alert channel.
- The quality checks that fail the run when the data does not hold.
- A first-run proof: counts reconciled, re-run creates no duplicates, failure leaves good data in place.
- A dashboard showing last run, duration, rows loaded, and rows quarantined.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The pipeline can be re-run by hand when it fails | A pipeline that needs a human to notice it failed is a pipeline that silently stops the week the human is away |
| Failed rows can be dropped, they are few | A dropped row with no record is data the destination believes it has — quarantine keeps the proof and the reason |
| The load can commit as it goes, it is faster | A load that commits as it goes leaves half a dataset behind when it dies — the destination must be whole or untouched |
| Quality checks can be added later, the pipeline works now | A pipeline without checks delivers bad data on schedule — the checks are what make the schedule trustworthy |

## Red flags

- The pipeline has no named owner, or the owner is a team.
- Re-running a load creates duplicates.
- A failed run leaves partial data in the destination.
- Failed rows are dropped with no quarantine and no reason.
- A transform rule changed without review — the definition of a key figure drifted.
- No quality check fails the run, so bad data lands on schedule.

## Golden run

- **Input:** a lending app needs nightly loan-repayment totals in its reporting warehouse: repayments from production PostgreSQL, aggregated by branch and day, loaded every night at 02:00 UTC.
- **Expected output:** a pipeline document naming the source, the transforms (filter to posted repayments, join loans for branch, normalise to UTC, sum by branch and day), the destination table reporting.daily_repayments with a deduplication key on (branch_id, day), a 02:00 UTC schedule, 3 retries 5 minutes apart, and a dashboard showing the last run.
- **Pass criteria:** the first run loads 12,400 repayment rows into 86 branch-day totals that reconcile with production, a re-run loads zero new rows, a forced failure leaves the previous night's totals untouched, and a quality check fails the run when the row count falls outside ±10% of yesterday.
- **Cost:** low — one pipeline documented, built, and proven, local only, no external calls.
- **Context:** ~1696 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The pipeline document names the source, transforms, destination, schedule, and owner.
- [ ] The owner is a person, and the alert channel is named.
- [ ] Every transform is a numbered step with its reason, and silent-change rules are named.
- [ ] The load mode and deduplication key are stated; re-runs create no duplicates.
- [ ] A failed run leaves the previous good data in place; partial loads are never committed.
- [ ] Failed rows are quarantined with their reason, never dropped silently.
- [ ] Quality checks fail the run when the data does not hold.
- [ ] The first run was proven end to end, with its duration recorded and a backfill path named.
