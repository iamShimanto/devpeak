---
name: regression-test
description: Own the regression suite that guards every fixed bug — one guard test per bug, named for the bug, run on every change; use it when a fixed bug must never come back.
invoked-by: both
cost: medium
---

## Purpose

A bug fixed without a guard is a bug waiting to return. The fix lands, the suite stays green, and three months later a refactor reopens the same hole — and nobody remembers the original report, the reproduction, or why the fix looked the way it did. This skill owns the regression suite: the set of guard tests, one per fixed bug, that proves every bug the team has already paid to fix stays fixed, on every change.

A guard test is not a copy of the fix. It is a test written from the bug report, failing while the bug is present and passing when it is fixed, named for the bug it guards and linked to the report. The suite runs in CI on every change, fast enough that nobody skips it, and a guard that fails names the bug it protects — so the engineer who broke it knows exactly what came back and why it mattered.

The neighbours draw the boundary of this skill. bug-fix repairs one bug: reproduce it, find the cause, make the minimal fix, add its regression test, and verify the report is resolved. regression-test owns the whole guard suite afterwards — the inventory, the run, the quarantine, the pruning — so the one test bug-fix added stays alive and meaningful among a hundred others. e2e-test proves a user journey through the UI; regression-test guards fixed bugs, and a guard may be a single API call or a single unit assertion rather than a journey — the journey proves the flow works, the guard proves this exact bug does not.

## Inputs

- The bug reports behind the guards: each with its id, reproduction, and fix.
- The existing regression suite, or the empty directory it will live in.
- The bug-fix record for each bug: cause, fix, and the test it added.
- The CI setup, so the suite runs on every change.
- The record in `core/templates/golden-run-record.md`, for the suite's own proof runs.

## Steps

1. Inventory the guards: list every fixed bug that needs one, with its bug id, its report, and its reproduction. A fixed bug with no guard is a bug the suite cannot see return.
2. Check each guard is written from the bug report, not from the fix: it fails with the bug present and passes with it fixed. A test that passes both ways guards nothing — prove it fails by reverting the fix in a scratch run.
3. Name each guard for the bug it guards, with the bug id in the name: `regression/loan-amount-missing-zero-BF-114.test.ts`. A guard named for the function it calls is a guard nobody can trace back to its bug.
4. Place each guard at the cheapest level that still catches the bug: a unit assertion where the logic lives, an API test where the behaviour lives, a journey only where the bug needed the whole flow. A guard at a higher level than needed is a guard that runs slow and gets skipped.
5. Run the whole suite on every change, in CI, and keep it fast: the suite that takes an hour is the suite that gets skipped. Split it only when it is too slow to run whole — never by dropping guards.
6. Quarantine, never delete, a guard that starts failing for the wrong reason: move it to quarantine with the bug id, the reason, and a date to return it. A deleted guard is a bug unguarded; a quarantined guard is a bug still watched.
7. Prune on a schedule: a guard whose bug is no longer possible — the feature is gone, the code path is deleted — is removed with the reason recorded. A guard kept past its bug's life is a test that cries wolf and teaches the team to ignore failures.
8. When a guard fails on a real change, treat it as a returned bug first: read the linked report, reproduce it, and fix at the cause. A guard failure explained away as a stale test is a bug welcomed back in.

## Outputs

- A regression suite: one guard per fixed bug, each named with its bug id and linked to its report.
- An inventory of guarded bugs, and the fixed bugs still missing a guard.
- A quarantine list, each entry with a reason and a return date.
- A prune log: guards removed, with the reason each bug is no longer possible.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The fix is in and the bug is gone, the guard is optional | The fix is gone the moment a refactor reopens the hole — the guard is the only thing that notices, and it costs one test to keep |
| The suite is slow, so the guards can run nightly | A bug reintroduced at 10:00 and caught at midnight is a bug live all day; the suite runs on every change or it guards nothing |
| This guard is flaky, delete it and move on | A deleted guard unguards its bug; quarantine it with a reason and a return date, and fix the flakiness at its cause |
| The bug cannot come back, the code is different now | If the code is truly different the guard is pruned with the reason recorded — "cannot come back" without proof is how bugs return |

## Red flags

- A fixed bug has no guard test, or the guard is not linked to its report.
- A guard passes with the fix reverted — it guards nothing.
- A guard is named for a function, not for the bug and its id.
- The suite is too slow to run on every change, so it runs nightly or never.
- A failing guard was deleted instead of quarantined with a reason and a date.
- A guard failure was explained away as a stale test without reading the report.

## Golden run

- **Input:** bug BF-114: the loans list showed borrower Amina Rahman's ৳120,000 loan as ৳12,000 — the amount formatter dropped a zero — reported with a reproduction, fixed at the formatter, and recorded in `core/templates/golden-run-record.md`.
- **Expected output:** a guard test named for BF-114, failing on the old formatter and passing on the fixed one, placed at the cheapest level that catches it, run in CI on every change, and listed in the suite inventory.
- **Pass criteria:** the guard fails with the fix reverted and passes with it applied, its name carries the bug id, the suite runs on every change, and the inventory lists BF-114 as guarded.
- **Cost:** medium — one guard, one inventory entry, local only, no external calls.
- **Context:** ~1725 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] Every fixed bug in the inventory has a guard, or is listed as missing one.
- [ ] Each guard fails with the fix reverted and passes with it applied.
- [ ] Each guard is named for its bug and carries the bug id.
- [ ] Each guard sits at the cheapest level that still catches its bug.
- [ ] The suite runs in CI on every change and stays fast enough to run whole.
- [ ] Failing guards are quarantined with a reason and a return date, never deleted.
- [ ] Guards are pruned on a schedule, each removal recorded with its reason.
- [ ] A guard failure is treated as a returned bug until the report proves otherwise.
