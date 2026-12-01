<!--
When to use: every time the tdd or unit-test skill plans tests for a feature — copy this plan and fill it in before writing the first test.
When not to use: for a one-line fix with an obvious regression test (write the test directly instead).
-->

# Test plan: <Feature>

This is a plan, not a test file. Fill in each section, then write the tests it names. Delete the guidance notes as you go.

## What is being tested

- Feature: <Feature> — <one sentence: what it does, from the spec>.
- Spec section: <link or section name the tests prove>.

## Test levels

| Level | What it covers | Where it lives |
| --- | --- | --- |
| Unit | <module and behaviour> | <test file> |
| Integration | <modules together, with a real test database> | <test file> |
| End to end | <user journey, seeded data> | <test file> |

## Cases

- Happy path: <the normal flow, step by step>.
- Edges: empty input, missing input, invalid input, and the failure of anything the code depends on.
- Errors: <each error the feature can return, and the test that proves it>.

## Cases that must fail first

- <A test written before the implementation, proving it can fail — delete the code it covers and the test must go red.>

## What is NOT tested here

- <Anything deliberately out of scope, and why — so nobody mistakes an omission for an oversight.>

## Run

- Command: <test command, e.g. pnpm test>.
- Result: <pass/fail count, recorded after the run — a plan without a result is a draft>.
