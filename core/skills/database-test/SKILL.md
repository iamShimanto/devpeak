---
name: database-test
description: Test the data layer itself — migrations on a copy, transactions and rollbacks, repositories against a real database; use it when a change touches the schema, a query, or money moving between rows.
invoked-by: both
cost: medium
---

## Purpose

The data layer is where a bug becomes permanent. A service bug returns a wrong answer and can be fixed; a repository bug writes a wrong row, a transaction bug records half a repayment, a migration bug reshapes a table that cannot be reshaped back. Database-test proves the data layer against a real database: the migration applies cleanly, the transaction commits whole or rolls back whole, the repository returns what the query promises, and the constraint stops the row that must never exist.

The tests run against a real test database, never a mock and never a shared or production one. A mocked repository cannot prove a query is right, a constraint holds, or a rollback works. The database is reset between tests, migrations come from history, and the seed matches production's shape with no real borrower in it.

The neighbours draw the boundary of this skill. integration-test proves modules work together across one flow — route plus service plus repository; database-test proves the data layer alone, down to the SQL, the constraint, and the transaction — data failures, not wiring failures. migration writes one schema change and its rollback note; database-test proves that change — forward, twice, and back — on a copy before it touches real tables. data-quality checks the values already in a dataset and reports what is wrong; database-test checks the layer that writes the values, so the wrong row is never written.

## Inputs

- The data-layer change: a migration, a repository method, a transaction, or a query.
- A real test database, reset between tests, with migrations applied from history.
- The seed data and the test-data plan (core/templates/test-data-plan.md) — realistic rows, no real borrowers.
- The invariants the data must hold: constraints, balances, and the rules no row may break.

## Steps

1. List the invariants first: which columns must never be null, which values must be unique, which balances must sum to zero, which rows must never exist. A test without its invariant cannot say what broke.
2. Set up the real test database: apply the migration history, load the seed, reset between tests. Never point the suite at a shared database or production.
3. Test the migration on a copy: forward, twice if it claims re-runnability, check schema and a sample of rows, then roll back and confirm the prior schema returns. Record each run.
4. Test every repository method against the real database: write a row and read it back, query by each field the service uses, and check the empty result — a query returning nothing when it should return rows is a silent bug.
5. Test the constraints: insert the row the unique constraint must reject, the dangling foreign key, the negative amount the check constraint must refuse — and assert each fails with the expected database error, not a silent write.
6. Test the transaction whole: a ৳10,000 repayment from a borrower's balance to the ledger must commit both rows or neither. Force the second write to fail and confirm the first is rolled back — a half-recorded repayment is money created or destroyed.
7. Test concurrency where money moves: two parallel ৳10,000 repayments against the same loan must both land exactly once and drop the balance by exactly ৳20,000 — run both in parallel and reconcile.
8. Test query behaviour at realistic volume: seed 10,000 loans and time the list query the service actually runs — a full scan at 100 rows times out at 100,000. Check the query plan uses the index.
9. Prove each test can fail: break the query, drop the constraint, or remove the rollback, and watch it fail. A data-layer test that passes with the protection removed proves nothing.
10. Run the suite, lint, and type checks. Fix failures in the query, migration, or transaction — never by weakening a test or mocking the database.

## Outputs

- Data-layer tests for one change, on a real test database.
- Migration proof: forward, second run, and rollback results on a copy.
- Transaction and concurrency proof: rollback on failure, exact-once parallel writes.
- Query timing at realistic volume, and the index the plan uses.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Mocking the repository is faster and tests the same thing | A mocked repository cannot prove the query, the constraint, or the rollback — it proves the mock was told to say so |
| The migration ran once on a developer machine, that is enough | One run proves it ran once; forward, second, and rollback runs on a copy prove it is safe to deploy |
| Transactions are the framework's job, they do not need tests | The framework runs the transaction; the code decides what is inside it — a write left outside the transaction is a half-recorded repayment |
| Concurrency bugs are rare, skip the parallel test | Money moves in parallel in production; a race losing one repayment in a thousand is a loss nobody notices until the audit |

## Red flags

- The repository or the database is mocked in a data-layer test.
- A migration was tested only by running it once, or first on real data.
- A transaction has no test that forces the second write to fail.
- Two parallel writes against the same balance were never reconciled.
- A query was never run at realistic volume or its plan never checked.
- Tests share data, depend on order, or ran against a shared database.

## Golden run

- **Input:** a repayment transaction moves ৳10,000 from borrower Amina Rahman (b-1042) on loan L-7781 (balance ৳120,000) to the ledger, against a real test database seeded with 10,000 loans.
- **Expected output:** a migration proof (forward, second run, rollback on a copy), a transaction test committing both rows together and rolling back together on a failed ledger write, two parallel ৳10,000 repayments reconciling to a ৳100,000 balance, and the list query under 200 ms on the borrower index.
- **Pass criteria:** every test runs on a real database reset between tests, the rollback is proven by a forced failure, the parallel writes reconcile exactly, and each test was shown to fail.
- **Cost:** medium — one data-layer change, one real test database, local only.
- **Context:** ~1780 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] Every invariant the data must hold is written down before testing.
- [ ] The tests run on a real test database, reset between tests, never shared or production.
- [ ] The migration was proven forward, twice, and rolled back on a copy.
- [ ] Every repository method is tested against the real database, including the empty result.
- [ ] Every constraint was proven by inserting the row it must reject.
- [ ] The transaction was proven to roll back whole when a later write fails.
- [ ] Parallel writes against the same balance reconcile exactly.
- [ ] The query was timed at realistic volume and its plan uses the index.
