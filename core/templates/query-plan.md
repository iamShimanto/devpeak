<!--
When to use: when one query is slow and needs a fix — record the query, the plan, the fix, and the proof it worked.
When not to use: do not use it for a query that is slow only because the test data is huge, and never optimise a query nobody runs.
-->

# Query plan: <Query name>

This document plans the fix for one slow query: what it does, why it is slow, what changed, and the before/after timings.

## The query

```sql
-- TODO: paste the exact query, with its parameters.
<SELECT … FROM <table> WHERE <condition> ORDER BY <column> LIMIT <n>>
```

- Called from: <route, job, or page>.
- How often: <e.g. every list page load, ~<n> times a day>.
- Rows in `<table>`: <n>, growing by about <n> a day.

## The plan (before)

```text
-- TODO: paste EXPLAIN ANALYZE output, or a summary of it.
<Seq Scan on <table> — <n> rows filtered, <n> ms>
```

- What is slow: <e.g. sequential scan over <n> rows, sort on disk, nested loop over a join>.
- Why: <e.g. no index on the filter column; the sort column is not in any index>.

## The fix

- <Change 1: e.g. add index `<table>(<column>, <column>)` — see the index plan for this feature.>
- <Change 2: e.g. rewrite the query to <what changed, and why it is equivalent>.>
- <Change 3: e.g. paginate with a cursor instead of OFFSET — only if the rewrite needs it.>
- What was considered and rejected: <e.g. denormalising `<column>` — not worth the write cost yet>.

## The plan (after)

```text
-- TODO: paste EXPLAIN ANALYZE output after the fix.
<Index Scan using <index> — <n> ms>
```

## Before / after timings

| Metric | Before | After |
| ------ | ------ | ----- |
| p50 | <n> ms | <n> ms |
| p95 | <n> ms | <n> ms |
| Rows scanned | <n> | <n> |

- Measured on: <environment, dataset size, date>.
- Pass bar: <e.g. p95 under 50ms> — verdict: <pass / fail>.

## Follow-up

- <Anything left: e.g. re-check when the table passes <n> rows; a second query that shares the same index.>
- Owner: <name>, review date: <date>.
