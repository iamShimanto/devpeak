---
name: index-audit
description: Audit the indexes on one database against the real queries — missing, unused, and duplicate; use it when a table grows slow, write costs climb, or before a big release.
invoked-by: both
cost: low
---

## Purpose

Indexes are easy to add and hard to notice: one per hot query at design time, one per slow query at fix time, and after a year a table carries nine indexes, two of which nothing reads, one of which duplicates another, and the query that is actually slow has none. Index-audit reads the real evidence — which queries run, which indexes they use, which indexes nothing has touched — and returns a plan: what to add, what to drop, and what to leave alone.

The audit judges indexes against the queries that really run, not the queries anyone imagined. An index with no query behind it is a write tax, not a safety net; a query with no index behind it is a scan waiting to happen. Every recommendation names the query and the measurement behind it.

The neighbours draw the boundary of this skill. query-optimise fixes one measured slow query, adding an index where that query needs one; index-audit reviews every index on the database against every real query. schema-design chooses the initial indexes when the model is drawn; index-audit reviews them later, against the queries the system actually runs. data-partition changes which indexes are needed — a partitioned table indexes differently — so the audit hands its findings to that skill when partitioning is on the table.

## Inputs

- The index-plan template from core/templates/index-plan.md.
- The database to audit, and the tables in scope.
- The real query workload: the queries that run, how often, and how slow each one is.
- Index usage statistics: which indexes are scanned, and which have never been used.
- The pass bar for the queries that must stay fast.

## Steps

1. List the tables in scope and every index on them: name, columns, type, size, and how many times it has been scanned since the statistics were last reset.
2. Collect the real query workload: the slow queries from the logs, the frequent queries from the statistics, and the queries the pass bar covers. Guessed queries do not count.
3. For each query, run EXPLAIN ANALYZE and note what it uses: an index scan, a sequential scan, a sort with no index behind it. A query that scans is a candidate for an index; a query that already uses one is not.
4. Name the missing indexes: one per query that scans, with the columns the plan points at, and the measured time the index must beat. Write the why for each one — the plan without it, and the rows it had to scan.
5. Name the unused indexes: scanned zero times over a full workload cycle, or serving a query that no longer runs. Check before dropping: an index used by a monthly report looks unused in a weekly window.
6. Name the duplicates: two indexes on the same leading columns, or one index whose columns are a prefix of another's. Keep the one that serves more queries; drop the rest.
7. Write the index plan from the template: each index, the query it serves, its type, its write cost, its size, and the indexes deliberately not added, with the reason for each.
8. Apply the changes on a copy first where the table is large: add the missing indexes, drop the unused and duplicate ones, and re-run the workload's EXPLAIN ANALYZE before and after. Record the timings.
9. Set the review date: when the table passes its next size milestone, the audit runs again — indexes age as the workload changes.

## Outputs

- An index plan: indexes to add, to drop, and to keep, each with its query.
- The usage evidence: scan counts per index, and the queries behind them.
- Before-and-after EXPLAIN ANALYZE timings for the affected queries.
- The indexes deliberately not added, with the reason for each.
- A review date for the next audit.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The table is small, index it all just in case | A small table grows, and every index added "just in case" becomes a write tax the table carries forever |
| An index nobody uses is harmless to keep | An unused index still slows every insert and update, and still costs space and maintenance |
| The workload this week is the workload | A monthly report's index looks unused in a weekly window — dropping it breaks the month-end |
| Dropping an index is risky, leave it | Leaving a duplicate is the risk: two indexes on the same columns double the write cost for no read gain |

## Red flags

- An index exists with no query named to justify it.
- An index has zero scans and nobody checked the monthly workload before dropping or keeping it.
- Two indexes cover the same leading columns.
- A slow query scans a large table and the audit proposed no index for it.
- The audit judged indexes against imagined queries instead of the real workload.
- Changes were applied to the live database without a before-and-after measurement.

## Golden run

- **Input:** the loans table of a lending app — 480,000 rows, 9 indexes — with the real workload: the overdue list, the per-borrower list, and the month-end status count.
- **Expected output:** an index plan naming 1 missing index on (status, due_date) for the overdue list, 2 unused indexes (on middle_name and on a retired legacy_code), 1 duplicate (loans(borrower_id) duplicated by loans(borrower_id, created_at)), the before-and-after timings, and a review date at 1,000,000 rows.
- **Pass criteria:** every recommendation names its query and its scan-count evidence, the overdue list drops under its 100 ms pass bar, the monthly report's index is kept, and the dropped indexes are proven unused over a full workload cycle.
- **Cost:** low — one audit, one plan, local only, no external calls.
- **Context:** ~1604 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Every index in scope is listed with its scan count and size.
- [ ] The workload is the real queries, not imagined ones.
- [ ] Every missing index names the query it serves and the plan that proves it.
- [ ] Every unused index was checked against the full workload cycle before dropping.
- [ ] Every duplicate is named, and the kept index serves more queries.
- [ ] Before-and-after timings are recorded for the affected queries.
- [ ] Indexes deliberately not added are listed with their reason.
- [ ] A review date is set for the next audit.
