---
name: coverage
description: "Measure test coverage for a module and name what is untested: which behaviours have no test that can fail; use it when the team needs to know where the tests are thin."
cost: low
model_tier: default
group: quality
---

## Purpose

Measure test coverage for a module and name what is untested: which behaviours have no test that can fail; use it when the team needs to know where the tests are thin.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:qa-lead | Owns the coverage gate: what must be tested before a change counts as done. |
| 2 | skill:unit-test | Adds the missing tests the coverage run names. |

## Inputs

- The module and its current tests.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: coverage printed — covered behaviours, untested behaviours, and the tests added for the gaps.
```

## Done means

- [ ] Coverage is measured, not estimated.
- [ ] Every untested behaviour is named, not averaged away.
- [ ] The gaps found got tests, or a written reason why not.
