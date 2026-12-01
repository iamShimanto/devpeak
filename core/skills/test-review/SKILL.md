---
name: test-review
description: Review test code itself — assertions, mocks, and whether the tests cover the change they guard; use it when a change's tests need judging on their own merit, before merge.
invoked-by: both
cost: medium
---

## Purpose

A change can be correct and its tests still worthless: assertions that assert nothing, mocks that hide the behaviour under test, happy paths only, and coverage that counts lines never really exercised. Test-review reads the test code itself, on its own merit, and asks one question per test: if the behaviour it guards broke, would this test fail? A test that cannot fail is not a test, and a suite full of them is a green light that means nothing.

The review starts from the tests, not from the implementation. Read the test first and write down what it claims to prove; then read the implementation and check whether the test actually proves it. A test that mirrors the implementation's internals proves the code is the code, and breaks on every refactor. A test that asserts on behaviour a caller can see survives refactors and catches the regressions that matter.

The neighbours draw the boundary of this skill. code-review reviews the change — scope, correctness, security, readability — and checks coverage as one item; test-review reviews the tests themselves, assertion by assertion, and its verdict is about the test code, not the change. eval-set judges an AI feature with cases and expected answers; test-review judges test code with the same discipline — exact expectations, a pass bar, and cases that can fail — but it never judges a feature's answers, only whether the tests guard the change.

## Inputs

- The test files under review, with the change they guard.
- The spec section the change implements, so each test maps to a promised behaviour.
- The coverage report for the change (core/templates/coverage-report.md): diff coverage, not whole-suite coverage.
- The test run results: what ran, what passed, what was skipped, and how long the suite took.

## Steps

1. List every test and the behaviour it claims to prove, in one line each. A test with no identifiable behaviour — named for a function, or asserting three unrelated things — is a finding before any code is read.
2. Read each assertion and ask what it would catch. An assertion on a hardcoded value the test itself set, an assertion that repeats the implementation's own logic, or a test with no assertion at all proves nothing — flag it, and say what assertion would prove the behaviour.
3. Check the mocks. Every double must sit at the module boundary — the repository, the network, the clock — never inside the module under test. A mock returning the expected answer passes by construction; it must return realistic data and let the module do the work.
4. Check the change is covered behaviour by behaviour: happy path, every contract error case, and the edges — empty list, missing record, boundary values. No test for a behaviour is blocking; only a happy-path test is major.
5. Prove the tests can fail. For each test that guards new behaviour, delete or break the behaviour it guards and watch the test fail — or record why that check was skipped. A test that stays green with the behaviour removed is deleted or rewritten, not kept.
6. Check for flakiness: fixed sleeps, clock or order dependence, shared state, assertions on unsorted lists. A flaky test is a finding, not a retry.
7. Check naming and independence: each test is named for the behaviour it proves, runs alone, and needs no other test to have run first. A suite that only passes in order is a suite that will fail in CI.
8. Sort findings by severity — blocking (a behaviour untested, a test that cannot fail, a mock hiding the behaviour), major (missing error case, flaky wait, weak assertion), minor (naming, duplication) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
9. Hand the findings to the test author with concrete fixes, each tied to a file and a test name — "assert the 404 body carries error code LOAN_NOT_FOUND in loans.test.ts" is a fix; "strengthen the assertions" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a test file and test name.
- The fail-proof check: which tests were shown to fail, and which were not.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.
- A coverage note for the change: which behaviours are covered, which are not.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The tests pass, so the tests are good | Passing is the minimum; a test that cannot fail also passes, and proves nothing — the fail check is the proof |
| The coverage number is high, the change is covered | Whole-suite coverage hides an uncovered change; diff coverage per behaviour is the check, and a covered line is not a proven behaviour |
| Mocking the answer is fine, the shape is what matters | A mock that returns the expected answer tests the mock, not the module — realistic data in, behaviour out |
| The flaky test only fails sometimes, retry it | A test that fails sometimes fails for a reason — order, clock, shared state — and the reason is a real bug hiding in the suite |

## Red flags

- A test with no assertion, or an assertion on a value the test itself set.
- A mock inside the module under test, or a mock returning the expected answer.
- A behaviour from the spec with no test, or only a happy-path test.
- A test that stays green when the behaviour it guards is deleted.
- Fixed sleeps, clock dependence, or tests that only pass in order.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** a change adds `GET /loans?borrower_id=b-1042` returning borrower Amina Rahman's 3 loans — amounts ৳50,000, ৳120,000, and ৳75,000 — plus 6 new tests and a coverage report showing 92% diff coverage.
- **Expected output:** a review with 1 blocking finding (no 404 test for an unknown borrower), 1 major (the list test asserts only the count, not the amounts), 1 minor (a test named for the function), a NEEDS CHANGES verdict, and a concrete fix per finding.
- **Pass criteria:** every test was read against its claimed behaviour, the fail check ran on the new-behaviour tests, every finding names its file and test, and the verdict matches the findings.
- **Cost:** medium — one test-file read plus a fail check and a test run.
- **Context:** ~1774 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Every test is listed with the behaviour it claims to prove.
- [ ] Every assertion was checked for what it would catch; tautologies were flagged.
- [ ] Every mock sits at the module boundary and returns realistic data.
- [ ] Every promised behaviour has a test, including error cases and edges.
- [ ] Each new-behaviour test was shown to fail with the behaviour removed.
- [ ] No fixed sleeps, clock dependence, or order dependence remain.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
