# Node

Node is the default choice for an API service in DevPeak when the team already works in TypeScript, the service is I/O-bound, and the frontend and backend share types and tooling. A Node service fits request handling, business rules, and background jobs; it is not the choice for CPU-heavy work or for a service whose main job is raw throughput per core.

## When to use it

- The service is an API the frontend calls, with validation, business rules, and database access.
- The work is I/O-bound: waiting on a database, a queue, or another service.
- The team works in TypeScript and wants shared types between frontend and backend.
- The service needs background jobs — email, file generation, calls to other services — that run after the request returns.

## When not to use it

- The service is CPU-bound: heavy computation, image or video processing, or large in-memory transforms. That work belongs in a service built for it, or in a worker the Node service hands the job to.
- The service needs the highest requests-per-core throughput the hardware can give. Measure before choosing; do not assume.
- The team does not know TypeScript. A Node service written in untyped JavaScript drifts faster than one written in typed code.

## Conventions

- **Framework choice.** Express or Nest, decided once per service by the Node specialist and written down. Do not mix the two frameworks' patterns in one service. In Nest, use its built-ins — controllers, providers, guards, pipes, interceptors. In Express, keep routes thin and explicit, with middleware in a stated order.
- **Module-wise layout.** One module per feature, with a route, a service, a repository, a schema, and a test. The route calls the service, the service calls the repository, the repository talks to the database. A route never queries the database directly.
- **Validation at the boundary.** Every request is validated by a schema before any business logic runs. A request that fails validation never reaches the service.
- **One shared error shape.** Every failure returns the same shape, with the correct status code and a safe message for the caller. Detail goes in the logs, never in the response.
- **Queues.** Slow work goes on a queue, never inside the request. The request enqueues a small, plain payload — ids, not whole records — and returns. See the [node-queues](../skills/node-queues/SKILL.md) skill.
- **Testing.** The test is written in the same change as the code. Route tests cover success, validation failure, and each error case. Repository access is mocked at the repository boundary, never the framework. Queue jobs are tested on success, retry, give-up, and a double run that changes nothing the second time.
- **Versions.** The latest stable Node and the latest stable version of each dependency, following the current official docs. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces.

## Setting up a service

Start with the [node-api-patterns](../skills/node-api-patterns/SKILL.md) skill: it sets up the layout, the router and middleware shape, the shared error shape, request validation, and the health endpoint, and proves them with one example module. Build single endpoints afterwards with the [build-api](../skills/build-api/SKILL.md) skill for non-CRUD work or the crud-module skill for plain create/read/update/delete. Add background jobs with the [node-queues](../skills/node-queues/SKILL.md) skill — or the [queue-setup](../skills/queue-setup/SKILL.md) skill for the generic first-time queue setup.

## Deployment notes

- The service reads all config from the environment at startup, validates it once, and fails fast with a clear message when a required value is missing or invalid.
- The service exposes a health endpoint that answers quickly without authentication and leaks no internal detail; the deploy check and the load balancer ask it, not a business endpoint.
- The service shuts down gracefully: it stops accepting new requests and lets in-flight requests finish within a stated timeout.
- Workers run as a separate process from the HTTP server, so a slow job never blocks a request and a deploy can restart one without the other.
- Logs are structured, with a request id on every line that belongs to a request. Never log a secret, a password, or a full token.

## Pitfalls

- **Business rules in routes.** A route that holds business rules cannot be reused by a queue job or tested without HTTP. Rules live in the service.
- **Validation in two places.** Validation split between the route and the service drifts apart, and bad input reaches business logic through the gap.
- **A queue job that is not idempotent.** Queues redeliver; a job that runs twice must change nothing the second time, or a retry becomes a duplicate.
- **Retries with no policy.** A job that retries a hopeless failure forever hides the failure as "still trying". Write the retry policy down, including which failures do not retry.
- **Dependencies added "just in case".** Every dependency is code the team owns the risk of. A new one must earn its place: maintained, small enough to justify, and doing one job well.
- **Stale version memory.** Node and its frameworks move fast; follow the current official docs for the version actually installed, not what you remember from an older one.
