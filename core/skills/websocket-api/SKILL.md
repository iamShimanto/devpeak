---
name: websocket-api
description: Build one websocket endpoint — the channel, the messages, and the close — so one client holds a live connection to the server; use it when a feature needs a live connection.
invoked-by: model
cost: medium
---

## Purpose

Some features cannot wait for the next request: a payment status that changes, a loan decision that arrives, a balance that moves while the user watches. This skill builds exactly one websocket endpoint in one run — one channel, the messages that travel on it, and the way the connection closes. One client holds one live connection to the server, and the server pushes updates the moment they happen instead of making the client ask again and again.

A websocket that never closes, accepts any message, or pushes to the wrong client is worse than polling, because the failure is silent: the client sits connected and sees nothing, or sees someone else's data. Every message has a shape, every connection is checked at the door, and every close is clean.

This skill is one endpoint and one channel, nothing more. For the whole realtime system — many channels, presence, scaling across servers, and the choice of transport — use the realtime-setup skill instead; this skill goes deeper on the single endpoint itself — its handshake, its messages, and its close.

## Inputs

- The approved spec, with the channel's purpose, the messages it carries, and who may connect.
- The project's websocket setup: the library in use, how the endpoint is mounted, and how the server runs.
- The data model the endpoint reads or pushes, and which user each message belongs to.
- The project's auth rules, so the connection is checked before any message is sent.
- The service the endpoint belongs to, and the client that will hold the connection open.

## Steps

1. Read the spec for the endpoint. Note the channel's purpose, the messages it carries, and who may connect. If any of those are missing, stop and raise it — do not invent the message shapes while writing the handler.
2. Define the channel in one place: its name, its path, and the handshake that opens it. The handshake checks the caller's auth before the connection is accepted; an unauthenticated connection is refused, never opened and then ignored.
3. Define every message the channel carries: its name, its payload shape, and which direction it travels. A message with no shape is not sent. Write the shapes down where the client and the server can both read them.
4. Validate every incoming message against its shape before acting on it. A message that fails validation is rejected with an error message on the same connection; it never reaches the service layer.
5. Scope every outgoing message to its owner: a message about one user's loan goes only to that user's connection. Never broadcast a message that belongs to one user.
6. Handle the close: a client that disconnects is removed from the channel, its resources are released, and a server shutdown closes open connections cleanly instead of leaving them hanging. Log the close reason where it can be seen.
7. Set the liveness rules and write them down: how often the server checks the connection is alive, what happens when a client goes silent, and how long a dead connection is kept before it is closed.
8. Wire the endpoint into the service: the server pushes an update on the channel the moment the underlying data changes, and the client reconnects with backoff when the connection drops. The client never polls the same data the channel already pushes.
9. Write the tests: the handshake accepts a valid caller and refuses an unauthenticated one, a good message is handled, a bad message is rejected, a message reaches only its owner, and a disconnect cleans up. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
10. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Hand the endpoint to code-review with the message shapes, the liveness rules, and the test results attached. Do not merge, and do not add the next endpoint, until the review verdict is in.

## Outputs

- One websocket endpoint: channel, handshake, messages, and close.
- Written message shapes, shared by the client and the server.
- Auth checked at the handshake, before any message is sent.
- Per-owner scoping: no message reaches a client it does not belong to.
- Liveness rules written down, with a clean close on disconnect and shutdown.
- Passing tests for the endpoint, including refusal, rejection, scoping, and cleanup.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Auth can be checked on the first message, the handshake can stay open | An open connection is already a door; a refused handshake is the only check that cannot be skipped |
| Message shapes can stay in the code, they do not need writing down | A shape only the server knows is a shape the client will guess wrong |
| This channel has one user type, so scoping is not needed | One user type today is two tomorrow; an unscoped broadcast leaks the moment a second type connects |
| The close can be left to the client, the server does not need to handle it | A server that never cleans up holds dead connections until it runs out of room |

## Red flags

- The handshake accepts a connection before checking auth.
- A message reaches the service layer without validation.
- A message about one user is broadcast to every connected client.
- A disconnect leaves the connection registered in the channel.
- A dead connection is kept forever because no liveness check exists.
- The endpoint was added without a test for the unauthenticated handshake.

## Golden run

- **Input:** the spec asks for a loan-status channel: after a user applies for a loan, the client opens one websocket connection; the server pushes a `loan.status` message when the loan moves from pending to approved or rejected, and closes the connection cleanly when the user leaves the page.
- **Expected output:** a websocket endpoint with an auth-checked handshake, a `loan.status` message shape carrying the loan id and the new status, per-owner scoping so a user sees only their own loans, a clean close on disconnect, written liveness rules, and tests covering the handshake, the message, the scoping, and the cleanup.
- **Pass criteria:** every test passes, lint and type checks pass, an unauthenticated handshake is refused, a status change reaches only the loan's owner, and a disconnect leaves no connection registered in the channel.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1946 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The endpoint is defined in one place, with its channel, path, and handshake.
- [ ] The handshake checks auth before the connection is accepted.
- [ ] Every message has a written shape, shared by the client and the server.
- [ ] Incoming messages are validated before they reach the service layer.
- [ ] Outgoing messages are scoped to their owner, never broadcast.
- [ ] Disconnect and shutdown close connections cleanly and release resources.
- [ ] Liveness rules are written down, including what happens to a silent client.
- [ ] Tests cover handshake refusal, bad-message rejection, scoping, and cleanup, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The endpoint has been handed to code-review and not merged before its verdict.
