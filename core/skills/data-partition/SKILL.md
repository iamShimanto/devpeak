---
name: data-partition
description: Partition one large table — the partition key, the boundary rule, query pruning, and the migration that splits it on PostgreSQL; use it when one table outgrows a single layout and its queries only ever touch part of it.
invoked-by: both
cost: low
---

## Purpose

A table with tens of millions of rows is a table where every query pays for the rows it will never read — unless the table is partitioned, and each query touches only the partitions it needs. This skill partitions exactly one large table in one run: the partition key, the boundary rule, the pruning the queries get, and the migration that splits the table without losing a row.

The key decision is the partition key, and it follows the queries, not the data's shape. A loans table queried by month partitions by month; a table queried by tenant partitions by tenant. A key the queries never filter on is a key that prunes nothing, and partitioning on it is work that buys nothing. The migration itself is the risky part — it moves real rows — so it runs on a copy first, in batches, with a row-count proof at the end.

The neighbours draw the boundary of this skill. index-audit decides which indexes should exist; partitioning changes which indexes are needed, because a local index per partition is not the same as one global index. schema-design chooses the shape of the tables; partitioning changes the physical layout, and the logical shape the application sees stays the same. query-optimise rewrites the query; partitioning prunes the rows before the query ever sees them, and the two are different fixes for the same slow read.

## Inputs

- The table, its row count, its growth per day, and the queries that read it.
- The candidate partition key and the boundary rule — by range, by list, or by hash.
- The migration template from core/templates/migration.md.
- A copy of the data to test the split on.

## Steps

1. Confirm the table needs partitioning: it is large, it grows, and its queries filter on a key that splits it cleanly. A table that is merely big, but whose queries scan it whole, gains nothing from partitions — say so and stop.
2. Choose the partition key from the queries: the column the hot queries filter on — `created_at` by month for time-range reads, `tenant_id` by list for tenant reads. A key the queries never filter on prunes nothing; pick the key the queries already use.
3. Choose the boundary rule: range by month or quarter, list by tenant, hash when no range or list fits. Write the boundaries down — which partition holds which values — and the rule for creating the next partition before the current one fills.
4. Check the indexes: each partition needs its own local indexes, and a global unique constraint that does not include the partition key cannot be enforced — name every constraint that must change, and every query whose index plan changes with it.
5. Write the migration from the template: create the partitioned table, move the rows in batches, and prove the count — rows before equals rows after, per partition. A migration that moves rows without a count proof is a migration that may have lost some.
6. Test the split on a copy: run the migration, check the row counts, run the hot queries with `EXPLAIN ANALYZE`, and confirm each one prunes to the partitions it needs — the plan must show partition pruning, not a scan of all of them.
7. Check the application still works against the split copy: the feature's tests pass, and any query that filters without the partition key is named, with its cost accepted in writing. A query that cannot prune will scan every partition, and that cost must be a decision, not a surprise.
8. Hand the migration to code-review with the boundary rule, the count proof, and the pruning evidence attached. Do not run it on real data until the review verdict is in.

## Outputs

- The partition design: key, boundary rule, and the rule for creating the next partition.
- The index and constraint changes the split forces.
- The migration, with its row-count proof.
- Pruning evidence: `EXPLAIN ANALYZE` showing hot queries touching only their partitions.
- A handoff to code-review, with the design and the proof attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Partition by id, it is the simplest key | Queries never filter by id ranges, so nothing is pruned — the key follows the queries, not what is simple |
| The row count can be checked by eye after the split | A split that loses 0.1% of 40 million rows loses 40,000 rows — the count proof is the only check that catches it |
| Pruning can be assumed, the key is right | A plan that scans every partition proves the key is wrong or the query is wrong — the evidence is the plan, not the assumption |
| The table is big, partitioning is obviously right | A table whose queries scan it whole gains nothing from partitions — size alone is not the reason |

## Red flags

- The partition key is a column no hot query filters on.
- The boundary rule has no plan for the next partition.
- A global unique constraint that excludes the partition key was left in place.
- The migration has no row-count proof, per partition.
- A hot query's plan scans all partitions instead of pruning.
- The migration's first test run was on the real table.

## Golden run

- **Input:** the `payments` table holds 38 million rows, growing by 120,000 a day, and the hot queries filter by `paid_at` month; the table is range-partitioned by month on `paid_at`.
- **Expected output:** a partition design with monthly boundaries and a rule creating next month's partition on the 25th, a migration moving all 38 million rows in batches with a per-partition count proof, and plans showing the monthly report query pruning to one partition.
- **Pass criteria:** rows before equal rows after, per partition; the monthly report prunes to one partition in `EXPLAIN ANALYZE`; the feature's tests pass against the split copy; the next-partition rule is written down.
- **Cost:** low — one design and one tested migration, local only, no external calls.
- **Context:** ~1678 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] Partitioning was justified by the queries, not by size alone.
- [ ] The partition key is a column the hot queries filter on.
- [ ] The boundary rule and the next-partition rule are written down.
- [ ] Every index and constraint change the split forces is named.
- [ ] The migration moves rows in batches with a per-partition count proof.
- [ ] Hot queries prune to their partitions in `EXPLAIN ANALYZE`.
- [ ] The feature's tests pass against the split copy.
- [ ] The migration was reviewed before running on real data.
