---
name: api-gateway
description: Build the API gateway at the edge — routing, authentication, and limits for all services — so clients hit one door and services stay behind it; use it when more than one service serves one API.
invoked-by: model
cost: medium
---

## Purpose

When more than one service serves one API, clients should not have to know which service lives where. This skill builds exactly one API gateway at the edge in one run — routing, authentication, and limits for all services — so clients hit one door and the services stay behind it. The gateway takes every request, checks it, sends it to the right service, and returns that service's answer.

A gateway that routes by guess sends requests to the wrong service, one that skips auth at the edge lets unauthenticated traffic reach services that trusted the door, and one with no limits lets one client take down every service behind it. Every route is named, every request is checked once at the edge, and every limit is written down before traffic arrives.

This skill is the edge for all services, not middleware inside one service. For the in-process checks inside a single service — logging, parsing, per-route checks — use the middleware skill instead; this skill goes deeper on the edge itself — the routes across services, the auth that guards them all, and the limits that protect them all.

## Inputs

- The approved spec: the services behind the gateway and the routes each owns.
- The service registry: where each service runs, how it is reached, and its health.
- The auth rules, so the gateway checks callers once, at the edge.
- The limits the spec states: per-client rates, request sizes, and timeouts.
- The clients that will call it, and what they expect when a service is down.

## Steps

1. Read the spec for the edge: every service behind it, the routes each owns, and what a client sees when a service is down. If two services claim the same route, stop and raise it — do not let the gateway guess which one answers.
2. Define the route table in one place: each path, the service it goes to, and the methods it allows. A route not in the table does not exist; the gateway answers it not-found, never by forwarding it somewhere hopeful.
3. Put authentication at the edge: the gateway checks the caller's credentials before forwarding anything, and forwards the caller's identity behind it. No service behind it must ever receive an unchecked request.
4. Add the limits and write them down: how many requests a client may make, how large a request may be, and how long the gateway waits. A limit never written down is a limit nobody can explain when a client hits it.
5. Set the failure behaviour per route: when a service is down or too slow, the gateway answers with the agreed error and does not hang the client. A gateway that waits forever takes the client down with the service.
6. Strip and add headers in one place: remove headers a client must not set, add the ones the services need — the caller identity, a request id, and nothing else. A header the client controls is a header the client can forge.
7. Make the gateway observable: every request is logged with its route, service, outcome, and time, and a failing service is visible where the team watches. A gateway nobody can see through is a gateway nobody can debug.
8. Keep the gateway thin: it routes, checks, and limits — no business logic, no data of its own, no copy of a service's rules. A gateway that grows business logic becomes a service nobody owns.
9. Write the tests: each route reaches its own service and no other, an unauthenticated request is refused, a client over its limit is refused with the agreed error, a down service produces the agreed error, and an unknown route answers not-found. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
10. Run the tests, then lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Hand the gateway to code-review with the route table, auth rule, limits, and test results attached. Do not merge, and do not add the next service, until the review verdict is in.

## Outputs

- One API gateway at the edge, with a route table.
- Authentication checked once at the edge, identity forwarded.
- Written limits: per-client rates, request sizes, timeouts.
- Failure behaviour per route: an agreed error when a service is down.
- Header handling in one place: client headers stripped, identity and request id added.
- Request logging with route, service, outcome, and time.
- Passing tests for the gateway, including routing, auth, limits, down-service, and unknown-route cases.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Clients can call each service directly | A client that knows every service breaks every time a service moves |
| Auth can be left to each service, the gateway does not need to check | Auth in every service is auth written many times; one missed check is an open service |
| Limits can be added when abuse happens | Abuse is found by the outage it causes; a limit added after fixes damage already done |
| A little business logic in the gateway is harmless | Logic in the gateway lives in two places, and the two copies drift until they disagree |

## Red flags

- A request reaches a service without the gateway checking auth first.
- A route is forwarded by guess instead of a written route table.
- A client can make unlimited requests or send an unlimited-size body.
- A down service leaves the client hanging with no answer.
- The gateway holds business logic or data of its own.
- The gateway was added without a test for the unauthenticated request.

## Golden run

- **Input:** the spec asks for a gateway for the loans API: the loans service owns loan routes, the payments service owns payment routes, clients call one door; an unauthenticated request is refused at the edge, each client is limited to 100 requests a minute, and a down service answers with the agreed error within 5 seconds.
- **Expected output:** a gateway with a route table sending loan routes to the loans service and payment routes to the payments service, auth checked at the edge with identity forwarded, a 100-per-minute per-client limit, a 5-second service timeout, an agreed down-service error, header handling in one place, request logging, and tests covering routing, auth, limits, down-service, and unknown routes.
- **Pass criteria:** every test passes, lint and type checks pass, each route reaches only its own service, an unauthenticated request never reaches a service, a client over 100 a minute is refused, and a down service answers with the agreed error inside 5 seconds.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1999 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] The gateway is defined in one place, with a route table covering every service; every route names its service and methods, and unknown routes answer not-found.
- [ ] Auth is checked at the edge, before any request is forwarded.
- [ ] Identity and a request id are forwarded; client-controlled headers are stripped.
- [ ] Limits are written down: per-client rates, request sizes, and service timeouts.
- [ ] A down or slow service produces the agreed error without hanging the client.
- [ ] The gateway holds no business logic and no data of its own.
- [ ] Requests are logged with route, service, outcome, and time.
- [ ] Tests cover routing, auth, limits, down-service, and unknown routes, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The gateway has been handed to code-review and not merged before its verdict.
