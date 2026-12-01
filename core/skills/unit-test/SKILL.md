---
name: unit-test
description: Write unit tests for one module — behaviour not implementation, edges and error cases, tests that can fail; use it when a module needs tests or its tests are too weak.
invoked-by: both
cost: low
---

## Purpose

A unit test proves one module does what its callers need, in isolation. It tests behaviour, not implementation: inputs, outputs, error cases, as a caller sees them. A test tied to internals breaks on every refactor and teaches the team to fear the suite. A test tied to behaviour survives refactors and catches the regressions that matter. Unit tests are cheap and fast, which is why they carry most coverage: seconds to run, no database, no network.

## Inputs

- The module under test, and the spec section behind it.
- The module's public behaviour: inputs, outputs, failures.
- The project's test setup, conventions, and agreed error shape.
- The test-engineer agent, which performs this workflow.

## Steps

1. Read the module and its spec. List every promised behaviour: main path, edges, error cases. A behaviour with no test breaks unnoticed.
2. Write one test per behaviour, named for what it proves, not the function it calls. "Rejects an empty title" says what broke; "test validate" says nothing.
3. Test the edges: empty lists, missing records, invalid input, boundary values, zero, largest allowed value.
4. Test every promised error case, with the agreed error shape and status. An untested error case changes silently.
5. Prove each test can fail: run it with the behaviour removed and watch it fail. A test passing with the implementation deleted proves nothing.
6. Keep the module isolated: mock dependencies at the boundary, never the module. A test needing a database or network belongs at integration level.
7. Where `.ts` files run directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so files resolve without a build step.
8. Run the tests, lint, and type checks. Fix failures in the code, never by weakening a test.

## Outputs

- Unit tests for one module: path, edges, error cases.
- Proof that each test can fail, noted briefly.
- A note on what is not tested, and what belongs at integration level.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Happy path covered — edges are unlikely." | Edges are where bugs live: empty lists, missing records, invalid input. |
| "It passes, so it tests something." | A test that cannot fail proves nothing. |
| "Mocking internals is fine, the test passes." | A test tied to internals breaks on every refactor. |

## Red flags

- Only the happy path is tested, with no edge or error case.
- A test is named for the function, not the behaviour.
- A test passes with the implementation deleted.
- Internals are mocked, or the test needs a database.
- A test was weakened to make it pass.

## Golden run

- **Input:** a loan validator must accept a valid loan, reject an empty name, reject a negative amount.
- **Expected output:** three unit tests, one per behaviour, each failing before the fix and passing after; no database or network.
- **Pass criteria:** every behaviour has a test, every test was shown to fail, tests are fast and independent.
- **Cost:** low — one module, local only, no external calls.
- **Context:** ~972 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] One module, one test per behaviour.
- [ ] Happy path, edges, error cases tested.
- [ ] Each test is named for the behaviour it proves.
- [ ] Each test was shown to fail first.
- [ ] Dependencies mocked at the boundary, never the module.
- [ ] No test needs a database or a network call.
- [ ] Erasable TypeScript only, `.ts` in relative imports.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass.
