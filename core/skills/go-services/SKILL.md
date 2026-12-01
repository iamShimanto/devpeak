---
name: go-services
description: Build one Go HTTP service the standard-library-first way — module layout, handler, middleware, config, graceful shutdown, health endpoint, and test; use it when the spec calls for a new Go service or a new feature inside one.
invoked-by: model
cost: medium
---

## Purpose

A Go service is built from the standard library outward: net/http handlers, a ServeMux, middleware as plain handler wrappers, and the server's own shutdown support. This skill builds exactly one Go HTTP service per run — one module layout, one handler set, one middleware order, one config shape, one graceful shutdown, one health endpoint, and the tests that prove them. If the spec lists two services, run it twice.

The point is the discipline: no web framework added by habit, no config read deep inside a handler, no server that drops in-flight work when it stops. A service built this way is small enough to read in one sitting and honest enough to operate — it starts from the environment, answers a health check, and stops cleanly.

## Inputs

- The approved spec, with the service's purpose, its endpoints, and its error cases.
- The project's go.mod: the module path and the Go version the service targets.
- The data model the service reads and writes.
- The deployment shape: how the service is run, and what shutdown behaviour it needs.
- The project's agreed error shape and log shape, or the decision that this run defines them.

## Steps

1. Read the spec for the service. Note its endpoints, its error cases, and anything it must not do. If the module path or the Go version is undecided, stop and raise it — do not lay out a module without knowing what it is called.
2. Set up the module: `go mod init` with the agreed module path, and a go.mod that pins the latest stable Go toolchain. Keep Go version discipline: the toolchain in go.mod is the one the service is built and tested with, and it moves only by a deliberate decision, never by accident.
3. Lay out the packages: one package per feature, with handlers, services, and storage kept apart, and shared code in one shared package. Write the layout down so the next feature follows it.
4. Set up config: read every value from the environment at startup, validate it once, and fail fast with a clear message when a required value is missing or invalid. Never read environment variables deep inside a handler.
5. Write the handlers: one thin handler per endpoint, built on net/http — decode and validate the request, call the service, encode the result. A handler never queries the database directly and never holds business rules.
6. Compose the middleware as plain handler wrappers, in a stated order, and write the order down: recovery, logging, authentication, authorisation, then the handler. Register the routes on the ServeMux, grouped by feature.
7. Define the shared error shape and the structured log shape: the fields every error response carries, the status code for each failure kind, and the rule that detail goes in the logs while the caller gets a safe message.
8. Add the health endpoint: a plain GET that reports the service is up and, where the project needs it, whether its dependencies answer. It returns quickly, needs no authentication, and never leaks internal detail.
9. Wire up graceful shutdown: catch the termination signal, stop accepting new requests, wait for in-flight requests to finish within a stated timeout, then exit.
10. Write the tests: one per success case, one for each validation failure, and one for each error case in the contract, using httptest; plus a test that the server starts from config and shuts down cleanly. Run the tests with the race detector, then run the project's lint and vet checks. Fix failures in the code, not by weakening the test.
11. Hand the service to code-review with the layout, the middleware order, the error shape, and the test results attached. Do not build further features on it until the review verdict is in.

## Outputs

- One Go HTTP service: module layout, handlers, middleware, routes, config, and shutdown.
- A shared error shape and a structured log shape, with one example error response.
- A working health endpoint.
- Graceful shutdown within a stated timeout.
- Passing tests, including handler cases and the shutdown path, run with the race detector.
- Passing lint and vet checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A web framework is faster to set up, skip the standard library | A framework added by habit is a dependency the service carries forever for a job the standard library already does |
| Config can be read where it is needed | Config read in five places is five places that disagree, and a missing value is found at runtime instead of at startup |
| Graceful shutdown can wait until deploy | A server that drops in-flight work on shutdown is a server that fails its users exactly when it restarts |
| The health endpoint is a nice-to-have | Without it, the deploy check and the load balancer have nothing honest to ask the service |

## Red flags

- A handler contains business rules or builds a query.
- A third-party package does a job the standard library already does.
- Config is read inside a handler, or a missing value is found at runtime.
- Middleware order is not written down, or differs between routes.
- The server exits without waiting for in-flight requests.
- A test run skipped the race detector.

## Golden run

- **Brief/input:** the spec asks for a small Go service with one endpoint, `GET /items/{id}`, returning one item or a 404 in the project's error shape, plus a health endpoint.
- **Expected output shape:** a go.mod with the latest stable toolchain, a package layout with handler, service, and storage apart, a thin handler, middleware in a stated order, environment config validated at startup, a health endpoint, graceful shutdown, and tests covering a found item, a missing item, and a bad id.
- **Pass criteria:** every test passes with the race detector on, vet and lint pass, a bad id returns a 400 in the shared error shape, the health endpoint answers without authentication, and the server drains in-flight requests on shutdown.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1836 tokens to load the full skill; ~56 tokens descriptions-first.

## Done means

- [ ] The module is laid out package-wise, with handlers, services, and storage kept apart.
- [ ] go.mod pins the latest stable Go toolchain, and the service is built and tested with it.
- [ ] Config is read from the environment at startup, validated once, and fails fast when invalid.
- [ ] Handlers are thin; no handler queries the database directly or holds business rules.
- [ ] The middleware order is written down and followed by every route.
- [ ] The shared error shape exists and every failure uses it, with safe messages for the caller.
- [ ] The health endpoint answers quickly without authentication and leaks no internal detail.
- [ ] Graceful shutdown drains in-flight requests within the stated timeout.
- [ ] Tests cover success, validation failure, and each error case, and pass with the race detector on.
- [ ] Vet and lint pass on the new files; no test was weakened to make it pass.
- [ ] The service has been handed to code-review and not built on before its verdict.
