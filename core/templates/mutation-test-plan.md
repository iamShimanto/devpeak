<!--
When to use: when one module's tests need mutation testing — the mutants, the bar, and what to do with the survivors.
When not to use: do not use it on a module with weak tests (fix the tests first), and never chase a 100% kill rate on mutants that cannot matter.
-->

# Mutation test plan: <Module name>

This plan defines mutation testing for `<module>`: which mutants are run, the kill bar, and what happens to the survivors.

## Module

- Module: `<path>` — <one line on what it does>.
- Why this module: <e.g. it computes money / it gates access / it is the most-changed file>.
- Existing tests: <the unit test plan for this module, and its current coverage>.
- Tool: <e.g. Stryker / mutmut> — config at `<path>` — command: `<command>`.

## Mutants

| Mutant type | Example | What it proves |
| ----------- | ------- | -------------- |
| <e.g. condition flip> | `<` becomes `<=` | <the boundary test exists> |
| <e.g. operator swap> | `+` becomes `-` | <the arithmetic test checks the value> |
| <e.g. constant change> | `<limit>` becomes `<limit + 1>` | <the limit test checks the exact number> |
| <e.g. return swap> | `true` becomes `false` | <the branch test exists for both sides> |
| <e.g. statement removal> | <a validation call is deleted> | <a test fails without the validation> |

- Mutants are generated from: <the module's code only — dependencies are not mutated>.
- Mutants excluded: <e.g. logging calls, and why they are excluded>.

## The bar

- Kill rate target: <e.g. 90% of mutants killed>.
- Timeout: <e.g. mutants that time out count as killed, and are listed separately>.
- The bar is per module: <a low rate blocks the change; the number is recorded, not hidden>.

## Survivors

- A surviving mutant means: <no test notices the change — either the test is missing or the code does not matter>.
- For each survivor, decide: <add a test that kills it, or delete the code it mutated, or record it as accepted with a reason>.
- Accepted survivors are listed here with their reason — <e.g. "the mutant changes a log message only">.
- Current survivors: <list them, or "none">.

## Run

- Runs: <e.g. on every PR that touches the module, and nightly>.
- Runtime: <e.g. under 10 minutes> — if it grows past that, <split the module or narrow the mutant set>.
- Results are stored: <where, e.g. the CI artefacts for the run>.

## Follow-up

- Owner: <name> — next run: <date>.
- If the kill rate drops below the bar: <the change is not merged until tests are added or survivors are accepted in writing>.
