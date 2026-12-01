---
name: acceptance-test
description: Turn the spec's acceptance criteria into an automated suite that gates release — every criterion executable, every failure blocking; use it when a milestone must be proven releasable, not just demoed.
invoked-by: both
cost: medium
---

## Purpose

A milestone is done when its acceptance criteria pass, and only then. Acceptance-test turns each criterion in the spec into an automated test that runs against the real app, and the suite as a whole becomes the release gate: all green means shippable, one red means not — no matter how good the demo looked. A criterion with no automated test is a criterion decided by opinion, and an opinion under schedule pressure always says yes.

The tests prove criteria, not journeys and not units. A criterion says what must be true — "a borrower sees their 3 loans with the correct balances" — and the test asserts exactly that, through the real app, with seeded data. How the code is organised is the unit tests' business; which screens the user taps is the journey test's business. The acceptance test cares about one thing: the promise in the spec, kept or broken.

The neighbours draw the boundary of this skill. e2e-test proves one user journey works end to end, entry point to outcome; acceptance-test proves the acceptance criteria pass, and one criterion may be checked by several journeys or by one — the criterion, not the journey, is the unit of proof. spec-writer writes the criteria; acceptance-test executes them, and a criterion that cannot be executed is sent back to the spec as untestable, not quietly skipped. The qa-tester role does manual acceptance — exploratory checks and judgement calls a script cannot make; this skill builds the automated acceptance suite, and the manual checks sit beside it, never instead of it.

## Inputs

- The spec's acceptance criteria, one per line, each with its expected result.
- The running app in test mode, with seed data and test accounts.
- The release gate: who decides, what counts as blocking, and whether any criterion may be waived — and by whom.
- The acceptance-test plan template (core/templates/test-plan.md).

## Steps

1. List every acceptance criterion from the spec, numbered, in the spec's own words. A criterion missing from the list is a criterion that will never be tested — count the list against the spec before writing any test.
2. For each criterion, write the executable check: the seeded data, the action through the real app, and the exact expected result — values, not vibes. "Loans list shows 3 loans" is not a check; "borrower Amina Rahman (b-1042) sees 3 loans totalling ৳245,000, newest first" is.
3. Send back any criterion that cannot be executed: vague wording, no expected value, or a result nobody can observe. The spec is fixed, the criterion is not skipped — a skipped criterion is a release decided by opinion.
4. Build the suite from the test plan (core/templates/test-plan.md): one test per criterion, named for the criterion it proves, seeded data reset before each run. No test covers two criteria — a failing test must name the broken promise.
5. Run the suite against the real app, seeded from a clean state. Every test must pass three times in a row; a test that fails once in three is flaky, and a flaky gate is a gate the team learns to ignore.
6. Test the negative criteria too: the loan that must be refused, the borrower who must see nothing, the action that must be blocked — each with the exact error or empty state the spec promises.
7. Prove each test can fail: break the behaviour its criterion guards and watch the test fail. A gate test that cannot fail is a gate that is always open.
8. Record the run: per criterion, pass or fail, with the failing criteria named and linked to the blocking issue. The record is what the release decision cites — not a feeling, not a demo.
9. Enforce the gate: all criteria green means the milestone may ship; any red means it may not, unless a named owner waives that criterion in writing, with a date and a reason. A waiver with no owner, no date, and no reason is not a waiver — it is a skipped test.

## Outputs

- An automated acceptance suite: one test per criterion, against the real app.
- The gate record: per criterion, pass or fail, with failures named.
- The untestable criteria sent back to the spec, with the fix requested.
- The release verdict: shippable or not, with any waivers named, owned, and dated.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The demo showed it working, the suite is extra work | A demo is one path shown once; the suite is every criterion proven, and a release decided on a demo is a release decided on a feeling |
| The criterion is obvious, it does not need a test | An obvious criterion with no test is a criterion that fails silently — the test is what makes obvious stay true |
| One test can cover several criteria, it is faster | A combined test that fails names no broken promise, and the gate cannot say which criterion blocked the release |
| We can waive the failing criterion, it is minor | A waiver needs an owner, a date, and a reason in writing — without them it is a skipped test, and the gate is open |

## Red flags

- A criterion from the spec has no test, or two criteria share one test.
- A test asserts a vague result instead of exact values.
- An untestable criterion was skipped instead of sent back to the spec.
- A test passes with the behaviour it guards broken.
- A failing run was retried until it passed, or a waiver has no owner or date.
- The suite was never run three times from a clean seed.

## Golden run

- **Input:** the loans milestone spec has 8 acceptance criteria, including "borrower Amina Rahman (b-1042) sees her 3 loans totalling ৳245,000, newest first" and "a loan of ৳6,000,000 is refused with error LOAN_ABOVE_LIMIT".
- **Expected output:** 8 automated tests, one per criterion, run against the real app from a clean seed; all 8 green three times in a row; a gate record naming each criterion pass; and a release verdict of shippable.
- **Pass criteria:** every criterion has exactly one test with exact expected values, each test was shown to fail, the suite passed three times from a clean seed, and the gate record cites the run.
- **Cost:** medium — one milestone's criteria, one suite, three runs, local only.
- **Context:** ~1750 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] Every acceptance criterion from the spec is listed and counted.
- [ ] Each criterion has exactly one automated test with exact expected values.
- [ ] Untestable criteria were sent back to the spec, not skipped.
- [ ] Negative criteria are tested with their exact error or empty state.
- [ ] Each test was shown to fail with its behaviour broken.
- [ ] The suite passed three times in a row from a clean seed.
- [ ] The gate record names every criterion pass or fail.
- [ ] The release verdict follows the gate, and any waiver is owned and dated.
