---
name: mutation-test
description: Prove tests can actually catch faults by seeding small mutations into the code and checking the suite kills each one — a mutation score, not a coverage number; use it when passing tests must be proven able to fail.
invoked-by: model
cost: medium
---

## Purpose

A test suite can be green and useless. Tests that assert nothing, tests that pass whatever the code does, tests written after the code to match its current output — all of them pass, and none of them catches a bug. Mutation testing measures what passing tests cannot: it seeds a small fault into the code — flips a comparison, swaps an operator, removes a condition — and runs the suite. If a test fails, the mutant is killed; if the suite stays green, the mutant survived, and the tests have a hole exactly where the mutant sits.

The score is the verdict. A mutation score of 80% killed means four in five seeded faults were caught; the survivors are not statistics, they are a to-do list — each one names the behaviour with no test, or the test that cannot fail. The work is done when the survivors are killed by a new test or written off as equivalent, never when the score is merely reported.

The neighbours draw the boundary of this skill. unit-test writes tests that pass when the behaviour is right; this skill proves those tests can fail when the behaviour is wrong — a passing unit test is the starting point, a killed mutant is the proof. coverage-gate counts lines the suite executed; this skill counts faults the suite caught — a line can be executed by a test that asserts nothing, and coverage calls it covered while mutation calls it untested. A high coverage number with a low mutation score is the signature of a suite that runs code without checking it.

## Inputs

- The module to mutate, and its existing test suite.
- The mutation operators to apply: arithmetic swaps, comparison flips, boolean negation, condition removal, return-value changes.
- The mutation-test plan from core/templates/mutation-test-plan.md.
- The target mutation score, usually 80% killed, agreed before the run.
- The test command that runs the suite fast enough to repeat per mutant.

## Steps

1. Fill in the mutation-test plan: module, operators, target score, and which mutants count as equivalent.
2. Run the suite clean first. A red suite before any mutation makes every result meaningless — fix the suite, then mutate.
3. Generate the mutants one at a time: a single small change per mutant, applied to the module only, never to the tests.
4. Run the suite against each mutant and record killed or survived. A mutant the suite catches is killed; one the suite misses is a survivor with a location.
5. For each survivor, decide: write a test that kills it, or prove it equivalent — a change that cannot alter observable behaviour, such as swapping two identical branches. An equivalent mutant is written off with the reason, not silently dropped.
6. Write the killing test first, watch it fail against the mutant, then watch it pass against the real code. A test that was never seen to fail is the same hole in a new shape.
7. Re-run the full mutation pass after the new tests land, and record the final score in the plan with the survivor list.
8. Keep the run fast enough to repeat: mutate one module per run, run only that module's tests per mutant, and put the full pass in CI on a schedule, not on every commit.

## Outputs

- The mutation-test plan, filled in with module, operators, and target score.
- A mutant-by-mutant result: killed or survived, with the killing test named.
- New tests written for the survivors, each shown to fail against its mutant.
- The equivalent-mutant list, each with its reason for being unkillable.
- The final mutation score, recorded with the run date and the survivor list.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Coverage is 90%, mutation testing adds nothing | Coverage counts lines executed, not faults caught — a test that asserts nothing still covers its lines |
| The surviving mutant could never happen in real code | The mutant is a stand-in for the real bug in the same line; if no test catches the stand-in, no test catches the bug |
| Mutation testing is too slow to be worth it | A slow full pass runs on a schedule; a fast single-module pass runs on demand — slowness is a scoping problem, not a reason to skip the proof |
| Equivalent mutants make the score meaningless | Equivalents are judged one by one with a written reason; a score with its equivalents listed is honest, a score without them is inflated |

## Red flags

- The suite was red before the first mutant ran.
- A survivor was dropped with no test and no equivalence reason.
- A killing test was never shown to fail against its mutant.
- The score is reported with no survivor list attached.
- Mutants were applied to the tests instead of the code.
- The target score was lowered to match the result instead of the tests being strengthened.

## Golden run

- **Input:** the loan interest calculator for borrower Amina Rahman (b-1042): loan L-2041, BDT 250,000 at 12% over 12 months, expected monthly interest BDT 2,500; the suite has 6 unit tests and 94% line coverage.
- **Expected output:** 24 mutants generated (comparison flips, arithmetic swaps, condition removals), 21 killed, 3 survivors, a new test killing each survivor, and a final score of 100% killed with 0 equivalents.
- **Pass criteria:** every survivor gets a killing test shown to fail against its mutant, the final score meets the 80% target, and no mutant was written off without a reason.
- **Cost:** medium — one module, one mutant at a time, local only.
- **Context:** ~1584 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] The mutation-test plan is filled in with module, operators, and target score.
- [ ] The suite was green before the first mutant ran.
- [ ] Every mutant was run one at a time against the suite.
- [ ] Every survivor has a killing test or a written equivalence reason.
- [ ] Each killing test was shown to fail against its mutant.
- [ ] The final score meets the target, with the survivor list recorded.
- [ ] No mutant was applied to the tests, and no target was lowered to fit the result.
- [ ] The run is repeatable: one module, its own tests, a recorded command.
