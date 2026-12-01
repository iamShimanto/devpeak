---
name: api-test
description: Test one HTTP API's behaviour at the wire — auth, errors, pagination, idempotency, and the response clients actually get; use it when an endpoint is added or changed and its behaviour must be proven, not just its shape.
invoked-by: both
cost: medium
---

## Purpose

A contract says what an API promises. An API test proves what the API actually does when a real client calls it over HTTP: the 401 without a token, the 403 with the wrong role, the 400 with the agreed error shape, the second page that really follows the first, the repeated request that really creates one row. Shape tests check the response matches a document; behaviour tests check the endpoint does the right thing when the client does the wrong thing, or the same thing twice.

These tests run against the real app on a test port with a real test database — no mocks at the route, service, or repository. A mocked API test proves the test's own stubs, and the endpoint it claims to cover can still be broken in production. The app under test is the same code that ships, started the same way, with test data that is reset between tests.

The neighbours draw the boundary of this skill. contract-test checks the response against the written contract: shapes, status codes, and breaking changes. api-test checks behaviour the contract may not spell out — what a repeated POST does, whether page 2 follows page 1, whether an expired token is rejected before any work happens. e2e-test proves a user journey through the UI in a real browser; api-test proves the same behaviour at the HTTP level, where the UI never runs, and a journey that fails at the API level is found here first, cheaper.

## Inputs

- The endpoint: method, path, and the contract in `core/templates/contract-test-plan.md`.
- The auth matrix: no token, bad token, expired token, valid token, wrong role.
- The behaviour cases: error inputs, pagination shapes, the idempotency key, the filters the endpoint offers.
- The app started on a test port against a real test database, reset between tests.
- The test plan in `core/templates/test-plan.md`, listing every case before it is written.

## Steps

1. Read the contract and the endpoint's spec. List every behaviour to prove: the happy path, every error case, every filter, the pagination rules, and the idempotency rule. A behaviour with no test changes silently.
2. Start the real app on a test port with a real test database, seeded and reset between tests. Never test against a shared or production database, and never mock the route, service, or repository.
3. Write the happy-path test: a real HTTP request, a real row written and read back, the response matching the contract field by field, with the right status.
4. Write the auth matrix, one test per row: no token returns 401, a bad token returns 401, an expired token returns 401, a valid token with the wrong role returns 403. Auth is checked before any work happens — a request that writes a row and then rejects the token has already failed.
5. Write one test per error case: invalid input, missing record, unknown borrower — each returning the agreed error shape with the right status, and nothing else leaking through.
6. Write the pagination tests: page 1 and page 2 return different rows in order with no gaps and no repeats, the total count is exact, an empty page returns an empty list with the total, and a page past the end returns an empty list, not an error.
7. Write the idempotency test: send the same POST twice with the same idempotency key and prove only one row is created, the second response returns the same resource, and a different key creates a second row.
8. Prove each test can fail: break the behaviour it guards — remove the auth check, drop the idempotency lookup, scramble the sort — and watch it fail. Run the suite, lint, and type checks. Fix failures in the code, never by weakening a test.

## Outputs

- API behaviour tests for one endpoint: happy path, auth matrix, every error case, pagination, idempotency.
- Proof that each test can fail, noted briefly.
- A note on what is not tested at this level, and what belongs in the UI journey or the contract check.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The contract test already covers this endpoint | The contract test checks the shape; it never sends a repeated POST, a bad token, or a request for page 9 — behaviour is a different proof |
| Pagination was checked once by hand in the browser | A sort that drifts or a total that miscounts returns silently wrong pages; only a test on every change catches it |
| Idempotency is handled by the client, not the API | A client retry after a dropped response is the normal case, not an edge — the API must prove the second request creates nothing |
| Mocking the service layer is faster than booting the app | A mocked service proves the stub; the route, the auth check, and the query stay unproven until the real app runs |

## Red flags

- A test mocks the route, service, or repository instead of running the real app.
- An auth case is missing, or auth is checked after the write.
- Pagination is tested on one page only, or the total is never asserted.
- A repeated POST with the same idempotency key creates a second row.
- An error case returns the wrong status, or leaks internals in the error body.
- Tests ran against a shared or production database.

## Golden run

- **Input:** the loans list endpoint `GET /api/loans?borrower=b-1042&page=2&limit=10` for borrower Amina Rahman, who holds 27 loans totalling ৳1,840,000, plus `POST /api/loans` with an idempotency key.
- **Expected output:** page 2 returns exactly 10 loans in order with no overlap with page 1 and `total: 27`; a request with no token returns 401; the same POST sent twice with one idempotency key creates exactly one loan, and the second response returns the same loan id.
- **Pass criteria:** every auth row, error case, and pagination rule has a test, each shown to fail, the idempotency test proves one row for two identical requests, and all tests run against the real app on a test database.
- **Cost:** medium — one endpoint, real app on a test port, local only, no external calls.
- **Context:** ~1730 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] The test plan lists every behaviour before any test is written.
- [ ] Tests run against the real app on a test port with a real test database.
- [ ] The happy path writes and reads back a real row, matching the contract.
- [ ] The full auth matrix has a test: no token, bad token, expired token, wrong role.
- [ ] Every error case returns the agreed error shape with the right status.
- [ ] Pagination proves no gaps, no repeats, an exact total, and an empty page past the end.
- [ ] A repeated POST with one idempotency key creates exactly one row.
- [ ] Each test was shown to fail, and lint and type checks pass.
