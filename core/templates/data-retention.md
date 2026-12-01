<!--
When to use: when one dataset needs a retention policy — how long each kind of data lives, and how it is deleted.
When not to use: do not use it as a substitute for a legal or compliance review, and never set a retention period nobody has agreed to.
-->

# Data retention policy: <Dataset name>

This policy says how long each kind of data in <dataset> lives, how it is deleted, and who approves an exception.

## Scope

- Dataset: <e.g. the `<project>` production database, tables `<table>`, `<table>`>.
- Owner: <name or role>.
- Legal basis: <e.g. the contract, regulation, or internal rule that sets the longest period>.
- This policy covers <dataset> only — other datasets have their own policy.

## Retention periods

| Data kind | Lives for | Reason |
| --------- | --------- | ------ |
| <e.g. user accounts> | <e.g. until deletion is requested> | <e.g. the account is the product> |
| <e.g. activity logs> | <e.g. 90 days> | <e.g. debugging and abuse investigation> |
| <e.g. invoices> | <e.g. 7 years> | <e.g. tax law> |
| <e.g. session tokens> | <e.g. 30 days after expiry> | <e.g. no use after expiry> |
| <e.g. deleted content> | <e.g. 30 days in soft-delete, then purged> | <e.g. undo window, then gone> |

- The longest period here is the ceiling: nothing in this dataset lives longer than <e.g. 7 years>.

## How deletion works

- Method: <e.g. a nightly job deletes rows older than the period; hard delete, not a flag>.
- Deletion is logged: <what was deleted, how many rows, when — without the deleted content itself>.
- Backups: <deleted data survives in backups until the backup retention expires — say so plainly>.
- Derived data: <e.g. aggregates and search indexes are rebuilt or purged with the source rows>.

## Exceptions

- A legal hold pauses deletion for: <the data named in the hold> — holds are recorded with <who ordered it, why, until when>.
- An exception needs approval from: <role> — recorded here, not in chat.
- Current holds: <none / list them>.

## User requests

- A deletion request is handled within: <e.g. 30 days>.
- The request covers: <this dataset plus <the other places the same data lives>>.
- Confirmation: <the user is told what was deleted and what survives in backups until when>.

## Review

- This policy is reviewed: <e.g. every 6 months, next review <date>>.
- Last review: <date> — changes: <what changed, or "none">.
