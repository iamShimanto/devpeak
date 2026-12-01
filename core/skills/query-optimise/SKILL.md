---
name: query-optimise
description: Make one slow query fast with evidence — measure first, fix, then measure again; use it when a query is slow in production or a page, report, or job waits on it.
invoked-by: both
cost: low
---

## Purpose

A slow query is usually fixed by guessing: an index is added, a join is rearranged, and nobody knows whether it helped, because nobody measured before. Query-optimise works the other way round: measure the query first, read what the plan actually says, change one thing, and measure again on the same data. The before-and-after numbers are the deliverable — a fix without them is a guess with a commit attached.

The fix works with the schema as it is. Rewriting the query comes before adding an index, because a query that asks for less, filters earlier, or stops scanning is faster on any schema. An index is added only when the rewrite cannot close the gap, and only for the query that was measured.

The neighbours draw the boundary of this skill. query-plan reads the EXPLAIN; query-optimise fixes what the plan finds — the plan is the diagnosis, this skill is the treatment. index-audit finds missing and wasteful indexes across a database; query-optimise adds or uses an index for one measured query. schema-design shapes the query by shaping the model; query-optimise works with the schema as it is, and hands back to schema-design only when the model itself is the problem.

## Inputs

- The one slow query, with the page, report, or job that waits on it.
- The baseline: its measured time, on which data, at which row count.
- The EXPLAIN ANALYZE output for the query on representative data.
- The table sizes and the indexes that already exist on the tables it touches.
- The pass bar: the time the query must reach, and at what row count.

## Steps

1. Reproduce the slowness on representative data — production-sized, not ten rows — and record the baseline: wall time, rows scanned, rows returned, from EXPLAIN ANALYZE.
2. Read the plan, not the query: find the step that costs the time — a sequential scan over a large table, a sort with no index behind it, a nested loop over a growing set, a filter applied after the join.
3. Rewrite the query first: select only the columns the caller needs, filter before joining, avoid wrapping an indexed column in a function, replace a per-row subquery with one join, and page with a keyset instead of a large OFFSET.
4. Change one thing at a time, and re-measure after each change on the same data. If a change does not help, revert it — a change kept out of hope is a change nobody can explain later.
5. Add an index only when the rewrite cannot close the gap: one index, for this query, named after it, and re-measure. Check that the index is actually used by the new plan.
6. Check the cost of the fix elsewhere: the new index slows writes on its table, and the rewrite must not make a neighbouring query slower. Measure the write path if the table is hot.
7. Write the before-and-after down: baseline time and rows scanned, the change made, the new time and rows scanned, and the plan diff. A fix with no numbers is not a fix.
8. Guard the gain: add a regression check — a test asserting the time at a known row count, or a slow-query alert at the pass bar — so the query cannot silently go slow again.

## Outputs

- The baseline measurement: time, rows scanned, rows returned, and the plan.
- The change made, with the reason the plan pointed at it.
- The after measurement on the same data, with the plan diff.
- The write-cost check for any index added.
- A regression guard: a test or an alert at the pass bar.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The query is slow, just add an index | An index on the wrong columns is a write tax that fixes nothing — the plan says which columns, the guess does not |
| Measure on ten rows, it is faster to test | Ten rows scan in microseconds either way; the slowness only exists at real size, so the measurement must too |
| Rewrite and index in one go, it saves a round | Two changes at once cannot say which one helped, and the useless one stays forever |
| It is fast now, no need to write the numbers down | Fast now with no numbers is a claim nobody can check when it goes slow again next month |

## Red flags

- No baseline measurement exists — the fix started from a feeling.
- The plan was never read; the fix was guessed from the query text.
- Two or more changes were made at once, so the effective one is unknown.
- An index was added that the new plan does not use.
- The after measurement ran on different data or a different row count.
- No regression guard keeps the query fast after this run.

## Golden run

- **Input:** the overdue-loans list on a lending app takes 4.2 seconds: `SELECT id, borrower_id, amount, due_date FROM loans WHERE status = 'overdue' AND due_date < CURRENT_DATE ORDER BY due_date` over 480,000 loans, returning 312 rows.
- **Expected output:** a baseline plan showing a sequential scan of 480,000 rows in 4,200 ms, a rewrite that selects only the needed columns, an index on (status, due_date), and an after plan showing an index scan of 312 rows in 38 ms, with the write-cost check and a regression test.
- **Pass criteria:** the baseline and after measurements use the same 480,000 rows, the after time is under the 100 ms pass bar, the plan shows the index is used, and the regression test fails if the query goes over 100 ms again.
- **Cost:** low — one query measured, rewritten, and re-measured, local only, no external calls.
- **Context:** ~1549 tokens to load the full skill; ~40 tokens descriptions-first.

## Done means

- [ ] The baseline was measured on representative data, with the plan recorded.
- [ ] The plan step that costs the time was named before any fix.
- [ ] The query was rewritten before any index was added.
- [ ] One change was made at a time, re-measured each time.
- [ ] The after measurement uses the same data and row count as the baseline.
- [ ] Any index added is used by the new plan, and its write cost was checked.
- [ ] The before-and-after numbers are written down with the plan diff.
- [ ] A regression guard keeps the query under its pass bar.
