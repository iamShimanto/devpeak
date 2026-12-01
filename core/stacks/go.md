# Go

Go is the choice for a service where the standard library already does most of the job, where the service must be small, fast, and cheap to operate, or where concurrency is the core of the feature. A Go service fits HTTP APIs, workers, and command-line tools; it is not the choice when the team needs the ecosystem of a larger framework, or when the feature is mostly a thin shell over a database with little logic of its own.

## When to use it

- The service is an HTTP API or a worker, and the standard library's net/http, encoding, and database support cover what it needs.
- The service must start fast, use little memory, and ship as one binary.
- The feature's core is concurrency: fetching many things at once, fanning work out to a pool, or streaming results as they arrive.
- The tool being built is a command-line program, where one binary and clear exit codes matter.

## When not to use it

- The team does not know Go and the deadline does not leave room to learn it properly. A Go service written without its idioms — error handling, interfaces, concurrency discipline — is worse than a service in a language the team knows.
- The feature needs a large framework ecosystem the project already relies on elsewhere. Do not rewrite a working Node service in Go for fashion.
- The service is mostly a thin shell over a database with generated code doing the work. Go's strength is the logic in between, not the shell.

## Conventions

- **Standard library first.** Reach for a third-party package only when the standard library cannot do the job cleanly. A new dependency must earn its place: maintained, small enough to justify, and doing one job well.
- **Module layout.** One package per feature, with handlers, services, and storage kept apart. A handler never queries the database directly; the service holds the business rules and the storage layer is the only place that talks to the database.
- **Handlers.** Thin net/http handlers: decode and validate the request, call the service, encode the result. Middleware is plain handler wrappers, composed in a stated order — recovery, logging, authentication, authorisation, then the handler.
- **Errors.** Handle every error where it happens, with context that says what was being attempted. Never swallow an error. One shared error shape for callers, with the correct status code and a safe message; detail goes in the logs.
- **Config.** Read from the environment at startup, validate once, and fail fast with a clear message when a required value is missing or invalid. Never read environment variables deep inside a handler.
- **Concurrency rules.** Every goroutine has a stated owner and a stated end; every piece of shared mutable state has a stated owner, guarded by one mutex or passed by channel. No shared mutable state without a stated owner. Cancellation flows through context. See the [go-concurrency](../skills/go-concurrency/SKILL.md) skill.
- **Testing with the race detector.** Tests are written in the same change as the code, and every test run that touches concurrency runs with the race detector on. A race-detector failure is a bug in the code, not a flaky test.
- **Versions.** The latest stable Go toolchain, declared in go.mod. Keep Go version discipline: the toolchain in go.mod is the one the service is built and tested with, and it moves only by a deliberate decision, never by accident.

## Setting up a service

Start with the [go-services](../skills/go-services/SKILL.md) skill: it sets up the module layout, handlers, middleware, config, graceful shutdown, and health endpoint, and proves them with tests. Add concurrency to one feature at a time with the [go-concurrency](../skills/go-concurrency/SKILL.md) skill — one feature per run, with an owner list, bounds, and a race-detector run.

## Deployment notes

- The service ships as one binary, built from the toolchain pinned in go.mod. The build is reproducible: same module, same toolchain, same binary.
- The service exposes a health endpoint that answers quickly without authentication and leaks no internal detail; the deploy check and the load balancer ask it, not a business endpoint.
- The service shuts down gracefully: it catches the termination signal, stops accepting new requests, waits for in-flight requests to finish within a stated timeout, then exits.
- Workers run as a separate process from the HTTP server, so a slow job never blocks a request and a deploy can restart one without the other.
- Logs are structured, with a request id on every line that belongs to a request. Never log a secret, a password, or a full token.

## Pitfalls

- **A framework added by habit.** A web framework the service does not need is a dependency it carries forever for a job the standard library already does.
- **Goroutines with no owner.** A goroutine that never ends is a leak, and leaks are found by the outage, not by the review.
- **Shared state with no guard.** A map or slice written from two goroutines without a mutex is a crash waiting for load — and the race detector catches it only if it is run.
- **Config read at runtime.** A missing value found deep inside a handler is an error found by a user, not by startup.
- **Errors swallowed or bare.** An error returned with no context tells the caller nothing about what was being attempted, and an error swallowed tells nobody anything.
- **Skipping the race detector.** Tests that pass without it prove nothing about concurrency; run it on every change that touches a goroutine, a channel, or shared state.
