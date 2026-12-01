---
name: contract-test
description: Test an API against its written contract — request and response shapes, status codes, breaking-change detection; use it when an endpoint is added or changed.
invoked-by: model
cost: medium
---

## Purpose

A contract test proves an API does what its written contract promises: the request shape it accepts, the response shape it returns, the status code for each case, and the error shape for each failure. The contract is the agreement between the server and every client that calls it. When the API drifts, clients break — often clients the team never sees. Contract tests catch drift at the moment of change, and breaking changes: renamed, removed, or retyped fields.

## Inputs

- The written API contract: request and response shapes, status codes, error cases.
- The endpoint, on a real test database or faithful test double.
- The previous contract version, to spot breaking changes.
- The test-engineer agent, which performs this workflow.

## Steps

1. Read the contract, not the code. List every field, required or optional, with types; every status code and error case, with its error shape.
2. Write the success test: a request in the contract's shape returns the contract's response shape and status, field by field. Assert strictly.
3. Write one test per error case: invalid input, missing resource, unauthorised access — each returning the agreed error shape with the right status, nothing else leaking through.
4. Check breaking changes against the previous contract: every promised field must still be present with the same type, unless the break is deliberate and versioned.
5. Test the boundaries: empty body, unknown field, wrong type, missing required field — each handled as the contract says.
6. Prove each test can fail: change the response shape and watch it fail.
7. Where `.ts` files run directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so files resolve without a build step.
8. Run the suite, lint, and type checks. Hand results to code-review, noting any deliberate break and its version plan.

## Outputs

- Contract tests for one endpoint: success, every error case, boundary cases.
- A breaking-change report against the previous contract, when one exists.
- A note on any deliberate breaking change, with version and client notice plan.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Code and contract agree — checked by eye." | Code drifts silently; only a test on every change catches it. |
| "Extra fields are harmless." | Strict clients break on unknown fields; extra fields leak unagreed data. |
| "Renaming a field is a small change." | A renamed field breaks every client reading the old name. |

## Red flags

- A field exists in code but not the contract, or the reverse.
- An error case in the contract has no test.
- A field was renamed or removed with no version change.
- A contract test passes against a deliberately wrong response shape.
- The error shape leaks internals.

## Golden run

- **Input:** the contract for creating a loan promises a 201 with the loan object, a 400 for invalid input, and a 404 for an unknown borrower.
- **Expected output:** a success test asserting shape and 201, a 400 test, a 404 test, a boundary test; a clean breaking-change check.
- **Pass criteria:** every case has a test, each shown to fail, no break unreported.
- **Cost:** medium — one endpoint, local only, no external calls.
- **Context:** ~1033 tokens to load the full skill; ~39 tokens descriptions-first.

## Done means

- [ ] Contract read first; code judged against it.
- [ ] Success case asserts full response shape and status.
- [ ] Every error case has a test with the agreed error shape.
- [ ] Boundary cases are tested.
- [ ] Breaking-change check ran against the previous contract.
- [ ] Each test was shown to fail against a wrong shape.
- [ ] Erasable TypeScript only, `.ts` in relative imports.
- [ ] Lint and type checks pass on the new files.
- [ ] Any deliberate break is noted with version and notice plan.
