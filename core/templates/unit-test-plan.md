<!--
When to use: when one module needs its unit tests planned — the behaviours, the edges, and what is deliberately not tested.
When not to use: do not use it for tests that cross a module boundary (use the integration test plan), and never plan tests around the implementation instead of the behaviour.
-->

# Unit test plan: <Module name>

This plan covers the unit tests for `<module>` — the behaviours they prove, the edges they hit, and what is deliberately left untested.

## Module

- Module: `<path, e.g. src/services/<name>.ts>` — <one line on what it does>.
- Public surface: <the functions or methods under test>.
- Dependencies: <what is mocked — the database, the clock, the network — and how>.
- Test file: `<path to the test file>` — runner: <e.g. `npm test -- <module>`>.

## Behaviours

| Behaviour | Input | Expected output |
| --------- | ----- | --------------- |
| <e.g. validates a new item> | <valid input> | <accepted, returns the item> |
| <e.g. rejects a bad value> | <input that breaks a rule> | <throws / returns the named error> |
| <e.g. computes a total> | <the inputs> | <the exact result> |

- Each behaviour is one test, named for what it proves — never for the function it calls.

## Edges

- <Empty input: e.g. an empty list, an empty string, a missing field.>
- <Boundary: e.g. exactly at the limit, one over the limit, zero, negative.>
- <Null / undefined: e.g. an optional field left out.>
- <Duplicates: e.g. the same id twice, the same name with different case.>
- <Error paths: e.g. the dependency throws — the module surfaces the error, it does not swallow it.>

## What is not tested

- <e.g. the database layer — covered by the integration test plan for this feature.>
- <e.g. the HTTP layer — covered by the contract test plan.>
- <e.g. framework behaviour — the framework's own tests cover it; we test our use of it.>

## Test data

- Factories: <e.g. `make<Thing>()` in `<test helper path>` — valid by default, overridable per field>.
- No test depends on another test's data; every test builds what it needs.
- Random values are seeded: <a failing run can be replayed with the same seed>.

## Pass bar

- All tests green, and each test fails when the behaviour it proves is broken — verified by <e.g. mutating the code once per behaviour, or the mutation test plan>.
- Coverage target for this module: <e.g. 90% lines, 100% of the behaviours listed above>.
- Owner: <name>, review date: <date>.
