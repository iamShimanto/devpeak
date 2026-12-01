<!--
When to use: when one piece of business logic needs an owner — a service that routes call and repositories feed, with clear boundaries.
When not to use: for a thin pass-through with no rules — call the repository from the route instead; for the HTTP layer itself, use the api-endpoint template.
-->

# Service layer: <Service>

This spec defines one service, `<Service>` — its methods, what each owns, what it never touches, and its errors.

## Purpose and boundaries

- `<Service>` owns `<business-area, e.g. creating and pricing <Resource>>` and nothing else.
- It is called by `<callers, e.g. the <Resource> routes and the <Job> queue job>`; it is never called directly by a page or a client.
- It calls `<repositories-or-services>` for data and `<external-services>` for outside effects; it never calls another service's repository.
- It knows nothing about HTTP: no request, response, status code, cookie, or header appears here.

## Methods

- `<methodName>(<inputs>)` — what it does, in order: `<steps>`; returns `<return-shape>`.
- `<methodName>(<inputs>)` — what it does, in order: `<steps>`; returns `<return-shape>`.
- `<methodName>(<inputs>)` — what it does, in order: `<steps>`; returns `<return-shape>`.
- Each method does one job; a method that grows a second job is split, not extended.
- Methods receive plain data, not framework objects, so they can be tested without starting a server.

## Rules each method enforces

- Before acting, check `<preconditions, e.g. the caller may act on this <Resource>, the <Resource> is in state <state>>`.
- A broken precondition raises `<error-type>`; the route translates it to the status in the error-response spec.
- Business invariants: `<invariant, e.g. <total> always equals the sum of <lines>; a <Resource> never has two active <things>>`.
- Side effects happen in this order: `<order, e.g. validate, write the record, then emit <event>, then notify>`; a failure part-way rolls back per `<transaction-rule>`.

## What it never touches

- Never SQL, never a query builder, never a database client — data access lives in the repository.
- Never an HTTP response, never a redirect, never a cookie — the route owns the transport.
- Never another service's tables; cross-service reads go through that service's methods.
- Never a secret from the environment directly — configuration arrives as a constructor argument.

## Errors

- `<ErrorName>` — when: `<condition>`; the caller sees `<status-and-code>`.
- `<ErrorName>` — when: `<condition>`; the caller sees `<status-and-code>`.
- Unexpected failures propagate as `<error-type>`; the service never swallows an error and returns a success.
- Errors carry `<fields, e.g. a code and the offending id>` so the route can log and translate them without guessing.

## Tests to write

- One test per method on the happy path, one per precondition, and one per invariant.
- Tests use a fake or in-memory repository, never a live database, so they run fast and in isolation.
- Test that a method which fails half-way leaves no partial write behind.
