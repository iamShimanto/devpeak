---
name: schema-review
description: Review one proposed schema change before it is applied — correctness, backwards compatibility, data migration need, and index impact on PostgreSQL; use it when a schema design or migration is proposed and before it runs.
invoked-by: both
cost: low
---

## Purpose

A schema change that was never reviewed is a schema change that breaks the running system in production, where the fix costs data. This skill reviews exactly one proposed change in one run — one table, one column, one index, or one coherent group — and returns a verdict: approve, approve with changes, or reject, with the reason written down. It judges the change; it does not write it and it does not apply it.

The review covers four questions, in order. Is the change correct — do the types, constraints, and relations say what the feature means? Is it backwards compatible — will the old code keep working against the new schema until the deploy finishes? Does it need a data migration — and if so, is that migration safe on the live table size? And what does it do to the indexes — does it add a needed one, or a write tax nobody asked for?

The neighbours draw the boundary of this skill. schema-design proposes the change; schema-review judges it, and a design that has not been reviewed is not ready to build. migration applies the change; review judges it before the migration is written, and never re-runs the migration's own steps. index-audit checks the indexes that already exist in production; review checks the index impact of a change that does not exist yet.

## Inputs

- The proposed schema change, written down as a design (schema-design-doc.md) or a draft migration — one change, not a bundle.
- The current schema and the size of the affected tables, in rows.
- The code that reads and writes the affected tables, and whether old and new code run side by side during deploy.
- The project's data rules and the migration template from core/templates/migration.md.

## Steps

1. Read the proposal and state the one change it makes, in one sentence. If it is two changes, send it back to be split — a bundled review cannot give a clean verdict on either half.
2. Check correctness: every new field has a type that fits its values, a required-or-optional mark, and a validation rule; every new relation names its direction and delete behaviour; every constraint prevents a real invalid value. A field whose type cannot hold its values, or a relation with no delete rule, is a reject.
3. Check backwards compatibility: will the old code still run against the new schema? A new NOT NULL column without a default breaks old inserts; a renamed column breaks old reads; a dropped column breaks everything that still selects it. If the deploy runs old and new code together, the change must be compatible with both — add first, remove later, never in one step.
4. Check the data migration need: does the change move, rewrite, or backfill data? Estimate the cost on the live row count — a backfill over 2 million rows is a different job from one over 200. The migration must run on a copy first, and a backfill that locks the table for the whole run is a reject until it is batched.
5. Check the index impact: does the change add an index, and does a named query need it? Does it drop an index a live query still uses? Does a new column need an index for the hot read, or is it a write tax with no query behind it? An index without a query is a reject; a dropped index with a live query is a reject.
6. Check the rollback: can this change be undone, and what data would the undo lose? A change with no rollback note, or one whose rollback destroys data nobody warned about, is not approvable.
7. Write the verdict: APPROVED, APPROVED WITH CHANGES (list each change), or REJECTED (list each reason). A verdict with no reasons is not a review. Hand it to the data lead with the proposal attached, and do not let the migration be written until an APPROVED verdict exists.

## Outputs

- A written verdict for the one proposed change: APPROVED, APPROVED WITH CHANGES, or REJECTED.
- The four checks, each with its finding: correctness, backwards compatibility, data migration need, index impact.
- The rollback assessment: how the change is undone and what data that loses.
- A handoff to the data lead, with the proposal attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The change is small, it does not need a review | Small changes break large tables — a missing default on a NOT NULL column locks the deploy, not the review |
| Review it after the migration runs, it is faster | A review after the run is a post-mortem; the data is already changed and the rollback is already expensive |
| Old code does not matter, the deploy is instant | Deploys run old and new code side by side; a change the old code cannot read breaks the service mid-deploy |
| The index can be added now and justified later | An index without a query is a write tax from the first write; justification after the fact never removes the cost already paid |

## Red flags

- The proposal bundles two or more unrelated changes in one review.
- A new NOT NULL column has no default and no backfill plan.
- A column is renamed or dropped in the same step that adds its replacement.
- The data migration was never estimated against the live row count.
- An index is added with no query named, or dropped while a live query still uses it.
- There is no rollback note, or the rollback silently loses data.

## Golden run

- **Input:** a proposed change adds a `status` column to the `loans` table (1.4 million rows) as NOT NULL with default `active`, plus an index on `loans(borrower_id, status)`; the old code inserts loans without a status for one more deploy.
- **Expected output:** a verdict of APPROVED WITH CHANGES — the default makes old inserts safe, but the backfill must be batched in 10,000-row chunks and the index must name the list-by-borrower query it serves.
- **Pass criteria:** correctness, backwards compatibility, data migration need, and index impact are each checked and written down; the verdict names its reasons; the batched backfill and the rollback note are both required before approval.
- **Cost:** low — one written review, no code, no migration run.
- **Context:** ~1757 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] The proposal was stated as exactly one change before review began.
- [ ] Correctness was checked: types, required marks, relations, and constraints.
- [ ] Backwards compatibility was checked against the old code running side by side.
- [ ] The data migration need was checked against the live row count.
- [ ] The index impact was checked: every added index names a query, every dropped index names its last user.
- [ ] The rollback was assessed, including what data it loses.
- [ ] The verdict (APPROVED, APPROVED WITH CHANGES, or REJECTED) names its reasons.
- [ ] No migration was written from the proposal until an APPROVED verdict existed.
