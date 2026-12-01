---
name: soft-delete
description: Implement soft-delete for one table — the flag, the query rules that hide deleted rows, the restore path, and the real delete on PostgreSQL; use it when a feature needs an undo window instead of a permanent delete.
invoked-by: both
cost: low
---

## Purpose

A delete that cannot be undone is a delete that will one day be regretted — a slip, a wrong row, a customer who changes their mind an hour later. Soft-delete marks the row deleted instead of removing it: the row disappears from lists and search immediately, but it stays in the database for an undo window, and only the purge job really deletes it. This skill implements that pattern for exactly one table in one run.

The pattern has four parts, and all four must be built or the pattern is a lie. The flag — `deleted_at`, null means alive. The query rules — every read hides deleted rows by default, and only a named method may see them. The restore path — who may bring a row back, and how. And the real delete — the purge job, its window, and the checks that run before it. A soft-delete with no purge is a table that grows forever; a soft-delete with a leaky query is a delete that does not delete.

The neighbours draw the boundary of this skill. migration adds the column; soft-delete is the pattern that uses it, and the column without the query rules is just a column. data-retention decides when the row is really deleted; soft-delete keeps the row for the undo window, and retention sets the purge date. audit-log records the delete; soft-delete keeps the row, and the log proves who deleted it.

## Inputs

- The table and the reason it needs an undo window.
- The queries that read the table: list, search, counts, and relations.
- The soft-delete template from core/templates/soft-delete-spec.md.
- The purge rule from the data-retention policy.

## Steps

1. Add the flag: `deleted_at TIMESTAMP NULL`, UTC, null means alive. The delete operation sets it to the current time; it never blanks the row's data at delete time, and it never rewrites the row's other fields.
2. Decide the unique-constraint rule and write it down: does a deleted row keep its unique value, or release it? A deleted user's email that still blocks a new signup is a bug a customer will report; a released value that two live rows then share is a worse one. Pick one, with the reason.
3. Enforce the hiding rule in the repository's base query: every read adds `WHERE deleted_at IS NULL` by default, and seeing deleted rows needs a named method like `withDeleted()`. A rule enforced per query will be forgotten in the next query written; the base query cannot be forgotten.
4. List every query that reads the table — list view, search, counts, and relations loaded from it — and check each one against the base query. A count that still includes deleted rows will tell the dashboard a lie the list does not.
5. Decide what happens to related rows and write it down: they keep pointing at the soft-deleted row, and they are hidden with it or kept visible — say which, and why. A child row that still shows a deleted parent is a leak; a child silently deleted with it is a surprise.
6. Build the restore path: who may restore, how (`POST /<resource>/:id/restore`), and what the undo window is — 30 days is the usual start. A restore that nobody may call is not a restore path.
7. Build the purge rule from the data-retention policy: rows older than the window past `deleted_at` are hard-deleted by the nightly job, the purge is logged with how many rows and when, and before purging the job checks that no open invoice references the row and that the audit log already recorded the delete. Purged rows cannot be restored.
8. Test all three states: delete hides the row from list, search, and counts; restore brings it back; purge removes it permanently. Write the spec from the template and hand it to code-review.

## Outputs

- One soft-delete spec from the template: flag, query rules, restore path, purge rule.
- The unique-constraint decision, with its reason.
- The list of queries checked against the hiding rule.
- Tests proving delete hides, restore brings back, and purge removes permanently.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Add the flag and filter in each query as needed | The next query written will forget the filter, and deleted rows will leak into a list — the base query enforces it once |
| The purge can be added later, the flag is the feature | Without a purge the table grows forever and the "undo window" becomes permanent storage nobody chose |
| Deleted rows should release unique values automatically | A released value can be taken by a new row, and then the restore has nowhere to go — the rule is a decision, not a default |
| A count including deleted rows is close enough | A dashboard counting deleted rows tells the business a number the lists do not show — the lie is discovered by a customer, not by a test |

## Red flags

- The flag exists but reads do not filter on it by default.
- A query — list, search, count, or relation — still shows deleted rows.
- The unique-constraint rule for deleted rows is unstated.
- There is no restore path, or nobody is allowed to use it.
- There is no purge job, so deleted rows accumulate forever.
- The purge runs without checking open references or the audit log.

## Golden run

- **Input:** the `loans` table needs soft-delete with a 30-day undo window: loan `ln-8841` (borrower `b-1042`, ৳48,500 outstanding) is deleted by mistake, and a second loan for the same borrower must be created the same day.
- **Expected output:** a soft-delete spec for `loans`, `deleted_at` set on `ln-8841`, the loan hidden from list, search, and counts, the borrower's email rule decided, a restore that brings `ln-8841` back, and a purge job deleting rows 30 days past `deleted_at`.
- **Pass criteria:** delete hides the row from list, search, and counts; restore brings it back with its data intact; the unique-value rule is written down; purge removes it permanently only after the window closes and the audit check passes.
- **Cost:** low — one spec and three state tests, local only, no external calls.
- **Context:** ~1740 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] The `deleted_at` flag exists, null means alive, and delete sets only the flag.
- [ ] The base query hides deleted rows by default; only a named method sees them.
- [ ] Every list, search, count, and relation query was checked against the hiding rule.
- [ ] The unique-constraint rule for deleted rows is written down with its reason.
- [ ] Related rows have a stated rule: hidden with the parent or kept visible.
- [ ] The restore path exists, with who may use it and the undo window.
- [ ] The purge job deletes only after the window, logs the count, and checks references and the audit log first.
- [ ] Tests prove delete hides, restore brings back, and purge removes permanently.
