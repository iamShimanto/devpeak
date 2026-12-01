---
name: data-quality
description: Check one dataset against its rules and report what fails — completeness, uniqueness, ranges, and referential integrity; use it when a dataset must be trusted before it is used, reported on, or loaded downstream.
invoked-by: both
cost: low
---

## Purpose

A dataset is trusted until it is checked, and the check usually comes too late — after the report went out, after the pipeline loaded it, after a decision was made on it. Data-quality checks one dataset against its rules before it is used: which values are missing, which are duplicated, which fall outside their range, which point at rows that do not exist. The output is a report, not a fix: what failed, how many rows, which rows, and how bad it is.

The check does not repair the data. Repairing belongs to the owner of the data, with the cause found first — a missing value is a symptom, and fixing the value without fixing the form that let it through guarantees the next batch fails the same way. This skill finds and reports; the fix is a separate decision.

The neighbours draw the boundary of this skill. etl-pipeline moves the data; data-quality checks it — and the pipeline's own quality checks are this skill's rules, run inside the run. audit-log records who changed a value; data-quality checks the values themselves — the log says who, this skill says what is wrong. seed-data fills rows; seed rows must pass the same quality checks as real rows, because a test that passes on bad seed data proves nothing.

## Inputs

- The dataset to check: table, scope, and row count.
- The rules: completeness, uniqueness, ranges, and referential integrity, written down per field.
- The thresholds: how many failures make the dataset unusable, and for what purpose.
- The owner who receives the report and decides the fix.
- The last known good state, if one exists, to compare against.

## Steps

1. Name the dataset and its scope: which table, which rows, and the purpose the data must be good enough for — a report, a load, a decision — because the bar depends on the use.
2. Write the rules down per field before running anything: which fields must never be null, which must be unique, which ranges a number must fall in, which references must resolve to a real row. A rule discovered after the check is a rule the check did not run.
3. Run the completeness checks: count the nulls and empty values in every required field, and name the rows.
4. Run the uniqueness checks: count the duplicated values in every field that must be unique, and name the rows on both sides of each duplicate.
5. Run the range checks: count the values outside their allowed range — a negative loan amount, a due date before the loan was issued, a rate above the legal cap — and name the rows.
6. Run the referential checks: count the rows whose foreign key points at nothing — a loan with no borrower, a repayment with no loan — and name the rows.
7. Write the report: for each rule, the failures, the count, the share of the dataset, and the row ids. State the verdict: usable, usable with the failures excluded, or unusable — against the thresholds agreed for this purpose.
8. Hand the report to the owner with the failing row ids attached. Do not fix the rows in this run; record what the owner decides, and what caused the failures, so the source of the bad data can be fixed instead of the rows.

## Outputs

- The rule list, written before the check ran.
- A quality report: per rule, the failures, the count, the share, and the row ids.
- The verdict: usable, usable with exclusions, or unusable — against the agreed thresholds.
- The handoff to the owner, with the failing row ids and the suspected cause.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The data came from our own system, it must be clean | Our own system wrote the bad rows — the form, the import, or the migration that let them through is ours too |
| A few bad rows do not matter, the report is mostly right | A report that is mostly right is wrong in the rows nobody checked, which are the rows the decision rests on |
| Fix the bad values while checking, it saves a round | A value fixed in the check hides the cause — the next batch fails the same way, and nobody knows why |
| The rules are obvious, just run the check | A rule never written down is a rule the check did not run, and the report claims a clean bill it never earned |

## Red flags

- The check ran with no written rules — the report claims whatever the checker noticed.
- The report gives counts but no row ids, so nobody can find the failures.
- The verdict is missing, or it ignores the agreed thresholds.
- Bad rows were fixed inside the check instead of reported to the owner.
- Referential failures exist — rows pointing at nothing — and nobody asked how they got there.
- The same failures appear in the next check, because the cause was never fixed.

## Golden run

- **Input:** the loans table of a lending app — 480,000 rows — checked before the month-end report: required fields, unique loan numbers, amounts between 1,000 and 5,000,000, due dates after the issue date, and every borrower_id resolving to a borrower.
- **Expected output:** a report naming 37 rows missing due_date, 12 duplicated loan numbers (24 rows), 5 amounts outside the range, 3 loans with no borrower, each with its row ids, and a verdict of usable with the 69 failing rows excluded from the report.
- **Pass criteria:** every rule was written before the check ran, every failure has a count, a share, and row ids, the verdict follows the agreed thresholds, and the report went to the data owner with the suspected cause — a form that allowed a blank due date.
- **Cost:** low — one dataset checked and reported, local only, no external calls.
- **Context:** ~1611 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] The dataset and its scope are named, with the purpose the data must serve.
- [ ] Every rule was written down before the check ran.
- [ ] Completeness, uniqueness, range, and referential checks all ran.
- [ ] Every failure has a count, a share of the dataset, and row ids.
- [ ] The verdict follows the agreed thresholds, not a feeling.
- [ ] The report went to the owner with the failing row ids and the suspected cause.
- [ ] No bad row was fixed inside the check; the fix is the owner's decision.
- [ ] The cause of the failures was recorded, so the source can be fixed.
