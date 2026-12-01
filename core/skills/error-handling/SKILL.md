---
name: error-handling
description: Define one API's error shape — the error codes, the mapping from failures, and the response — so every failure is answered the same way; use it when an endpoint can fail.
invoked-by: model
cost: medium
---

## Purpose

An API that answers one failure with a plain message, another with a stack trace, and a third with silence is impossible to build against. This skill defines one API's error shape in one run — the error codes, the mapping from failures, and the response — so every failure is answered the same way. A client that sees a code knows what happened, and a client that sees a message knows what to do next.

This is not middleware. Middleware is where the handler lives: the pipeline slot that catches a failure on its way out. Error-handling is the error shape and the mapping itself: which failure becomes which code and status, what the response body carries, and what it must never carry. Wiring a catch-all handler without deciding the shape just answers every failure the same wrong way.

One run covers one API. Every endpoint on that API answers failures from the same shape, the same codes, and the same mapping.

## Inputs

- The approved spec, with the endpoints and the failures each one can meet.
- The project's existing error conventions, if any, so this API does not invent a second shape.
- The failure kinds the API can produce: missing records, bad input, conflicts, unauthorised calls, and unexpected faults.
- The logging setup, so server faults leave a trace the team can follow.
- The clients that call the API, and what each one needs to do when a call fails.
- The routes the shape must cover, including the ones that already answer errors their own way.

## Steps

1. Read the spec for the API. List every endpoint and every failure it can meet. If a failure has no agreed answer yet, stop and raise it — do not invent a code while writing the handler.
2. Define the error envelope: the fields every error response carries — a stable machine code, a human message, and nothing else the client did not ask for. One envelope for the whole API, never a different shape per endpoint.
3. Define the code catalogue: one stable code per failure kind, written down with the status that goes with it. Codes are stable words a client can switch on, not sentences that change with each release.
4. Map each failure to its code and status: a missing record to not-found, bad input to a client error, a state conflict to a conflict, an unauthorised call to unauthorised, and an unexpected fault to a server error. The mapping is a table the team can read, not a habit in one handler.
5. Decide what the response never carries: no stack traces, no internals, no database messages, no secrets. A server fault answers with a generic code and a reference the team can look up, and the detail stays in the log.
6. Wire one central handler that owns the shape: every failure on the API passes through it, and no route answers an error on its own. A route that builds its own error response is a second shape waiting to drift.
7. Give every server fault a reference id, logged with the failure and returned in the response, so a client can report "this id failed" and the team can find it.
8. Write the tests: one per failure kind, proving the code, the status, and the envelope, plus a test that an unexpected fault returns the generic code with no internals leaked. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript and use the `.ts` extension in relative imports.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the error shape to code-review with the code catalogue, the mapping table, and the test results attached. Do not merge, and do not add the next endpoint, until the review verdict is in.

## Outputs

- One error envelope, used by every endpoint on the API.
- A code catalogue: one stable code per failure kind, with its status.
- A mapping table from each failure to its code and status.
- One central handler that owns the shape; no route answers errors on its own.
- A reference id on every server fault, logged and returned.
- Passing tests for every failure kind, including a leak check on unexpected faults.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A message is enough, clients can read it | Messages change; a client that switches on a sentence breaks on the next wording fix, and a code is the contract |
| The handler can return whatever the failure carries | Whatever the failure carries is a stack trace or a database message, and both leak internals to strangers |
| Each route can shape its own errors, they know best | Each route shapes them slightly differently, and the API ends up with as many shapes as routes |
| Server faults can stay in the log, the client only needs a status | A client with no reference id cannot report the failure, and the team cannot find it in the log |

## Red flags

- Two endpoints answer the same failure with different codes.
- An error response carries a stack trace or a database message.
- A route builds its own error response instead of using the central handler.
- A code that changes wording between releases, breaking clients that switch on it.
- A server fault with no reference id.
- A failure kind with no entry in the mapping table.
- The shape was added without a test per failure kind.

## Golden run

- **Input:** the loans API must answer its failures one way: a missing loan, a payment on a closed loan, and an unexpected fault, each with its own code and status.
- **Expected output:** one error envelope with a stable code and a human message, a catalogue with `LOAN_NOT_FOUND`, `LOAN_CLOSED`, and a generic server code, a mapping table, one central handler, and a reference id on the server fault.
- **Pass criteria:** every test passes, lint and type checks pass, `GET /loans/:id` for a missing loan returns 404 with `LOAN_NOT_FOUND`, a payment on a closed loan returns 409 with `LOAN_CLOSED`, and an unexpected fault returns a generic 500 code with a reference id and no internals leaked.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1770 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The error envelope is defined and used by every endpoint on the API.
- [ ] The code catalogue has one stable code per failure kind, with its status.
- [ ] The mapping table covers every failure the API can meet.
- [ ] The response never carries stack traces, internals, database messages, or secrets.
- [ ] One central handler owns the shape; no route answers errors on its own.
- [ ] Every server fault carries a reference id, logged and returned.
- [ ] Tests cover every failure kind, and all tests pass.
- [ ] The leak check proves an unexpected fault returns the generic code only.
- [ ] Lint and type checks pass on the new files.
- [ ] The error shape has been handed to code-review and not merged before its verdict.
