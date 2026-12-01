<!--
When to use: when one cross-cutting concern — auth, logging, rate limiting, request ids — must run for many routes in a fixed order.
When not to use: for logic that belongs to one endpoint only — put it in that route or service; for a check that needs the request body, validate in the route instead.
-->

# Middleware: <MiddlewareName>

This spec defines one middleware, `<MiddlewareName>` — what it checks or adds, its order in the chain, and its failure behaviour.

## Purpose

- `<MiddlewareName>` exists to `<one-sentence purpose, e.g. attach a request id to every request and its logs>`.
- It runs for `<routes, e.g. all /api/* routes except <exceptions>>`; routes outside that set never see it.
- It does one job; a middleware that checks two unrelated things is split into two.
- It must be fast: its own cost is under `<ms>` per request, and it never calls a slow outside service synchronously.

## What it checks or adds

- On the way in, it `<inbound-action, e.g. reads header <header> and validates it as <rule>>`.
- It adds `<what-it-adds, e.g. request.locals.<field> = <value>>` for downstream handlers to use.
- On the way out, it `<outbound-action, e.g. sets response header <header> to <value>>`.
- It never mutates the request body, and never changes a response body that a handler already built.

## Order in the chain

- The middleware chain for this service runs in this order: `<1. ...>`, `<2. ...>`, `<3. <MiddlewareName>>`, `<4. ...>`.
- `<MiddlewareName>` must run `<before|after>` `<other-middleware>` because `<reason, e.g. it needs the request id that middleware sets>`.
- Moving it in the chain is a behaviour change: update this spec and the tests that pin the order.
- If the chain order is defined in code, the code's order and this spec's order must match exactly.

## Failure behaviour

- When its check fails, it returns `<status>` with `<error-shape>` and stops the chain — the handler never runs.
- When its check cannot run (e.g. `<dependency>` is down), it `<fails-open | fails-closed>`, because `<reason>`, and logs `<log-fields>`.
- It never returns a `500` for a caller error; a caller error is a `4xx` with a message the caller can act on.
- A failure inside the middleware is logged with the request id, the middleware name, and the cause — never silently swallowed.

## Configuration

- Configured by `<env-vars-or-options, e.g. <ENV_VAR> = <meaning>>`; defaults are `<defaults>`.
- Disabling it is `<allowed | not allowed>`; if allowed, disabling is done by `<how>` and logged at startup.
- Different environments use `<differences, e.g. stricter in production, relaxed in development>` — list them, do not leave them implicit.

## Tests to write

- A request that passes, a request that fails the check, and a request to an exempt route.
- The middleware in its exact chain position: a test that fails if another middleware is moved before or after it.
- The dependency-down case, proving the fail-open or fail-closed choice from the failure section.
