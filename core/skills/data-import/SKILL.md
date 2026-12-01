---
name: data-import
description: Load real external data into the database once — format, mapping, validation, and counts reconciled; use it when a file or feed from outside must land in the tables.
invoked-by: both
cost: low
---

## Purpose

Data from outside arrives in someone else's shape: a partner's CSV with their column names, their date format, their idea of what a missing value means. Data-import is the one careful load that turns that file into rows the system can trust — the format agreed first, every row validated before any row is written, and the counts reconciled at the end so the number that landed is the number that was sent, minus the rows that were rejected for a named reason.

The load is proven safe before it is real. A dry run validates the whole file and reports what would be created, updated, rejected, and skipped — and the requester approves that report before a single row is written. A load that writes first and checks later cannot be undone cleanly.

The neighbours draw the boundary of this skill. data-export is the same formats in the opposite direction — data leaving, not arriving. etl-pipeline is the repeatable scheduled pipeline; data-import is one load, done once, with a human approving the dry run. seed-data is fixed demo rows written by the team; data-import is real data from outside, and the two must never be confused — real data is never seeded, and demo data is never imported as if it were real.

## Inputs

- The data-import template from core/templates/data-import.md.
- The source file or feed, with a sample, its format, and its owner.
- The target tables, and the mapping from source columns to table columns.
- The validation rules: required fields, formats, ranges, references, duplicates.
- The requester who approves the dry run, and the rollback that undoes the load.

## Steps

1. Fill in the import spec from the template: purpose, source, frequency, owner, file format, columns in order, size limit, and the sample file's path in the repo.
2. Write the column mapping down, one row per source column: target column, type, and the rule that converts it — date formats, currency units, code lists. A mapping that lives only in code cannot be reviewed.
3. Write the validation rules as a table: required fields, well-formed values, ranges, references that must already exist, and duplicates against what is already imported. Validation runs on the whole file before any row is written.
4. Run the dry run: validate every row, count the total, the valid, the rejected with reasons, and the would-be created versus updated. Nothing is written.
5. Hand the dry-run report to the requester for approval. If more than the agreed share of rows fail, the import does not run — the file goes back to its source.
6. Run the real import in one transaction where the data allows: all-or-nothing by default, partial only when the spec names the condition. Every imported row records its source: import id, source file, imported time.
7. Make the import idempotent: re-running the same file matches on its key — the external id — and creates no duplicates.
8. Reconcile the counts after the run: rows in the file, rows created, rows updated, rows rejected, rows skipped as duplicates — against the dry run. Any gap is investigated, not shrugged off.
9. Write the rollback into the spec before the run, not after: how the load is undone — deleting rows by import id — and who may do it.

## Outputs

- A completed import spec: format, mapping, validation, error handling, dry run, execution, rollback.
- A dry-run report, approved by the requester before the real run.
- An error report: every rejected row with its row number, field, and reason.
- A reconciliation: file rows against created, updated, rejected, and skipped.
- The rollback steps, written before the run.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The file is small, load it and check afterwards | A bad row written is a bad row in the system; validation before writing is the only point it is cheap |
| The dry run is a formality, the file looks fine | A file that looks fine has failed every import that ever skipped its dry run |
| Rejected rows can be dropped quietly | A dropped row with no reason is data the sender believes arrived — the error report is the proof it did not |
| Re-running the file is harmless, duplicates can be cleaned later | Duplicates found later are duplicates a user may already have acted on; idempotency is decided before the run |

## Red flags

- Rows were written before the whole file was validated.
- No dry run ran, or the requester never approved its report.
- Rejected rows have no error report with row number, field, and reason.
- The counts do not reconcile: rows in, rows landed, and rows rejected do not add up.
- Re-running the same file creates duplicates.
- No rollback is written, or it was written after the load.

## Golden run

- **Input:** a CSV of 1,200 borrower rows from partner bank North Bank — columns external_id, full_name, national_id, phone, district — to load into the borrowers table of a lending app.
- **Expected output:** an import spec with the mapping and validation rules, a dry-run report showing 1,184 valid, 12 duplicate external_ids, and 4 rows rejected (2 missing national_id, 2 malformed phones), an approved real run, and a reconciliation of 1,200 = 1,184 created + 12 skipped + 4 rejected.
- **Pass criteria:** no row was written before the dry run was approved, every rejected row has its row number, field, and reason, the counts reconcile exactly, and a second run of the same file creates zero new rows.
- **Cost:** low — one import specified, dry-run, and loaded, local only, no external calls.
- **Context:** ~1604 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The import spec names the format, mapping, validation, and rollback.
- [ ] Every source column maps to a target column with its conversion rule.
- [ ] Validation runs on the whole file before any row is written.
- [ ] A dry run ran, and the requester approved its report.
- [ ] Every imported row records its import id, source file, and imported time.
- [ ] Re-running the same file creates no duplicates.
- [ ] The counts reconcile: file rows equal created plus updated plus rejected plus skipped.
- [ ] The rollback was written before the run, and the error report went to the requester.
