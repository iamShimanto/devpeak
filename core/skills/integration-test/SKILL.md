---
name: integration-test
description: Test across module boundaries — service plus repository plus route against a real test database; use it when layers must be proven to work together, not just alone.
invoked-by: both
cost: medium
---

## Purpose

Unit tests prove each module works alone. Integration tests prove the modules work together: the route calls the service, the service applies the rules, the repository reads and writes the real database, and the response matches the contract. The worst bugs live at the boundaries — wrong shapes, swallowed errors, queries failing at scale. One run covers one flow, on a real test database: a mock proves nothing about queries, constraints, or transactions.

## Inputs

- The flow: route, service, repository, and its spec.
- The API contract: shapes, status codes, error cases.
- A real test database, with a reset between tests.
- The test-engineer agent, which performs this workflow.

## Steps

1. Read the spec and contract. List the paths: happy path, error cases, empty database, missing record.
2. Set up the real test database: migrations applied, seed loaded, reset between tests. Never use a shared or production database.
3. Write the happy-path test first: a real request through the route, row written and read back, response matching the contract.
4. Write error-path tests, one per contract error case — invalid input, missing record, unauthorised access — each returning the agreed error shape and status.
5. Test what a mock hides: unique constraint, foreign-key failure, rollback on error, query speed on realistic data.
6. Prove each test can fail: break the behaviour it guards and watch it fail.
7. Where `.ts` files run directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so files resolve without a build step.
8. Run the suite, lint, and type checks. Fix failures in code or query, never by weakening a test or mocking the database.

## Outputs

- Integration tests for one flow, on a real test database.
- Error-path tests for every error case in the contract.
- A note on the database setup, seed, and what is left to other levels.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Mocking the database is faster." | A mocked database cannot prove the query, constraint, or transaction. |
| "Unit tests pass, so layers work together." | Unit tests prove modules alone; boundary bugs show up only across layers. |
| "Resetting between tests is slow — share the data." | Shared data makes tests depend on order; one failure cascades. |

## Red flags

- The database is mocked in a data-path test.
- Tests share data or depend on order.
- A contract error case has no test across layers.
- A test passes with the service or the query broken.
- Tests ran against a shared or production database.

## Golden run

- **Input:** a create-loan flow promising a 201, a 400 for invalid input, a 404 for an unknown borrower.
- **Expected output:** a happy-path test writing and reading back a real row, error-path tests, and a rollback test.
- **Pass criteria:** every test runs on a real database, each shown to fail, database reset between tests.
- **Cost:** medium — one flow, one real test database, local only.
- **Context:** ~978 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] One flow through route, service, repository is tested.
- [ ] Happy path writes and reads back real data, matching the contract.
- [ ] Every error case has a test across layers.
- [ ] Constraints, rollback, and missing records are tested.
- [ ] Each test was shown to fail first.
- [ ] Database real, reset between tests, never shared or production.
- [ ] Erasable TypeScript only, `.ts` in relative imports.
- [ ] Lint and type checks pass on the new files.
- [ ] No test weakened, database never mocked.
