<!--
When to use: when tests must cross one boundary — service plus repository plus route against a real test database.
When not to use: do not use it for a single module in isolation (use the unit test plan), and never run integration tests against a shared or production database.
-->

# Integration test plan: <Boundary name>

This plan covers the integration tests across <boundary, e.g. the API route, service, and repository for `<feature>`> — the setup, the seed data, and the cases.

## Boundary

- Layers involved: <e.g. route → service → repository → PostgreSQL>.
- What is real: <the database, and <any other real service>>.
- What is mocked: <e.g. the payment provider, the email sender — and why>.
- Test database: <e.g. a fresh database per run, created by `<command>`> — never shared, never production.

## Setup

- Before each test: <e.g. migrations run, tables truncated, seed data loaded>.
- Before the suite: <e.g. the test database is created once; the app boots against it>.
- After each test: <e.g. the transaction rolls back, so no test sees another's rows>.
- Command: `<command, e.g. npm run test:integration>`.

## Seed data

- Base seed: <e.g. one tenant, two users, five items — the minimum the cases need>.
- Per-test seed: <cases add their own rows through <the factory or helper>>.
- Seed data is never real user data; emails use `<example.com>`.

## Cases

| Case | Setup | Expectation |
| ---- | ----- | ----------- |
| <e.g. create succeeds end to end> | <seed: one user> | <201, row in the database, response matches the contract> |
| <e.g. validation fails before the write> | <seed: one user> | <400, no row written> |
| <e.g. a missing record is a 404> | <seed: empty table> | <404 with the standard error shape> |
| <e.g. a second user cannot see the first's rows> | <seed: two users, rows for each> | <only the caller's rows are returned> |
| <e.g. a failed write leaves nothing behind> | <seed: one user> | <the transaction rolled back — counts unchanged> |

## Failure cases

- <The database is down: the route returns <the expected error>, it does not hang.>
- <A constraint violation: the service returns <the named error>, not a raw database error.>
- <A timeout: the request fails within <n> seconds with <the expected status>.>

## Pass bar

- All cases green on a fresh database, and green when run twice in a row — order independence is part of the pass.
- Runtime target: <e.g. under 2 minutes for the suite>.
- Owner: <name>, review date: <date>.
