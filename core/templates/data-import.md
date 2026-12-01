<!--
When to use: when one import needs specifying — its source format, validation, error handling, and the dry run.
When not to use: do not use it for a one-off manual insert, and never import a file nobody has validated against this spec.
-->

# Data import spec: <Import name>

This spec defines one data import: where the data comes from, what valid looks like, what happens to bad rows, and how it is proven safe first.

## Purpose

- <One sentence: what is being imported, from where, and why.>
- Source: <e.g. a CSV from `<partner>`, an export from `<system>`>.
- Frequency: <one-off / weekly / on demand>.
- Owner: <name or role>.

## Source format

- File format: <CSV / JSON / XLSX> — encoding UTF-8, header row required.
- Columns: <list them in order, with the expected type of each>.
- File size limit: <e.g. 10 MB / 100k rows> — larger files are split before import.
- A sample file lives at: <path to the example file in the repo>.

## Validation

| Rule | Check | On failure |
| ---- | ----- | ---------- |
| <e.g. required fields> | <`email` is present and well-formed> | <row rejected, error recorded> |
| <e.g. references> | <`tenant_id` exists in `<table>`> | <row rejected, error recorded> |
| <e.g. ranges> | <`amount` is a positive number> | <row rejected, error recorded> |
| <e.g. duplicates> | <`external_id` not already imported> | <row skipped as duplicate, counted> |

- Validation runs on the whole file before any row is written.

## Error handling

- Bad rows are collected into an error report: <row number, field, reason> — the report is returned to the requester.
- The import is all-or-nothing by default: <if more than <n>% of rows fail, nothing is written>.
- Partial imports are allowed only when: <the condition, or "never">.
- Every imported row records its source: <`import_id`, `source_file`, `imported_at`>.

## Dry run

- Every import runs as a dry run first: validation + counts, zero writes.
- Dry-run report shows: rows total, rows valid, rows rejected (with reasons), rows that would be created vs updated.
- The requester approves the dry-run report before the real import runs.

## Execution

- Run by: <role or job name> — command: `<command>`.
- Progress is visible: <e.g. rows processed / total, updated every <n> rows>.
- The import is idempotent: re-running the same file <creates no duplicates — matched on `<key>`>.
- After the import: <verification step, e.g. row counts compared against the dry run>.

## Rollback

- If the import is wrong: <how to undo it, e.g. delete rows with this `import_id`> — and who may do it.
