---
name: error-states
description: Design and build every failure state for one page or feature — no connection, server error, empty data, permission denied, each with a message the user can act on and a retry they can reach; use it when a page or feature can fail in front of a user.
invoked-by: model
cost: low
---

## Purpose

A page that fails badly shows a blank screen, a raw error code, or a spinner that never stops, and the user has no idea what happened or what to do next. Every page can fail — the connection drops, the server errors, the data comes back empty, the user lacks permission. This skill designs and builds every failure state for one page or feature, so each failure answers three questions: what happened, what the user can do about it, and how to try again.

Each failure needs its own state. No connection means the user's network is down; a server error means the service is down and the fix is retrying later; empty data means the request worked and there is nothing to show; permission denied means the user may not see this and retrying will not help. One generic screen for all four lies three times out of four.

The distinction from mobile-error-states matters: mobile-error-states designs every way the native app can fail on the screen — no connection, server error, empty data, crash — with a retry the user can reach, for a phone that loses connection and an app that can crash. This skill is the web version: failure states in the browser, with the framework's error boundaries and the same reachable retry. The distinction from loading-states matters too: loading-states designs what the page shows while loading may yet succeed. This skill designs what the page shows once loading has failed. The two meet at the handover: a loading state that fails must become an error state, visibly, with the retry in reach — never a spinner that spins forever.

## Inputs

- The page or feature, and the spec section describing its failure modes.
- The data it loads and the actions it offers, so each failure names what was lost.
- The API error shape, so each failure can be told apart from the others.
- The project's design system: error styles, retry controls, and message conventions.
- The project's tests and code-review step, so the states are proven before they merge.

## Steps

1. Read the spec for the page. List every way it can fail: no connection, server error, empty data, permission denied, and any the spec names. If a mode is missing from the spec, stop and raise it; do not leave a failure with no state.
2. Give each failure its own state, message, and action. No connection offers a retry; permission denied offers a way back, never a retry that cannot succeed.
3. Write each message in plain words saying what happened and what to do: "The connection dropped — check your network and try again". Never show a raw status code or stack trace.
4. Put a reachable retry on every failure where retrying can help: a button in the failed section, not hidden in a menu. After a retry, show the loading state again until the result is known.
5. Design the empty state as a state, not an absence: name what is empty, say why if the spec knows, and offer the next step — a filter to clear, a first record to create.
6. Keep the rest of the page usable when one part fails: a failed summary must not take down the table beside it, and a failed table must not hide the navigation. Scope each error state to the part that failed.
7. Decide what is logged and what is shown: log the technical detail — status, route, request id — for the team, and show only the plain message to the user. Never log or show a password or session token.
8. Use the framework's error boundary for failures the page cannot catch itself: an unexpected render error shows the page's error state with a retry, not a blank screen the user cannot escape.
9. Write the tests: each failure shows its own state and message, the retry works where it can help and is absent where it cannot, the empty state offers its next step, a failure in one section leaves the rest usable, and the boundary catches a render failure.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the change to code-review with the failure list attached. Do not merge or add the next page's states until the verdict is in.

## Outputs

- One failure state per mode, each with its own message and action.
- Plain messages that say what happened and what to do, with no raw codes shown.
- A reachable retry on every failure where retrying can help, and none where it cannot.
- An empty state that names what is empty and offers the next step.
- Failures scoped to the part that failed, leaving the rest of the page usable.
- Technical detail logged for the team, never shown to the user.
- Passing tests for every failure state, retry, empty state, and the error boundary.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| One generic error screen covers every failure | It lies to the user three times out of four: a permission denial is not a dropped connection |
| A raw error code is enough, technical users understand it | Most users are not technical, and a code says nothing about what to do next |
| The retry can live in the browser refresh button | Refresh loses the user's place and filters; a retry in place keeps them |
| Empty data needs no state, an empty table says it all | An empty table with no explanation looks broken, and offers no next step |
| A failure in one section can take down the whole page | The user then loses the parts that worked, and the failure looks far bigger than it is |

## Red flags

- A failure has no state, or two failures share one generic screen.
- A message shows a raw status code, or says nothing about what to do next.
- A retry is missing where retrying can help, or present where it cannot.
- The empty state is a blank table with no explanation and no next step.
- One failed section takes down the rest of the page.
- Technical detail is shown to the user, or a password or token is logged.
- A failure state was added without a test proving it appears for its failure.

## Golden run

- **Input:** the loans list can fail four ways: the connection drops, the server returns a 500, the list is empty for a new borrower, and a borrower opens a loan they may not view; the API error shape names the failure.
- **Expected output:** four states — no-connection with retry, server error with retry, an empty state naming the empty list and offering a first loan application, and permission denied with a way back — each scoped to its section, technical detail logged, plain message shown.
- **Pass criteria:** every test passes, lint and type checks pass, each failure shows its own state, the retry works for connection and server failures and is absent for permission denied, the empty state offers its next step, and a failed summary leaves the table usable.
- **Cost:** low — one page's failure states and tests, one review handoff.
- **Context:** ~1999 tokens to load the full skill; ~62 tokens descriptions-first.

## Done means

- [ ] Every failure mode in the spec has its own state, with its own message and action.
- [ ] Every message says what happened and what to do, in plain words, with no raw codes.
- [ ] A reachable retry exists on every failure where retrying can help.
- [ ] No retry is offered where retrying cannot succeed, such as permission denied.
- [ ] The empty state names what is empty and offers the next step.
- [ ] A failure is scoped to the part that failed; the rest of the page stays usable.
- [ ] Technical detail is logged for the team and never shown to the user.
- [ ] The error boundary catches render failures with the page's error state.
- [ ] Tests cover every failure state, retry, empty state, and the boundary, and all tests pass.
- [ ] Lint and type checks pass on the new files, and the change has been handed to code-review.
