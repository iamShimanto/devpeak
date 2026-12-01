---
name: e2e-test
description: Write an end-to-end test for one user journey — seeded data, stable selectors, the real app running, no flaky waits; use it when a journey must be proven from the user's side.
invoked-by: both
cost: medium
---

## Purpose

An end-to-end test proves one user journey works through the real app: the user signs in, does the thing, and sees the outcome — down to the database. Unit and integration tests prove the parts; only a journey test proves the parts were wired together the way the user meets them. One run covers one journey, with seeded data, stable selectors, and waits for the app's state — never a fixed delay.

## Inputs

- The spec for one journey, with acceptance criteria.
- The running app, or the command starting it in test mode.
- The seed data and test accounts the journey needs.
- The e2e-engineer agent, which performs this workflow.

## Steps

1. Read the spec for the one journey: stages in order, start to outcome. If a stage has no clear expected result, clarify first.
2. Set up seed data and a reset before each run. The test must pass on a clean database.
3. Drive the real app, entry point to outcome. Use stable test identifiers for every selector — never visible text, never layout position.
4. Wait for the app's state at every stage. Never wait a fixed number of seconds; a fixed sleep is a flaky test waiting to happen.
5. Assert the outcome the user cares about, and the key stages: the record created, the list showing it, the confirmation.
6. Test the unhappy branch too: invalid input, failed sign-in, empty result — with the error the user sees.
7. Where `.ts` files run directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so files resolve without a build step.
8. Run the test three times. A test failing once in three is flaky: find the cause — race, shared account, missing wait — and fix it.

## Outputs

- An end-to-end test for one journey, driving the real app with seeded data and stable selectors.
- A seed and reset setup making the test repeatable from a clean state.
- A note on coverage and what belongs at a lower level.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "A fixed wait is simpler." | A fixed wait is slow when the app is fast, too short when slow. |
| "Visible text is fine — copy rarely changes." | Copy changes break the test for reasons unrelated to the journey. |
| "One test can cover three journeys." | A combined test that fails names no journey. |

## Red flags

- A fixed sleep is used to wait for the app.
- Selectors use visible text or layout position, not stable test identifiers.
- The test depends on data left over from a previous run.
- The test covers more than one journey.
- A failing run was retried until it passed.

## Golden run

- **Input:** a journey test for creating a loan: sign in, open loans, create one for an existing borrower, see it listed.
- **Expected output:** a test driving the real app through every stage with seeded data, stable selectors, state-based waits; three green runs.
- **Pass criteria:** the test passes three times from a clean seed, and fails if creation is broken.
- **Cost:** medium — one journey, the real app running, local only.
- **Context:** ~971 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] One journey, entry point to outcome.
- [ ] The test drives the real app, not a mock.
- [ ] Seed data set up and reset before each run.
- [ ] Selectors use stable test identifiers only.
- [ ] Every wait is for the app's state, never a fixed delay.
- [ ] User-visible outcome asserted, plus the unhappy branch.
- [ ] The test passed three times from a clean state.
- [ ] Erasable TypeScript only, `.ts` in relative imports.
- [ ] No failing run was hidden by a retry.
