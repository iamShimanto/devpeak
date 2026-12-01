---
name: fastapi-setup
description: Set up one FastAPI service the standard way — project layout, routers, Pydantic schemas, dependencies, error shape, health endpoint, and a test with the test client; use it when the spec calls for a new FastAPI service or a new feature in one.
invoked-by: model
cost: medium
---

## Purpose

A FastAPI service has one standard shape, and every service in the project follows it: a package layout that separates routers, schemas, services, and data access; Pydantic models that validate at the boundary; dependencies that carry shared setup; one error shape for every failure; a health endpoint; and tests written with the test client from the start. This skill sets up exactly one service, or one feature inside an existing service, per run — if the spec lists three services, run it three times. The layout is the point: a service that follows the standard shape can be picked up by anyone on the team without a guided tour, and a service that invents its own shape cannot.

## Inputs

- The approved spec, with this service's endpoints or this feature's contract: request shapes, response shapes, status codes, and error cases.
- The project's agreed error shape, so this service fails the same way the others do.
- The data model and any services or stores this feature reads or writes.
- The project's Python conventions: package manager, lockfile, type checker, linter, and formatter.
- The existing services, so the new one matches their conventions rather than inventing new ones.

## Steps

1. Read the spec section for this service or feature. Note the endpoints, their request and response shapes, status codes, and every error case. If any of those are missing or contradict each other, stop and raise it — do not invent the missing case.
2. Set up the project layout in an isolated environment: the package with `routers/`, `schemas/`, `services/`, and data-access modules, plus the application factory that creates the app, mounts the routers, and wires the error handlers. Pin the dependencies in the lockfile.
3. Write the Pydantic schemas first: request models with field types, required fields, and validation rules, and response models that say exactly what the caller sees. A request that fails validation never reaches the service.
4. Write the dependencies: the database session, the current user or API key where the spec calls for one, and configuration — each as a dependency the framework injects, never as a module-level global a test cannot replace.
5. Write the service: the business rules — what must be true before the action happens, what side effects follow. The service calls the data layer; it never builds an HTTP response and never touches the request object.
6. Write the routers: thin endpoints grouped by resource, each one validating the request against its schema, calling the service, and returning the contract's status code and shape. Use the project's agreed error shape for every failure, with a safe message for the caller and detail in the logs.
7. Add the health endpoint: a plain `GET /health` that returns the service's status and confirms its dependencies are reachable. It needs no authentication and returns no internals.
8. Write the tests with the test client: one per success case, one for each validation failure, and one for each error case in the contract, plus a test that the health endpoint answers. Tests use dependency overrides for the database and external services, never the live ones.
9. Run the tests, then the project's lint, format, and type checks, on the new files. Fix failures in the code, not by weakening the test. Confirm an async endpoint that does I/O uses an async driver or a threadpool, not a blocking call on the event loop.
10. Hand the service to code-review with the contract and the test results attached. Do not merge, and do not start the next service, until the review verdict is in.

## Outputs

- One complete FastAPI service or feature: layout, schemas, dependencies, service, routers, health endpoint, and tests, following the project's standard shape.
- Passing tests for the service, including validation and error cases, run with the test client.
- Passing lint, format, and type checks on the new files.
- A handoff to code-review, with the contract and the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The layout is overkill for one small service | A small service grows, and a service that starts without the layout never gains one |
| Validation can live in the route for this one | Validation in two places drifts apart, and bad input reaches business logic through the gap |
| The health endpoint can come later | Without it, the deploy has no way to tell a live service from a dead one |
| Tests can use the live database, it is only dev | A test that writes to a shared database fails for the next person and hides real failures |
| The error shape can differ here, it is a special service | Callers handle errors by shape; a special shape is an unhandled error on their side |

## Red flags

- A router contains business rules or queries the database directly.
- A request reaches the service without passing through a Pydantic schema.
- A database session, user, or setting lives in a module-level global instead of a dependency.
- An async endpoint calls a blocking database driver or HTTP client with no threadpool.
- The health endpoint is missing, needs authentication, or leaks internals.
- A test hits the live database or a live external service.
- The error shape differs from the rest of the project.

## Golden run

- **Brief/input:** the spec asks for a small items service with `POST /items` (name required, quantity a non-negative integer) and `GET /items/{id}`, returning 201 on create, 404 for a missing item, and 422 for invalid input, plus a `GET /health` endpoint.
- **Expected output shape:** the standard layout with request and response schemas, a thin router, a service, a health endpoint, and test-client tests covering a successful create and read, a missing item, and an invalid quantity.
- **Pass criteria:** every test passes, lint, format, and type checks pass, and the response for each case matches the contract exactly, including the error shape and the health endpoint's answer.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1850 tokens to load the full skill; ~60 tokens descriptions-first.

## Done means

- [ ] The layout follows the project's standard shape, with routers, schemas, services, and data access separated.
- [ ] Dependencies are pinned in the lockfile and the environment is isolated.
- [ ] Every request is validated by a Pydantic schema before it reaches the service.
- [ ] No router calls the database directly; all data access goes through the service layer.
- [ ] No async endpoint blocks the event loop with a synchronous I/O call.
- [ ] The health endpoint exists, answers without authentication, and leaks no internals.
- [ ] Every error case in the contract has a test, and all tests pass with the test client.
- [ ] Tests use dependency overrides, never the live database or a live external service.
- [ ] Lint, format, and type checks pass on the new files.
- [ ] No test was weakened to make it pass; contract gaps were raised, not hidden.
- [ ] The service has been handed to code-review and not merged before its verdict.
