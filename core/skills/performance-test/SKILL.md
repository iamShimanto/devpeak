---
name: performance-test
description: Assert single-request latency and resource budgets inside the test suite — one request, one budget, failing CI when it slips; use it when a request must stay fast and the budget must be proven on every change.
invoked-by: model
cost: medium
---

## Purpose

A request that is fast today gets slow one small change at a time: a query added here, a serial call there, an N+1 hiding behind a new field. Nobody notices until a user does. This skill turns the budget into a test: one request, one measured latency, one asserted limit, run on every change. When the budget breaks, CI goes red at the change that broke it, with the number attached — not three months later, when the cause is a hundred commits deep.

The test measures one request in isolation, warm, against realistic data — not an empty table, not a cold start. It asserts the latency at the slow end (p95, not the average), the number of database queries the request may run, and the memory it may hold. An average hides the slow request; a query count catches the N+1 that a latency number on a small table misses; a memory ceiling catches the response that loads the whole table to return ten rows.

The neighbours draw the boundary of this skill. load-test drives sustained concurrent traffic at a service and finds where it breaks under load; performance-test proves one request meets its budget, alone, in the suite, on every change. A service can pass every single-request budget and still fall over at 200 concurrent users, and it can hold load while one endpoint quietly takes two seconds. performance-review judges a change against the budget — profiling a slow page or query and prescribing the fix; performance-test proves the budget in CI, so the review has a failing number to start from instead of a hunch.

## Inputs

- The budget for the request, from `core/templates/performance-budget.md`: p50 and p95 latency, query count, memory ceiling.
- The endpoint or operation under test, and the data volume it must handle.
- A test database seeded with realistic volume, not an empty table.
- The measurement method: warm runs, how many repetitions, and what counts as a failure.
- The test plan in `core/templates/test-plan.md`, naming each budget assertion.

## Steps

1. Read the budget in `core/templates/performance-budget.md`. If the request has no budget, write one first: p95 latency, maximum query count, memory ceiling. A test with no budget asserts nothing.
2. Seed realistic data: the volume the endpoint must handle in production — 10,000 loans, not 10. A budget proven on an empty table is proven on nothing.
3. Warm the request before measuring: run it until caches, pools, and just-in-time compilation have settled, then discard the warm-up runs. A cold first request is not the request users make.
4. Measure one request at a time: run it at least 20 times, record p50 and p95, count the database queries, and record peak memory. Report the slow end, never the average alone.
5. Assert the budget in the test: p95 under the limit, query count under the limit, memory under the ceiling. The assertion names the numbers, so a failure says which budget broke and by how much.
6. Prove the test can fail: add a deliberate N+1 or a missing index and watch the query count or the p95 break the budget. A performance test that cannot fail is a comment.
7. Run the suite in CI on a fixed machine class, and record the numbers with each run. A budget that passes on a fast machine and fails on a slow one is a budget nobody can trust — pin the runner, or pin the tolerance.
8. When a budget breaks, hand the failing number to the fix: the query count names the N+1, the p95 names the slow path. Do not raise the budget to make the test pass; the budget changes only with a written reason and a new number.

## Outputs

- Performance tests: one per budgeted request, asserting p95, query count, and memory.
- Measured numbers per run: p50, p95, query count, peak memory, on realistic data.
- A record of the budget the test asserts, and the machine class it ran on.
- A failing number handed to the fix whenever a budget breaks, naming which limit broke.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The request is fast on my machine, no test needed | Fast on one machine with ten rows says nothing about production volume; the test seeds realistic data and asserts the number |
| The average latency is fine, the slow requests are rare | The slow requests are the ones users feel; p95 is the budget, and the average hides exactly the requests that matter |
| Query count is an implementation detail, latency is what matters | Latency on a small table hides an N+1; the query count catches it before the table grows to the size where latency explodes |
| CI machines are too noisy for latency tests | Noise is why the budget uses p95 over 20 warm runs with a tolerance, not a single cold measurement — and a pinned runner removes the rest |

## Red flags

- The test asserts the average latency and never the p95.
- The test database holds a handful of rows, not realistic volume.
- The first, cold run is included in the measurement.
- The query count is never asserted, or the N+1 passes unnoticed.
- The budget was raised to make a failing test pass, with no written reason.
- The numbers swing run to run with no pinned runner or tolerance.

## Golden run

- **Input:** the loans list endpoint `GET /api/loans?borrower=b-1042&page=1&limit=10` for borrower Amina Rahman, against a test database seeded with 10,000 loans; the budget is p95 under 200 ms, at most 3 database queries, peak memory under 150 MB.
- **Expected output:** 20 warm runs with p50 84 ms and p95 163 ms, exactly 2 queries, peak memory 96 MB — and a deliberate N+1 version of the endpoint breaking the query-count assertion.
- **Pass criteria:** p95, query count, and memory are all asserted and all under budget, the deliberate N+1 fails the test, and the numbers are recorded with the machine class.
- **Cost:** medium — one endpoint, realistic seed, 20 warm runs, local only, no external calls.
- **Context:** ~1690 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] The budget is written down first: p95, query count, memory ceiling.
- [ ] The test database holds realistic volume, not a handful of rows.
- [ ] Warm-up runs are discarded; only warm runs are measured.
- [ ] At least 20 runs are measured, and p95 — not the average — is asserted.
- [ ] The query count is asserted, and a deliberate N+1 fails the test.
- [ ] Memory is asserted against the ceiling.
- [ ] The numbers are recorded with the machine class the run used.
- [ ] A broken budget is never fixed by raising the budget without a written reason.
