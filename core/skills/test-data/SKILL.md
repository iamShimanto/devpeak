---
name: test-data
description: Design the data each test needs — fixtures, factories, and per-test rows that are small, named, and independent, so a test fails for its own reason; use it when a test needs data, or when tests start failing for each other's rows.
invoked-by: both
cost: low
---

## Purpose

Every test needs data, and the data decides whether the test is trustworthy. A test that builds its world from a shared dump of a thousand rows fails for reasons that have nothing to do with it: a row another test changed, a loan another test deleted, a balance that drifted overnight. A test that builds exactly the rows it needs — one borrower, one loan, one payment — fails for exactly one reason, and the failure names the behaviour that broke.

This skill designs data per test. A fixture is a fixed, named set of rows for one scenario — the overdue loan, the fully repaid loan — loaded the same way every time. A factory is a builder that makes one row with sensible defaults and lets the test override only what matters — `makeLoan({ status: 'overdue' })` — so the test reads as its scenario, not as a wall of fields. Both are small, both are named for what they prove, and neither test ever touches another test's rows.

The neighbours draw the boundary of this skill. seed-data fills a database with fixed demo rows for the whole environment — development, staging, a demo — while this skill builds the small, per-test rows one test owns; seed rows are shared and stable, test rows are private and disposable. data-quality checks the values in a dataset — completeness, uniqueness, ranges, references — while this skill builds the data the tests use; test rows must pass the same quality rules as real rows, because a test that passes on impossible data proves nothing about the feature.

## Inputs

- The feature under test, and the scenarios its tests must cover.
- The tables and fields each scenario needs, with their validation rules.
- The test-data plan from core/templates/test-data-plan.md.
- The factory or fixture helpers the project already has, if any.
- The rule for uniqueness: how each test's rows stay distinct from every other test's.

## Steps

1. Fill in the test-data plan: one scenario per test, the rows each one needs, and nothing more. A scenario that needs twelve rows to prove one behaviour is a scenario that has not been thought through.
2. Name every fixture for its scenario, not its contents: `overdue-loan`, `repaid-loan`, `borrower-with-two-loans`. A fixture named `test-data-1` tells the next reader nothing.
3. Build factories with sensible defaults and one override per test: the factory supplies a valid borrower, a valid loan, a valid date; the test changes only the field its behaviour depends on — the status, the amount, the due date.
4. Give every test its own rows: unique natural keys per test — a loan number, an email — so no test reads, updates, or deletes another test's data. Two tests sharing a borrower will eventually fail each other.
5. Make the data valid by the project's own rules: amounts inside the allowed range, due dates after issue dates, every reference resolving to a real row. A test that passes on data the app would reject is testing a world that cannot exist.
6. Include the edge rows the behaviour needs: the empty list, the zero amount, the largest allowed amount, the loan due today, the borrower with no loans. The edges are where the data design earns its keep.
7. Clean up after each test: delete the rows the test created, or run each test in a transaction that rolls back. A test suite that leaves its rows behind is a suite whose later tests run on leftovers.
8. Keep the data close to the test that uses it: factories live beside the tests, fixtures live in one named folder, and no test reaches into another module's seed to borrow a row.

## Outputs

- The test-data plan: one scenario per test, rows named, edges listed.
- Fixtures named for their scenarios, and factories with defaults and overrides.
- The uniqueness rule, showing how each test's rows stay distinct.
- A cleanup rule — rollback or delete — applied after every test.
- A note on which scenarios have no data yet, and what blocks them.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| One shared dump covers every test, it is simpler | A shared dump makes every test depend on every other test's rows — one change breaks ten tests for ten different reasons |
| The factory defaults are fine, the test does not need to say what matters | A test that does not name the field its behaviour depends on hides the scenario; the next reader cannot tell what the test proves |
| Invalid data is fine, the test only checks the shape | A test passing on data the app would reject proves the shape, not the feature — the real data will break it differently |
| Cleanup is slow, leave the rows for the next test | Leftovers are shared state with a delay: the next test passes today on yesterday's rows and fails the day the order changes |

## Red flags

- Two tests share a borrower, a loan, or an account number.
- A fixture is named `test-data-1`, `data2`, or anything that does not say its scenario.
- A test builds its rows by copying a whole seed file.
- Test data violates the app's own validation and the test still passes.
- Rows from an earlier test are still in the database when the next test starts.
- A failing test's data cannot be reconstructed from the test file alone.

## Golden run

- **Input:** the loans list endpoint must be tested for borrower Amina Rahman (b-1042): 3 loans — L-2041 active at BDT 250,000, L-1987 overdue at BDT 80,000, L-1902 fully repaid at BDT 120,000 — plus an empty-list case for a borrower with no loans, and a zero-amount edge case rejected by validation.
- **Expected output:** a test-data plan with 5 scenarios, a `makeLoan` factory with valid defaults, fixtures named `active-loan`, `overdue-loan`, `repaid-loan`, and `borrower-with-no-loans`, each test creating and rolling back its own rows, and all rows passing the app's validation rules.
- **Pass criteria:** no two tests share a row, every row is valid by the app's rules, the overdue loan appears only in the overdue test, and the suite passes twice in a row with identical results.
- **Cost:** low — one plan, one factory, four fixtures, local only.
- **Context:** ~1740 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] The test-data plan lists one scenario per test, with the rows each needs.
- [ ] Every fixture is named for its scenario, not its contents.
- [ ] Factories supply valid defaults; each test overrides only what matters.
- [ ] Every test creates its own rows with unique natural keys.
- [ ] All test rows pass the app's own validation rules.
- [ ] Edge rows exist: empty list, zero, largest allowed, due today.
- [ ] Each test cleans up its rows, by rollback or delete.
- [ ] No test borrows a row from another test or from a seed file.
