# End-to-end test standards

End-to-end tests prove the whole system works together, the way a user experiences it. They are the most expensive tests to run and the easiest to misuse, so they stay narrow and deliberate.

## What end-to-end covers

- End-to-end tests cover real user journeys: sign up, place an order, publish a page, complete a checkout. One test follows one journey from the first click to the final confirmation.
- Do not use an end-to-end test for logic that belongs in a unit test. If the behaviour lives in one function, test that function.
- Why: an end-to-end test that checks a calculation takes minutes to run, fails for ten unrelated reasons, and tells you nothing about where the bug is.

## Seeded data

- End-to-end tests run against a fresh, seeded database created for that run. No test depends on data left behind by another test, and no test runs against real user data.
- Why: a test that needs yesterday's leftovers fails the first time it runs alone, and a test that touches real data is one mistake away from emailing a real customer.
- Seed data is small and readable: a named user, one order, one published page. If a test needs a hundred rows to pass, the test is testing the seed, not the feature.

## Flaky tests

- A flaky test — one that passes sometimes and fails sometimes with no code change — is a blocking problem, not background noise. Quarantine it the same day it is found and fix it or delete it.
- Why: one flaky test teaches the whole team to ignore failures, and then a real failure hides behind the shrug.
- Never add a sleep to make a test pass. Wait for the condition the test actually needs: the element, the response, the state change.
- Why: a fixed sleep passes on a fast machine and fails on a slow one. It makes the test slower and flakier at the same time.
