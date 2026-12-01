---
name: snapshot-test
description: Catch output-shape drift by snapshotting serialised output — DOM, API responses, and rendered text — and failing when the shape changes without review; use it when a change must be proven not to have silently reshaped an output.
invoked-by: model
cost: low
---

## Purpose

Most regressions do not break a feature, they reshape it: a field disappears from an API response, a list renders in a different order, a loan summary gains a line nobody ordered, a date changes format. Behaviour tests pass through all of it, because the behaviour still works — the shape is what changed, and nobody asserted the shape. A snapshot test records the serialised output once — the DOM, the JSON, the rendered text — and fails the next time that output differs by even one character, forcing the change to be looked at.

A snapshot failure is a review, not a verdict. Some diffs are intended — a new field, a renamed label — and the snapshot is updated with the reason, after a human reads the diff. Some are accidents — a field dropped by a refactor, a sort order flipped — and the code is fixed. What must never happen is the snapshot updated blindly: `update-snapshot` run to make CI green without reading the diff is the same as deleting the test.

The neighbours draw the boundary of this skill. visual-regression compares rendered pixels; this skill compares serialised output as text — a spacing change with no DOM change fails there and passes here, and a DOM change with no visual effect fails here and passes there, so the two catch different halves of a UI change. unit-test asserts behaviour — what a module does with an input — while this skill asserts shape — what the output looks like when it comes back; a unit test proves the interest is calculated right, a snapshot proves the loan object still carries the same fields in the same order.

## Inputs

- The output to snapshot: a component's rendered DOM, an API response body, or rendered text.
- The snapshot files, stored beside the tests that own them.
- The update rule: snapshots change only after a human reads the diff.
- The test plan from core/templates/test-plan.md, naming which outputs are snapshotted.
- The list of volatile fields to normalise before snapshotting: ids, timestamps, random values.

## Steps

1. Choose the outputs worth snapshotting: API response bodies, rendered component trees, and formatted text — outputs whose shape is a promise to a caller or a user. Do not snapshot everything; a snapshot of a trivial helper is noise the team learns to approve blindly.
2. Normalise the volatile fields before the snapshot is taken: replace generated ids, timestamps, and random values with fixed placeholders. A snapshot that changes on every run is a snapshot nobody trusts.
3. Write the first snapshot by running the test and reviewing the recorded output in full — every field, every line — before committing it. A snapshot committed unread is a baseline nobody agreed to.
4. Keep snapshots small and focused: one component, one response, one list — not a whole page. A 400-line snapshot diff is never read; a 40-line one is.
5. On a failure, read the diff field by field and classify it: intended (the work ordered it) or accidental (a side effect). Fix the accidental diffs in the code.
6. Update an intended snapshot only after the review, with the reason recorded in the change, and re-run the suite to confirm green.
7. Delete snapshots for outputs that no longer exist, in the same change that removes the output. A stale snapshot is a test for a ghost.
8. Never commit a snapshot update in the same change as the code that caused it without the diff being reviewed — the reviewer reads the snapshot diff as part of the change, not after it.

## Outputs

- Snapshot files for the chosen outputs, stored beside their tests.
- The normalisation rules for volatile fields, written down.
- A diff review per failure: intended or accidental, with the decision.
- Snapshot updates, each with a recorded reason and a reviewer.
- A note on which outputs are snapshotted and which are deliberately not.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The snapshot diff is long, just update it | A long diff updated unread hides the one dropped field inside it — that field was the regression the snapshot existed to catch |
| Snapshots are brittle, assert the important fields instead | A snapshot is the assertion for the shape as a whole; the important-field test and the snapshot do different jobs, and the shape still needs one of them |
| Timestamps change every run, so snapshots cannot work here | Timestamps are normalised to fixed placeholders before snapshotting — volatility is a setup problem, not a reason to drop the check |
| Updating snapshots in bulk saves time | A bulk update approves every diff at once, including the accidental ones — the review is the value, and bulk update deletes it |

## Red flags

- A snapshot was updated with `-u` and no diff was read.
- A snapshot changes on every run because a timestamp or id was not normalised.
- A snapshot is hundreds of lines long and its diffs are approved unread.
- A snapshot file exists for an output that no longer exists.
- A snapshot update and the code change that caused it were reviewed by nobody.
- The suite has snapshots for trivial helpers and none for the API responses callers depend on.

## Golden run

- **Input:** the loans list endpoint for borrower Amina Rahman (b-1042) must return 3 loans — L-2041 active at BDT 250,000, L-1987 overdue at BDT 80,000, L-1902 fully repaid at BDT 120,000 — with fields `loan_id`, `status`, `amount`, `due_date` in that order, and the `generated_at` timestamp normalised.
- **Expected output:** a snapshot of the response body, reviewed in full before commit, that fails when a field is dropped or reordered, and passes unchanged across two runs.
- **Pass criteria:** the snapshot fails if `due_date` is removed or the field order changes, passes twice with identical output, and no volatile field appears un-normalised in the file.
- **Cost:** low — one endpoint, one snapshot, local only.
- **Context:** ~1710 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] The snapshotted outputs are named in the test plan, with a reason each was chosen.
- [ ] Volatile fields are normalised to fixed placeholders before snapshotting.
- [ ] The first snapshot was read in full before it was committed.
- [ ] Snapshots are small and focused: one output per snapshot.
- [ ] Every failing diff was classified intended or accidental before any update.
- [ ] Each snapshot update has a recorded reason and a reviewer.
- [ ] Stale snapshots were deleted with the outputs they covered.
- [ ] The snapshot fails when a field is dropped or reordered, and passes twice unchanged.
