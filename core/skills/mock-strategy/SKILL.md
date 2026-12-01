---
name: mock-strategy
description: Decide which test double goes where — mock, stub, fake, or spy — and where the boundary sits; use it when a test suite's doubles are unclear, leaky, or hiding real behaviour.
invoked-by: both
cost: low
---

## Purpose

Every test that needs something outside the module must decide what stands in for it, and that decision shapes the whole suite. A mock answering with the expected result passes by construction. A stub drifting from the real dependency proves a system that does not exist. A fake never checked against the real thing becomes a second implementation nobody maintains. Mock-strategy makes the choice deliberately, per dependency, and writes down where the boundary sits.

The four doubles are different tools, not synonyms. A stub returns canned answers and the test ignores how it was called. A mock returns canned answers and the test asserts how it was called. A fake is a working implementation with a shortcut inside — an in-memory repository that really stores rows. A spy records calls and lets the real code run. The wrong choice is how a suite ends up asserting call counts instead of outcomes, or passing against a fake that no longer matches the real thing.

The neighbours draw the boundary of this skill. stub-api builds a fake API so a prototype runs standalone before the real API exists; mock-strategy decides the doubles inside tests, where the fake must prove the module, not the prototype. unit-test uses the doubles — mocking dependencies at the boundary, never the module; mock-strategy decides which double each dependency gets and where that boundary sits, so unit tests follow a rule instead of copying a habit.

## Inputs

- The module under test and every dependency it touches: repository, network, clock, queue, file store.
- Each dependency's real behaviour: what it returns, how it fails, what it must never do in a test.
- The existing test suite, to see the current doubles and their drift.
- The contract for each boundary, where one exists.

## Steps

1. List every dependency, one line each: what it is, what the module needs, and what it costs in a test — a database call, a network call, a clock, a random value. An unlisted dependency gets mocked by habit.
2. Sort by what the test must prove. If it must prove the module handles real answers and failures, the double must be thin and honest; if the dependency just needs to be out of the way, the double may be simple.
3. Choose one double per dependency and write the reason in one line:
   - Stub: canned answers, the call never checked — a clock fixed at 2026-12-01, a config reader returning one value.
   - Mock: the test must prove the module called the dependency correctly — the notification service called once with the borrower's phone, never on a failed loan.
   - Fake: a working dependency with a shortcut inside — an in-memory loan repository that really stores and queries rows, so the service logic is tested for real.
   - Spy: the real code runs and the test only records what happened — a logger spy capturing the error message without swallowing it.
4. Draw the boundary: doubles sit at the module's edge — repository interface, HTTP client, queue publisher — never inside the module, never around a private helper.
5. Write the rule for each fake: what it must match in the real implementation, and the check that keeps it honest. An in-memory repository must pass the same read-back tests as the real one; where a contract test exists, the fake must satisfy it.
6. Fix the drift: check every double against the real dependency's current behaviour — shapes, error cases, empty results. Delete doubles duplicating the module, replace mocks returning the expected answer, and replace call-count assertions with outcome assertions.
7. Write the strategy in one page: per dependency, the double, the reason, the boundary, the honesty check for fakes. The next test author follows the page, not the nearest test.
8. Prove the tests still prove something: break one behaviour the doubles guard and watch its test fail. A test staying green was testing the double, not the code.

## Outputs

- The double per dependency — mock, stub, fake, or spy — with a one-line reason.
- The boundary map: where doubles sit, and what is never doubled.
- The honesty check for each fake, and the contract it must satisfy.
- The written strategy page the next test author follows.
- The drift fixes: doubles deleted, replaced, or corrected.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Mock everything, the suite will be fast | A suite of mocks tests the mocks — fast, green, proving nothing about the module's real behaviour |
| The fake and the real thing are the same, no check needed | A fake nobody checks drifts, and the tests prove a system that does not exist |
| Asserting the call count is the same as asserting the outcome | Call counts prove the module talked; outcomes prove it did the right thing — the repayment recorded, not the call made |
| Copying the nearest test's doubles is good enough | The nearest test's doubles were chosen for its module, not yours — the choice is per dependency, with a reason written down |

## Red flags

- A double sits inside the module, around a private helper or an internal call.
- A mock returns the expected answer, so the test passes by construction.
- A fake has no honesty check and has drifted from the real implementation.
- Tests assert call counts where an outcome assertion would prove more.
- The same dependency is doubled differently in two tests, with no reason recorded.
- A test stays green when the behaviour it guards is broken.

## Golden run

- **Input:** the loan service depends on a repository, a notification service, and a clock; 3 of its 14 tests mock the repository to return the expected loan list.
- **Expected output:** a strategy naming a fake in-memory repository (checked against the real read-back tests), a notification mock called once per approved loan for borrower Amina Rahman (b-1042, ৳50,000), a stub clock fixed at 2026-12-01, the 3 repository mocks replaced with the fake, and the boundary map plus the strategy page.
- **Pass criteria:** every dependency has one named double with a reason, no double sits inside the module, the fake passes the real read-back tests, and breaking the service logic fails its test.
- **Cost:** low — one module's dependencies, one strategy page, local only.
- **Context:** ~1779 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] Every dependency is listed with what the module needs from it.
- [ ] Each dependency has one named double — mock, stub, fake, or spy — with a reason.
- [ ] Every double sits at the module boundary, never inside the module.
- [ ] Every fake has an honesty check against the real implementation.
- [ ] Mocks returning the expected answer are replaced with a stub or a fake.
- [ ] Call-count assertions are replaced by outcome assertions where they prove more.
- [ ] The strategy page is written for the next test author.
- [ ] Breaking a guarded behaviour fails its test.
