<!--
When to use: when a spec needs a data model before any table is created — one feature, one schema change.
When not to use: do not use it for a trivial column add that fits in a migration note, and do not design two unrelated features in one doc.
-->

# Schema design: <Feature name>

This document designs the schema for <feature>, the data it owns, and the rules that keep it consistent.

## Goal

- <One sentence: what the feature stores and why.>
- Linked spec: <link to the spec or brief>
- Owner: <data-lead or database-engineer>

## Entities

| Entity | Purpose | Key fields |
| ------ | ------- | ---------- |
| `<table_name>` | <What it represents> | `<id>`, `<field>`, `<field>` |
| `<table_name>` | <What it represents> | `<id>`, `<field>`, `<field>` |

## Fields

- `<table>.<field>` — <type>, <nullable / not null>, <meaning and format, e.g. ISO 8601 timestamp>.
- `<table>.<field>` — <type>, <default `<value>`>, <meaning>.
- Every timestamp is stored in UTC; the display layer converts to the user's timezone.

## Relations

- `<table_a>` has many `<table_b>` via `<foreign key>` — <delete rule: cascade / restrict / set null>.
- `<table_a>` belongs to `<table_b>` — <why the link exists, and whether it is optional>.
- No relation is added without a named query that needs it.

## Indexes

- `<table>(<column>)` — serves <the query that reads it, e.g. list by owner, newest first>.
- `<table>(<column>, <column>)` — serves <the filtered query it covers>.
- Indexes live in the index plan for this feature; do not add one here without a query.

## Constraints

- <Unique constraint on `<table>(<columns>)` — what duplicate it prevents.>
- <Check constraint: `<condition>` — what invalid value it blocks.>
- <Enum values for `<field>`: `<value>`, `<value>` — new values need a migration, never a code-only change.>

## What not to store

- <Never store: e.g. secrets, tokens, raw passwords, card numbers.>
- <Derived values are computed at read time, not stored — unless the index plan proves a stored column is needed.>
- <Personal data beyond <the fields the spec names> is out of scope for this schema.>

## Migration notes

- Migration file: <path, e.g. `prisma/migrations/<date>_<name>/migration.sql`>
- Rollback note: <how to undo it, or why it is forward-only>.
- Test on a copy of production data before it runs anywhere real.
