<!--
When to use: when one entity needs soft deletes specified — the flag, the queries that must respect it, and the purge rule.
When not to use: do not use it for data that must be gone immediately (use a hard delete), and never soft-delete a row the law says must be erased.
-->

# Soft-delete spec: <Entity name>

This spec defines soft deletes for `<entity>`: how a row is marked deleted, which queries must respect the flag, and when the row is finally purged.

## Entity

- Table: `<table>` — primary key `<id>`.
- Why soft delete: <e.g. the user needs an undo window; related records must keep working>.
- What a hard delete would break: <e.g. invoices referencing the row, audit history>.

## The flag

- Column: `deleted_at` — `TIMESTAMP NULL`, UTC; `NULL` means alive.
- Set by: <the service method or route that deletes, e.g. `DELETE /<resource>/:id`>.
- A deleted row keeps its data intact until purge — nothing is blanked at delete time.
- Undelete: <allowed / not allowed> — <how, e.g. `POST /<resource>/:id/restore`, who may do it>.

## Queries that must respect it

- Every read query on `<table>` adds `WHERE deleted_at IS NULL` unless it explicitly needs deleted rows.
- The queries to check: <list them — list view, search, counts, relations loaded from `<table>`>.
- The repository enforces this by default: <e.g. a base query or scope that filters deleted rows; bypassing it needs a named method like `withDeleted()`>.
- Unique constraints: <e.g. `email` stays unique across deleted rows, or deleted rows release the value — say which, and why>.
- Foreign keys: <related rows keep pointing at the soft-deleted row; they are <not cascade-deleted / hidden with it>>.

## What the user sees

- After delete: <e.g. the item disappears from lists and search immediately>.
- Undo window: <e.g. 30 days — the item can be restored from <where, e.g. the trash view>>.
- Related data: <e.g. the item's children are <hidden / kept visible / deleted with it>>.

## Purge rule

- Rows older than <e.g. 30 days> past `deleted_at` are hard-deleted by <the nightly job>.
- Purge is logged: <how many rows, from which table, when>.
- Before purge, check: <e.g. no open invoice references the row; the audit log already recorded the delete>.
- Purged rows cannot be restored — the purge job runs only after the undo window closes.

## Verification

- Tests: <delete hides the row from list/search/count; restore brings it back; purge removes it permanently>.
- Review: <when to re-check, e.g. when a new query reads `<table>`>.
