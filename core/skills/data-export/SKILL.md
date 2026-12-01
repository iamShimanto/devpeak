---
name: data-export
description: Extract data out of the database for a named use — format, scope, counts, and personal data handled; use it when someone with a right to the data needs a file of it.
invoked-by: both
cost: low
---

## Purpose

Data leaves the database for a reason: finance needs the month's repayments, a partner needs a report, a user asks for their own records. Data-export is the one careful extract for that named use — the format the consumer can read, the scope they are allowed to see, the counts that prove nothing extra left, and the personal data handled before the file exists. An export is a file with a purpose, a requester, and an expiry — not a dump.

The scope is the discipline. An unfiltered export is refused, never silently full-table: every export has a filter — a date range, a status, a tenant — and a maximum range, so nobody walks out with the whole table by asking for a report. And personal data is masked or anonymised where the use allows it, before delivery, not after a complaint.

The neighbours draw the boundary of this skill. data-import is the same formats in the opposite direction — data arriving, not leaving. backup-plan is a copy for restore; data-export is data for use — a backup restores the system, an export answers a question. data-anonymise is the skill that makes personal data safe to share; an export of personal data must be anonymised, and this skill names it rather than repeating its steps.

## Inputs

- The data-export template from core/templates/data-export.md.
- The named use: who needs the export and what they do with it.
- The requester and their right to the data: role, tenant scope, and the permission check.
- The fields, the filters, the format, and the maximum range.
- The delivery method and how long the file lives.

## Steps

1. Fill in the export spec from the template: purpose, requester, frequency, format, fields, filters, access control, delivery, storage, and failure handling.
2. Confirm the requester's right to the data before anything is read: the role, the tenant scope, and the permission check that enforces it. A tenant sees only its own rows; an admin export is a separate, logged action.
3. List the fields in a table: source column, format, and notes. List the fields deliberately excluded — password hashes, tokens, internal notes — and why each one is excluded.
4. Set the filters and refuse an unfiltered export: a default range such as the last 30 days, a maximum range such as 90 days, and a row limit that splits large exports into numbered parts.
5. Handle personal data before the file is built: mask what the use does not need — a phone to its last digits, a national id to its last four — and send the export through data-anonymise where the use requires full anonymisation.
6. Generate the file with a generated name — prefix and date, never typed by hand — in UTF-8, with the agreed delimiter and header row. Count the rows as they are written.
7. Deliver by signed link with an expiry, and delete the file after the agreed days. Log the export: who, when, which filters, how many rows.
8. If the export fails midway, deliver no partial file: tell the requester and let them retry. If it is empty, deliver a file with headers only, plus a note — never an error.

## Outputs

- A completed export spec: format, fields, filters, access control, delivery, and failure handling.
- The exported file, named by rule, with its row count.
- The personal-data handling applied, stated in the spec.
- The export log entry: who, when, filters, rows.
- The delivery link with its expiry, and the deletion date.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The requester asked for everything, give them the whole table | A whole-table export is a breach waiting for a forwarded email — the filter is the permission, not a courtesy |
| Masking can wait until someone complains | Personal data in a file cannot be un-sent; the handling happens before the file exists or not at all |
| The file is small, a manual dump from the console is fine | A console dump has no spec, no log, no expiry, and no proof of what left — the next audit finds it, not the requester |
| Logging the export is bureaucracy | An unlogged export is an export nobody can account for when the data turns up somewhere it should not be |

## Red flags

- An export ran with no filter — the whole table left.
- The requester's right to the data was never checked.
- Personal data left unmasked where the use did not need it.
- A field that should have been excluded — a hash, a token — is in the file.
- The export was never logged, or the file has no expiry and no deletion date.
- A failed export delivered a partial file.

## Golden run

- **Input:** finance needs the March 2026 repayment report from a lending app — repayments with borrower name, loan number, amount, and paid date, for 1–31 March 2026, as a CSV for the monthly close.
- **Expected output:** an export spec with the field table and the 31-day filter, a file `repayments_2026-03-31.csv` with 8,412 rows, borrower phones masked to the last 4 digits, a signed link valid 72 hours, and a log entry naming the requester, the filter, and the row count.
- **Pass criteria:** every row falls inside 1–31 March 2026, the count reconciles with the repayments table for that range, no password hash or token is in the file, the export is logged, and the file is deleted after 7 days.
- **Cost:** low — one export specified, built, and delivered, local only, no external calls.
- **Context:** ~1560 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The export spec names the use, the requester, and the format.
- [ ] The requester's right to the data was checked, with tenant scope enforced.
- [ ] Every field is listed, and excluded fields are listed with their reason.
- [ ] The export has a filter and a maximum range; an unfiltered export was refused.
- [ ] Personal data was masked or anonymised before the file was built.
- [ ] The file is named by rule, its rows counted, and its delivery link expires.
- [ ] The export is logged: who, when, filters, rows.
- [ ] A failed export delivers no partial file, and an empty one delivers headers only.
