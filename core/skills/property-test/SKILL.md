---
name: property-test
description: Prove a property holds for every generated input — invariants over hundreds of random cases, with the failing case shrunk to its smallest form; use it when an example test passes but the rule behind it is still unproven.
invoked-by: model
cost: medium
---

## Purpose

An example test proves one input behaves. A property test proves the rule behind the behaviour holds for every input the generator can produce: hundreds of random loans, amounts, dates, and rates, each checked against the same invariant. The bugs example tests miss are the ones hiding in the input nobody thought to write down — a zero-month term, an amount one paisa over the limit, a rate that rounds the wrong way. Generated inputs find them because the generator does not share the author's blind spots.

A property is a statement that must stay true, not a single expected answer. "The total repaid is never less than the principal" is a property; "a ৳120,000 loan at 12% flat over 12 months repays ৳134,400" is an example. The property test runs the statement against every generated case, and when a case breaks it, the shrinker reduces it to the smallest input that still fails — the one-line reproduction a human can read.

The neighbours draw the boundary of this skill. unit-test proves chosen examples: one input, one expected output, written by hand. property-test proves the invariant across generated inputs, and an example test is what a shrunk failure becomes once the bug is understood. integration-test proves behaviour across module boundaries — route, service, repository — against a real database; property-test proves a rule inside one unit of logic, and it runs without the database, the network, or the rest of the system.

## Inputs

- The property in plain words: the invariant that must hold for every input.
- The function or module under test, and its spec section.
- The input ranges: valid amounts, rates, terms, dates, and the edges between them.
- A generator for each input, or the library the project uses for one (fast-check, Hypothesis, proptest).
- The seed policy: fixed seed for replay, random seed for discovery, both recorded.

## Steps

1. State the property in one sentence, in plain words, before writing any code. "Monthly instalment times term is never less than the principal" is a property; "the instalment is ৳11,200" is an example. If the sentence needs an example to make sense, the property is not stated yet.
2. List the invariants, not just one: no negative amounts, no negative interest, totals that add up, rounding that never loses a paisa, ordering that never inverts. One property per test; a test asserting five invariants hides which one failed.
3. Choose the generators: amounts from ৳0 to ৳5,000,000 including the boundaries, rates from 0% to 36%, terms from 1 to 60 months, dates across month ends and leap years. Include the edges deliberately — a generator that never produces zero never tests zero.
4. Write the property test: generate a case, run the function, assert every invariant. Run at least 100 cases per property by default, 1,000 for money maths. A property run on 5 cases is an example test with extra steps.
5. Run it and read the failure, if any, through the shrinker: reduce the failing case to the smallest input that still fails, and write that input down. The shrunk case is the bug report.
6. Fix the code at the cause, not the generator. Narrowing the generator to avoid the failing input is the property-test version of weakening a test.
7. Turn the shrunk case into a permanent example test in the unit suite, named for the rule it guards, so the bug stays caught even if the generator changes. Record the seed.
8. Run the property suite, the unit suite, lint, and type checks. Property tests run in CI on a fixed seed for replay, and on a random seed on a schedule, so new inputs keep arriving.

## Outputs

- Property tests: one per invariant, with their generators and case counts.
- The shrunk failing case for every failure found, written as a readable reproduction.
- Example tests derived from shrunk cases, added to the unit suite.
- A seed log: which seed found which failure, so any run can be replayed.
- A note on what the properties do not cover, and what belongs at integration level.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The example tests cover the important cases | The important cases are the ones nobody wrote down — zero terms, boundary amounts, leap-year dates — and only generated inputs reach them |
| Random inputs make failures unreproducible | The seed is recorded and the shrinker reduces the failure to its smallest case, so every failure replays exactly |
| Shrinking takes too long to be worth it | The shrunk case is the bug report; without it the team debugs a 40-field random blob instead of a one-line input |
| Money maths is too exact for random testing | Money maths is exactly where rounding and boundary bugs hide, and the invariants — totals add up, nothing goes negative — are the sharpest checks there are |

## Red flags

- A property test asserts a single expected value instead of an invariant.
- The generator never produces the edges: zero, the maximum, the boundary.
- A failing case was fixed by narrowing the generator instead of fixing the code.
- The run uses fewer than 100 cases, or the case count is never stated.
- No seed is recorded, so a failure cannot be replayed.
- A shrunk failure was fixed but never turned into a permanent example test.

## Golden run

- **Input:** the loan repayment function for borrower Amina Rahman (`b-1042`): principal ৳120,000, annual rate 12%, term 12 months; the property is that 12 monthly instalments sum to at least the principal, interest is never negative, and every amount rounds to whole taka.
- **Expected output:** a property test generating 1,000 random loans (principal ৳0–৳5,000,000, rate 0–36%, term 1–60 months), all invariants holding, plus a shrunk case and a derived example test if any case fails.
- **Pass criteria:** every generated case satisfies every invariant, the generator covers zero and the boundaries, any failure shrinks to a readable case and replays from its recorded seed, and the derived example test is in the unit suite.
- **Cost:** medium — one module, generators, a 1,000-case run, local only, no external calls.
- **Context:** ~1781 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] The property is stated in one plain sentence before any code is written.
- [ ] One property test per invariant, each asserting the rule, not one expected value.
- [ ] Generators cover the full range including zero, the maximum, and the boundaries.
- [ ] At least 100 cases run per property, 1,000 for money maths.
- [ ] Every failure shrinks to the smallest failing input and replays from its recorded seed.
- [ ] The code was fixed at the cause; the generator was never narrowed to hide a failure.
- [ ] Each shrunk failure became a permanent example test in the unit suite.
- [ ] Property tests run in CI on a fixed seed and on a random seed on a schedule.
