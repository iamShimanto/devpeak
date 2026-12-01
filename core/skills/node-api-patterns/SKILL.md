---
name: node-api-patterns
description: Set up the recurring patterns for one Node API service — project layout, router and middleware shape, shared error shape, request validation, and a health endpoint; use it when a new Node service starts or an existing one needs its patterns made consistent.
invoked-by: model
cost: medium
---

## Purpose

A Node service is not one endpoint — it is the patterns every endpoint shares. This skill sets those patterns up once, for one service, so that every endpoint built afterwards follows them instead of inventing its own: the project layout, the router and middleware shape, the shared error shape, request validation at the boundary, and a health endpoint. One run, one service; if the project has two services, run it twice.

The patterns come before the endpoints. An endpoint built before the error shape exists will fail differently from the ones built after it, and the difference will be found by a caller, not by a test. For building a single endpoint inside an existing service, use the build-api skill instead — this skill is the ground it stands on, not a replacement for it.

## Inputs

- The approved spec, with the service's purpose, its endpoints, and its error cases.
- The project's framework choice — Express or Nest — and the Node version the service runs on.
- The project's agreed error shape, or the decision that this run defines it.
- The data model the service reads and writes.
- The existing endpoints, if the service already has some, so the new patterns match what is already live rather than breaking it.

## Steps

1. Read the spec for the service. Note its endpoints, its error cases, and anything it must not do. If the framework choice or the error shape is undecided, stop and raise it — do not pick a framework while setting up its patterns.
2. Lay out the project: one folder per feature module, each with a route, a service, a repository, a schema, and a test; shared code in one shared folder, not copied between modules. Write the layout down so the next module follows it.
3. Set up the router shape: routes grouped by module, paths declared in one place per module, and a thin route that validates the request, calls the service, and returns the result. A route never queries the database directly and never holds business rules.
4. Set up the middleware in a stated order and write the order down: parsing, authentication, authorisation, validation, then the handler. In Nest, use its guards, pipes, and interceptors; in Express, use middleware functions and the framework's error-handling middleware. Do not mix the two frameworks' patterns.
5. Define the shared error shape: the fields every error response carries, the status code for each failure kind, and the rule that detail goes in the logs while the caller gets a safe message. Write one example error response down.
6. Set up request validation at the boundary: a schema per request, checked before any business logic runs. A request that fails validation never reaches the service.
7. Add the health endpoint: a plain GET that reports the service is up and, where the project needs it, whether its dependencies answer. It returns quickly, needs no authentication, and never leaks internal detail.
8. Add one example module that follows all of the above end to end — route, service, repository, schema, test — so the patterns are proven, not just written down. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the patterns to code-review with the layout, the middleware order, the error shape, and the test results attached. Do not build further endpoints on them until the review verdict is in.

## Outputs

- A project layout for the service, with one module per feature and shared code in one place.
- Router and middleware shape, with the middleware order written down.
- A shared error shape, with one example error response.
- Request validation at the boundary for the example module.
- A working health endpoint.
- One example module that proves the patterns end to end, with passing tests.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The layout is obvious, skip writing it down | If it is not written down, the second module invents its own layout and the service splits in two |
| The error shape can wait until the first endpoint | The first endpoint sets the shape by accident, and every later endpoint has to match an accident |
| Validation can be added per endpoint later | Validation added later is validation added unevenly, and bad input reaches business logic through the gap |
| The health endpoint is a nice-to-have | Without it, the deploy check and the load balancer have nothing honest to ask the service |

## Red flags

- A route contains business rules or builds a query.
- Two modules in the same service use different error shapes.
- Middleware order is not written down, or differs between routes.
- A request reaches a service without passing validation.
- The health endpoint needs authentication or returns internal detail.
- The example module was skipped, so the patterns are unproven.

## Golden run

- **Brief/input:** the spec asks for a new Node service in Express with two endpoints, a shared error shape, and a health endpoint; no patterns exist yet.
- **Expected output shape:** a module-wise layout, a router per module, middleware in a stated order, a shared error shape with one example error response, a schema-validated example module, and a working health endpoint.
- **Pass criteria:** the example module's tests pass, lint and type checks pass, a bad request returns a 400 in the shared error shape, and the health endpoint answers without authentication.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1785 tokens to load the full skill; ~64 tokens descriptions-first.

## Done means

- [ ] The project layout is written down, with one module per feature and shared code in one place.
- [ ] Routes are grouped by module and stay thin; no route queries the database directly.
- [ ] The middleware order is written down and followed by every route.
- [ ] The shared error shape exists, with one example error response, and every failure uses it.
- [ ] All user input is validated by a schema before it reaches the service.
- [ ] The health endpoint answers quickly without authentication and leaks no internal detail.
- [ ] One example module proves the patterns end to end, with passing tests.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; pattern gaps were raised, not hidden.
- [ ] The patterns have been handed to code-review and not built on before its verdict.
