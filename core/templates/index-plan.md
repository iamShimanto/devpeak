<!--
When to use: when one feature needs indexes planned — the queries they serve, the columns, and what each one costs.
When not to use: do not use it to index every column "just in case", and do not plan indexes for a feature with no measured slow query.
-->

# Index plan: <Feature name>

This plan lists the indexes <feature> needs, the query each one serves, and what each one costs.

## Feature and queries

- Feature: <name> — <one line on what it does>.
- The queries that must stay fast: <list them, e.g. list by owner newest-first, lookup by slug, count by status>.
- Measured on: <dataset size and environment, e.g. 500k rows on staging>.

## Indexes

| # | Index | Serves | Type |
| - | ----- | ------ | ---- |
| 1 | `<table>(<column>)` | <Query: e.g. `SELECT … WHERE <column> = ?`> | <btree / unique / partial> |
| 2 | `<table>(<column>, <column>)` | <Query: e.g. filtered list ordered by `<column>`> | <btree> |
| 3 | `<table>(<column>) WHERE <condition>` | <Query: e.g. only active rows> | <partial> |

## Why each index exists

- Index 1: <the query plan without it, and the rows it had to scan>.
- Index 2: <why a single-column index was not enough — the second column covers the sort or the filter>.
- Index 3: <why a partial index fits — most rows are excluded by the condition, so the index stays small>.

## Cost of each index

- Write cost: <each index slows inserts/updates on `<table>` by roughly `<x>`; total index count on the table is now `<n>`>.
- Size: <measured or estimated size, e.g. ~<n> MB at <n> rows>.
- Maintenance: <e.g. reindex schedule, or "none — autovacuum handles it">.

## Indexes deliberately not added

- `<table>(<column>)` — <why not: the query is rare / the table is tiny / a sequential scan is faster>.
- `<table>(<column>)` — <why not: covered by index 2 already>.

## Verification

- Run `EXPLAIN ANALYZE` on each query before and after; paste the timings in the query plan for this feature.
- Pass bar: <e.g. p95 under 50ms at <n> rows>.
- Review date: <when to re-check, e.g. when the table passes <n> rows>.
