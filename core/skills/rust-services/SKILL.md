---
name: rust-services
description: Build one Rust service the standard way — modules, handlers, error shape, and graceful shutdown — with a test; use it when the spec calls for a service in Rust.
invoked-by: model
cost: medium
---

## Purpose

A Rust service is a set of modules, a handler layer, one error shape, and a shutdown that finishes what it started — and if any of those is missing, the service is half built. This skill builds exactly one service per run: its modules, its handlers, its error handling, and its shutdown, with a test that proves it behaves. If the spec lists three services, run it three times.

Where this skill overlaps with go-services, it does not repeat it: the shape is the same — thin handlers, services that own the rules, storage that owns the data — and this skill owns the Rust shape of it: ownership, channels, and the error type. One run may call on the other for the shape, but each owns its own language.

## Inputs

- The approved spec section for this service: what it does, what data it needs, and what the callers can do.
- The data the service needs, and where it lives.
- The project's existing modules and conventions, so the new service fits the codebase instead of inventing its own.
- The API contract for the service, if it exposes HTTP routes.

## Steps

1. Read the spec section for the service. Note what it does, what data it needs, and what happens when the data fails or the input is invalid. If the purpose or the data source is unclear, stop and raise it — do not invent a service shape.
2. Decide the modules: what each module owns, and what crosses between them. One module does one job, and its public surface says what that job is.
3. Decide the error shape, in writing, before building: one error type for the service, with context at every boundary. Record the decision so a later reader can tell what a caller sees when something fails.
4. Build the handlers thin: they decode and validate the request, call the service, and encode the result. A handler never queries the database directly.
5. Write the service that owns the business rules, and the storage layer that is the only place that talks to the database.
6. Add graceful shutdown: the service stops accepting requests, waits for in-flight work within a stated timeout, then exits. Handle SIGTERM as well as SIGINT — SIGTERM is the signal process managers and deploy stops send, so a service that only handles SIGINT dies mid-request on every deploy. A service that dies mid-request is a service that loses work.
7. Expose a health endpoint that answers quickly without authentication and leaks no internal detail; the deploy check and the load balancer ask it, not a business endpoint.
8. Write the test for the service, as the rust-testing-specialist defines 'tested': the success case, each error case in the contract, and the shutdown. Run the formatter and the linter, and fix every warning — a warning the team ignores is a warning that will one day be the outage.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the service to code-review with the spec section, the error shape, and the test results attached. Do not merge, and do not start the next service, until the review verdict is in.

## Outputs

- One complete service: its modules, handlers, error shape, and graceful shutdown.
- A written error shape for the service, with the reason.
- A health endpoint the deploy can check.
- A test covering the service's success and error cases and its shutdown, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The handler can query the database, it is faster | A handler that queries the database is a handler nobody can test without the database |
| Errors can be bare, the caller can guess | A bare error with no context is a failure nobody can diagnose |
| Shutdown can be added later | A service that dies mid-request loses work — shutdown is part of the service, not an extra |
| Warnings can be ignored, the code compiles | A warning the team ignores is a warning that will one day be the outage |

## Red flags

- A handler queries the database directly.
- An error is returned with no context.
- The service has no health endpoint, or the health endpoint needs authentication.
- The service dies mid-request instead of shutting down gracefully.
- Warnings are ignored instead of fixed.
- A test was weakened to make it pass.

## Golden run

- **Brief/input:** the spec asks for a service that lists items, creates an item with validation, and returns a 404 for a missing item — with a health endpoint and graceful shutdown.
- **Expected output shape:** modules with a stated owner for their data, thin handlers, one error type with context, a health endpoint, graceful shutdown, and a test covering success, validation failure, 404, and shutdown.
- **Pass criteria:** the routes behave, errors carry context, the health endpoint answers without authentication, shutdown finishes in-flight work on SIGTERM as well as SIGINT, and all tests pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1522 tokens to load the full skill; ~40 tokens descriptions-first.

## Done means

- [ ] The service matches the spec: the right routes, the right data, the right actions.
- [ ] Handlers are thin; business rules live in services; storage is the only place that talks to the database.
- [ ] The error shape is written down, and every error carries context.
- [ ] The health endpoint answers quickly without authentication and leaks no internal detail.
- [ ] Shutdown is graceful: in-flight work finishes within a stated timeout, on SIGTERM as well as SIGINT.
- [ ] The service's test covers success and each error case, and all tests pass.
- [ ] The formatter and the linter pass with no warnings.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The service has been handed to code-review and not merged before its verdict.
