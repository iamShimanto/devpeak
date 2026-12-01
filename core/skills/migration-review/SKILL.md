---
name: migration-review
description: Review one schema migration before it runs — backwards compatibility, data volume, locking, and the rollback — before it reaches production; use it when a migration is written and before it is applied anywhere that matters.
invoked-by: both
cost: medium
---

## Purpose

A migration runs once and cannot be un-run by wishing: a column added as `NOT NULL` with no default fails outright on a non-empty table and breaks every insert the old code makes, an index built without CONCURRENTLY blocks every write, a constraint added before the data is clean fails halfway and leaves the schema half-moved. Migration-review reads one migration before it runs — against the live data, the live traffic, and the rollback — and says whether it is safe to apply, and what to change if it is not.

The review starts from the data, not the SQL. Ask how many rows the migration touches, what the table looks like under load, and what happens if the migration fails halfway. A migration that is safe on an empty table and dangerous on a full one is dangerous — the review judges it on the production table, never on the dev copy.

The neighbours draw the boundary of this skill. migration applies the migration — migration-review judges whether it is safe to apply. schema-review reviews a proposed schema change for correctness and compatibility — migration-review judges the run itself: locking, volume, order, and rollback. database-test tests the data layer, migrations on a copy included — migration-review is the judgement before the test runs on anything that matters.

## Inputs

- The migration files: up and down, with the exact SQL.
- The live table sizes: row counts for every table the migration touches.
- The traffic pattern: which tables are written while the migration would run.
- The rollback plan: how the migration is undone, and what happens to data written after it.

## Steps

1. Read the up migration statement by statement and name what each one locks and for how long. An `ALTER TABLE` that rewrites the table, a `CREATE INDEX` without `CONCURRENTLY`, a constraint added in one step — each is judged on the production row count, not the dev row count.
2. Check backwards compatibility: the old code must keep working against the new schema until the deploy finishes. A column added as `NOT NULL` with no default, a column renamed in one step, a type changed in place — each breaks the old code and is blocking.
3. Check the data volume: a backfill over 480,000 rows in one statement holds a lock and a transaction too long. A migration that touches many rows must batch, with a pause between batches, or run as a separate step.
4. Check the down migration: it exists, it undoes the up migration, and it says what happens to data written after the up migration ran. A migration with no down, or a down that destroys data silently, is a finding.
5. Check the order: the migration runs in the deploy order the project uses — expand then contract, never both in one step. A migration that adds a column and drops the old one in the same file is blocking.
6. Check the failure modes: what happens if the migration fails halfway — which statements already ran, whether the schema is left half-moved, and how the run is resumed. A migration with no answer for a halfway failure is a finding.
7. Sort findings by severity — blocking (breaks old code, locks writes on a large table, no down migration, one-step rename), major (unbatched backfill, missing failure plan), minor (naming, comment) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
8. Hand the findings to the author with concrete fixes, each tied to a statement — "add the column nullable, backfill in batches of 10,000, then set NOT NULL in a second migration" is a fix; "make it safer" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a migration statement.
- The compatibility verdict: old code works against the new schema, or it does not.
- The rollback verdict: the down migration undoes the change, and the data outcome is named.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| It ran fine on my machine | The dev table is empty and the production table has 480,000 rows — the review judges the production table |
| The deploy is at night, nobody writes then | Night traffic is still traffic, and a lock does not care what time it is |
| We can fix the schema by hand if it fails | A halfway migration fixed by hand is a schema nobody can reproduce — the down migration is the fix |
| The column is only added, nothing breaks | A column added as NOT NULL with no default breaks every insert the old code makes |

## Red flags

- A column added as `NOT NULL` with no default on a non-empty table.
- A column renamed or a type changed in one step.
- An index built without `CONCURRENTLY` on a written table.
- A backfill over many rows in one statement.
- No down migration, or a down that destroys data silently.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** migration 004 adds a `status` column to `loans` (480,005 rows) as `NOT NULL` with no default, adds a foreign key to `borrowers`, and creates an index without `CONCURRENTLY`. There is no down migration.
- **Expected output:** a review with 3 blocking findings (the `NOT NULL` column with no default breaks every insert the old code makes; the index without `CONCURRENTLY` locks writes on a 480,005-row table; there is no down migration), 1 major (the foreign key is added before the data is checked clean), a NEEDS CHANGES verdict, and a concrete fix per finding: add the column nullable, backfill in batches, then set `NOT NULL` in a second migration; build the index with `CONCURRENTLY`; write the down migration.
- **Pass criteria:** every statement was judged on the production row count, backwards compatibility was checked against the old code, the down migration was checked for existence and data outcome, every finding names its statement, and the verdict matches the findings.
- **Cost:** medium — one migration read against live table sizes.
- **Context:** ~1726 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Every statement was judged on the production row count, not the dev copy.
- [ ] The old code keeps working against the new schema until the deploy finishes.
- [ ] Backfills over many rows are batched, with a pause between batches.
- [ ] The down migration exists and names the data outcome.
- [ ] The migration follows expand-then-contract, never both in one step.
- [ ] The halfway-failure outcome is named, and the run can resume.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
