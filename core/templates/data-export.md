<!--
When to use: when one export needs specifying — its format, fields, filters, and who may ask for it.
When not to use: do not use it for a one-off manual dump from the database console, and never export data a requester has no right to see.
-->

# Data export spec: <Export name>

This spec defines one data export: what it contains, in what format, who may request it, and how it is delivered.

## Purpose

- <One sentence: who needs this export and what they do with it.>
- Requested by: <role, e.g. support, finance, the user themselves>.
- Frequency: <one-off / daily / on demand>.

## Format

- File format: <CSV / JSON / XLSX / Parquet> — <why this format fits the consumer>.
- Encoding: UTF-8, header row: <yes / no>, delimiter: <, or ;>.
- File name: `<prefix>_<YYYY-MM-DD>.<ext>` — generated, never typed by hand.
- Size limit: <e.g. 100k rows per file; larger exports are split into numbered parts>.

## Fields

| Field | Source | Format / notes |
| ----- | ------ | -------------- |
| `<field>` | `<table>.<column>` | <e.g. ISO 8601, UTC> |
| `<field>` | `<table>.<column>` | <e.g. masked — last 4 digits only> |
| `<field>` | <derived: how> | <e.g. computed at export time> |

- Fields deliberately excluded: <e.g. password hashes, tokens, internal notes> — and why.

## Filters

- The requester may filter by: <e.g. date range, status, tenant>.
- Default filter: <e.g. last 30 days> — an unfiltered export is refused, never silently full-table.
- Maximum range: <e.g. 90 days per export>.

## Access control

- Who may request it: <role(s)> — enforced by <the permission check>.
- Tenant scope: <a tenant sees only its own rows; an admin export is a separate, logged action>.
- The export is logged: <who, when, which filters, how many rows>.

## Delivery and storage

- Delivered via: <e.g. signed download link, valid <n> hours>.
- Stored at: <e.g. object storage bucket, path pattern>.
- The file is deleted after: <e.g. 7 days> — the link then stops working.

## Failure handling

- If the export fails mid-way: <e.g. no partial file is delivered; the requester is told and may retry>.
- If the export is empty: <e.g. a file with headers only, plus a note — never an error>.
