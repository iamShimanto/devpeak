---
name: test-isolation
description: Keep every test isolated — fresh state per test, no shared rows, no shared files, parallel-safe by construction; use it when tests pass alone but fail together, or the suite cannot run in parallel.
invoked-by: model
cost: low
---

## Purpose

A test that passes alone and fails with the suite is not testing the code — it is testing the order the suite happened to run in. Shared rows, shared files, a clock the test did not freeze, a port two tests both claim: each one makes the result depend on what ran before, and the suite becomes a coin flip that teaches the team to re-run failures instead of reading them. This skill makes isolation the default: every test starts from fresh state, owns everything it touches, and can run in any order, alone or in parallel.

Isolation is built into how tests are written, not patched in afterwards. Each test creates the data it needs with unique values, in its own transaction or its own database, and cleans up after itself — or better, never needs cleaning up, because the state dies with the test. Files go in a fresh temporary directory per test, time is frozen or injected, and ports and doubles are claimed per test, never hard-coded once for the suite. When the suite can run shuffled and in parallel and still go green, isolation is proven; until then it is a hope.

The neighbours draw the boundary of this skill. flaky-fix is the triage work that chases an individual flaky test — reproduce it, find the one cause, fix it — a different job: it starts after a test has already gone flaky. test-isolation prevents the largest family of flakes at the source, by removing shared state before any test depends on it. integration-test crosses module boundaries to prove the layers work together on a real database; test-isolation keeps each of those tests' state separate, so the cross-boundary proof does not depend on another test's rows.

## Inputs

- The test suite, and the failures that only appear when tests run together.
- The test database setup: how it is created, seeded, and reset.
- The project's test runner and its parallel and shuffle options.
- The shared resources tests touch: files, ports, clocks, queues, external doubles.
- The plan in `core/templates/test-plan.md`, naming the isolation rule per test file.

## Steps

1. Find the shared state: run the suite shuffled and in parallel, and record every failure that appears only in that run. Each one names a dependency between tests — a shared row, a shared file, a shared port. A suite that only ever runs in file order hides all of them.
2. Give every test its own database state: a transaction rolled back after the test, or a fresh database per test file, seeded with only what that test needs. Never a shared database that tests write into and never reset.
3. Make every test's data unique: generated ids, unique borrower names and phone numbers per test — `Amina Rahman <run-id>` rather than one shared Amina. Two tests creating the same borrower in the same database are two tests fighting over one row.
4. Give every test its own files: a fresh temporary directory per test, created in setup and removed in teardown, with paths the test builds from that directory. No test writes to a path another test reads.
5. Freeze or inject time: use fake timers, or pass the clock in, so no test depends on the real hour, the real date, or a timeout another test's slowness eats. A test that fails at midnight reads the wall clock.
6. Claim ports and doubles per test: let the runner assign a free port, and create a fresh stub or double per test instead of one shared instance. A hard-coded port is a collision waiting for parallel runs.
7. Prove isolation: run the suite shuffled, then in parallel with full workers, then one test file alone — all three green, with the same results. Record the three runs. A suite green in only one order is not isolated.
8. When an order-dependent failure still appears, record it in `core/templates/flaky-test-report.md` with the two tests involved and the shared state they fought over, fix the sharing, and re-run the three proofs. Never fix it by pinning the order.

## Outputs

- Isolated tests: fresh state, unique data, own files, frozen time, per-test ports.
- Three proof runs: shuffled, parallel, and single-file — all green with the same results.
- Every shared-state failure found, and the sharing that caused it.
- A note on any state that cannot be isolated, and how the suite handles it.
## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Tests pass in order, so the suite is fine | Passing in one order proves the order, not the tests — shuffle the run and the shared rows show themselves |
| Resetting between tests is too slow | A slow suite that tells the truth beats a fast suite that flips a coin; the reset is a transaction rollback, not a rebuild |
| Unique data per test is fussy, one shared borrower is simpler | One shared borrower is one row two tests fight over — the "simpler" setup is the one that fails on the next parallel run |
| Parallel runs are optional, the suite is fast enough serially | Serial runs hide every shared-state bug until the suite grows slow enough to need parallel — and then the isolation work is a hundred tests deep |

## Red flags

- A test fails only when the suite runs shuffled or in parallel.
- Two tests create the same borrower, the same loan, or the same file.
- A test writes to a shared path, or reads a file another test wrote.
- A test depends on the real clock, or on a timeout another test can eat.
- A port or a stub is hard-coded once for the whole suite.
- An order-dependent failure was fixed by pinning the run order.

## Golden run

- **Input:** two tests that each create a loan for borrower Amina Rahman (`b-1042`): one a ৳120,000 loan at 12% over 12 months, the other a ৳85,000 loan at 10% over 6 months — both writing to the test database and asserting their own loan's totals.
- **Expected output:** both tests pass shuffled, in parallel with full workers, and alone; each test's data is unique to it, each runs in its own rolled-back transaction, and the three proof runs are recorded with identical results.
- **Pass criteria:** all three runs are green with the same results, no test reads a row another test wrote, and no failure appears only in one order.
- **Cost:** low — two tests, three proof runs, local only, no external calls.
- **Context:** ~1797 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The suite was run shuffled and in parallel, and every order-only failure is recorded.
- [ ] Each test runs in its own transaction or fresh database, seeded with only what it needs.
- [ ] Every test's data is unique — no two tests share a borrower, a loan, or a file.
- [ ] Each test writes to its own temporary directory, removed in teardown.
- [ ] Time is frozen or injected; no test reads the wall clock.
- [ ] Ports and doubles are claimed per test, never hard-coded for the suite.
- [ ] Shuffled, parallel, and single-file runs are all green with the same results.
- [ ] An order-dependent failure is fixed by removing the sharing, never by pinning the order.
