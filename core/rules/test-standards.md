# Test standards

"Done" has a fixed meaning in this project. A change is not done because the code looks right — it is done when the tests prove it works.

## What "done" means

- A new module ships with tests in the same change. No test, no done.
- Why: untested code is a promise, not a result. The test is what lets the next person change the code without fear.
- Tests must run and pass before the change goes to review. A change handed over with failing or unrun tests goes back, not forward.
- Why: review time is for judgement, not for discovering that the code does not run.

## What to test

- Test the behaviour, not the implementation. A test should still pass after a harmless refactor; if it breaks every time the code is tidied, it is testing the wrong thing.
- Cover the edges: empty input, missing input, invalid input, and the failure of anything the code depends on.
- Why: the happy path is the least likely place for a bug to hide.
- A test that cannot fail is not a test. If you can delete the code it covers and the test still passes, rewrite the test.

## Keeping tests honest

- Do not weaken a test to make a change pass. If the test is right and the code fails it, fix the code.
- Why: a test changed to match broken code stops protecting anything, and nobody notices until the bug reaches users.
- Keep tests fast and independent. A test that depends on another test's leftovers, or on the network, will fail at the worst moment and teach the team to ignore failures.

## Prototype code

- Throwaway prototype code is labelled as a prototype and kept isolated from production code — its own folder, clearly marked, never imported by real features.
- Why: prototype shortcuts are fine for learning, but they become permanent the moment real code depends on them. The label is what stops that from happening silently.
- Prototype code is never merged as if it were finished work. Turning a prototype into real code means rewriting it to these standards, tests included.
