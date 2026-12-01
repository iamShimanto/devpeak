---
name: service-layer
description: Build one service layer — the business rules, the transaction boundary, and the calls to repositories — so routes stay thin and rules live in one place; use it when a feature has rules that belong above the data layer.
invoked-by: model
cost: medium
---

## Purpose

Business rules scattered across routes get copied, drift apart, and contradict each other — and a rule that lives in a route cannot be tested without the route. This skill builds one service layer in one run — the business rules, the transaction boundary, and the calls to repositories — so routes stay thin and rules live in one place. The route parses and renders; the service decides.

This is not repository-pattern. Repository-pattern holds data access: the queries, the persistence, the shape of what is stored and how it is fetched. Service-layer holds business rules: what may happen, in what order, and what must happen together or not at all. The service calls repositories; it never writes a query itself, and a repository never decides a rule.

One run covers one service for one feature. Different features with different rules are separate services, so each rule set stays readable and testable on its own.

## Inputs

- The approved spec, with the feature's business rules stated as rules, not as routes.
- The data model the rules act on, and the repositories that read and write it.
- The transaction needs: which writes must succeed together or fail together.
- The routes that will call the service, and what each one needs back.
- The project's error shape, so domain failures are answered the way the API answers failures.
- The existing services, if any, so this one does not duplicate a rule that already lives elsewhere.

## Steps

1. Read the spec for the feature. List its business rules as plain statements — what may happen, what must not, and in what order. If a rule is missing or vague, stop and raise it — do not invent the rule while writing the service.
2. Define the service boundary: one service per feature or aggregate, with a named operation per rule the spec states. The boundary is written down, so the next feature knows where its rules belong.
3. Keep the routes thin: a route parses the request, calls one service operation, and renders the result. No rule lives in a route, and no route reaches past the service into a repository.
4. Put every rule in the service, in order: check the preconditions first, then apply the change, then return the result. A rule checked after the write is a rule that was not enforced.
5. Define the transaction boundary: the writes that must succeed together or fail together run inside one transaction, owned by the service. A partial write — one record changed and the next one failed — must never be left behind.
6. Call repositories for data access, never the database directly. The service asks a repository for what it needs and tells it what to store; the query itself is the repository's job, not the service's.
7. Return domain failures as named errors — a closed loan, an overpayment, a missing record — and let the error shape decide how each is answered. The service never builds an HTTP response itself.
8. Write the tests with mocked repositories: each rule passes and fails as stated, the transaction rolls back when a later write fails, and the order of operations is the order the spec states. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript and use the `.ts` extension in relative imports.
9. Run the tests, then the project's lint and type checks, on the new files, plus one integration test that runs the service against a real repository. Fix failures in the code, not by weakening the test.
10. Hand the service to code-review with the rule list, the transaction boundary, and the test results attached. Do not merge, and do not add the next service, until the review verdict is in.

## Outputs

- One service, with a named operation per rule the spec states.
- A written rule list, in the order the rules are enforced.
- A transaction boundary covering the writes that must succeed or fail together.
- Thin routes that call the service and never reach into a repository.
- Domain failures returned as named errors, answered through the project's error shape.
- Passing unit tests with mocked repositories, plus one integration test against a real repository.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The rule is small, it can live in the route | A small rule in a route is copied into the next route that needs it, and the two copies drift |
| The service can write its own queries, it is faster | A service that queries owns the data shape too, and the rule and the query can no longer change separately |
| The writes are quick, they do not need a transaction | Quick writes fail too, and a failure between two writes leaves a half-applied change nobody can explain |
| The service can return the HTTP response directly | A service that answers HTTP cannot be reused or tested without HTTP, and the route becomes a pass-through |

## Red flags

- A route contains a business rule, or reaches into a repository.
- The service writes a query instead of calling a repository.
- Two writes that must succeed together run outside one transaction.
- A rule is checked after the write it was meant to guard.
- The service builds an HTTP response instead of returning a domain error.
- A rule exists in code that the spec never states.
- The service was added without a rollback test for its transaction.

## Golden run

- **Input:** the spec for `POST /payments` on the loans API: a payment is accepted only on an open loan, applies to interest first and then to principal, and updates the loan balance in the same transaction as the payment record.
- **Expected output:** one payment service with a named operation, a written rule list in enforcement order, a transaction covering the payment record and the balance update, and a named domain error for a payment on a closed loan.
- **Pass criteria:** every test passes, lint and type checks pass, a valid payment applies interest-first and updates the balance, a payment on a closed loan is rejected, and a failure after the payment record rolls the balance update back.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1800 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] The service has a named operation per rule the spec states.
- [ ] The rule list is written down, in the order the rules are enforced.
- [ ] No rule lives in a route, and no route reaches into a repository.
- [ ] The service calls repositories and never writes a query itself.
- [ ] The writes that must succeed together run inside one transaction.
- [ ] Domain failures are returned as named errors, not as HTTP responses.
- [ ] Tests with mocked repositories cover each rule and the transaction rollback, and all tests pass.
- [ ] One integration test runs the service against a real repository and passes.
- [ ] Lint and type checks pass on the new files.
- [ ] The service has been handed to code-review and not merged before its verdict.
