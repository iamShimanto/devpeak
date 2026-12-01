---
name: mobile-api-client
description: Build the app's API client once — auth, retries, timeouts, and the offline queue — so no screen talks to the network by hand; use it when the app calls an API.
invoked-by: both
cost: medium
---

## Purpose

Every screen that calls the network by hand invents its own auth, its own retry, and its own failure. Mobile-api-client builds one client for the whole app — auth attached once, retries with a limit, a timeout that fails fast, and an offline queue for writes — so a screen asks for data and the client worries about the network.

The client is also where the offline story starts: a write made without a connection goes into the queue, and the queue is what offline-sync drains. A screen that writes directly to the network has no offline story at all.

## Inputs

- The API base URL and the auth scheme — token, and how it refreshes.
- The endpoints the app calls, and which ones are reads and which are writes.
- The retry and timeout rules the project accepts.
- The offline-sync plan, for the writes the queue must hold.

## Steps

1. Write the client from the mobile-api-client template: one place that knows the base URL, attaches auth, and sets the timeout.
2. Add the refresh rule: a 401 refreshes the token once and retries once — then it fails and says so, instead of looping.
3. Add retries for reads only, with a limit and a backoff; writes are never retried blindly, because a retried write can run twice.
4. Send every write through the offline queue when there is no connection, and record the queued write so the user can see it is waiting.
5. Return errors the screens can use: a named failure — no connection, unauthorised, server error — never a raw status code the screen must interpret.
6. Prove the client with a test: a read that retries, a write that queues offline, and a 401 that refreshes once.

## Outputs

- One API client for the whole app, with auth, retry, and timeout.
- Writes queued offline, with the queue visible to the user.
- Named errors every screen can handle the same way.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Each screen can fetch on its own, it is simpler." | Ten screens fetching on their own is ten auth implementations and ten retry policies; one client is the simple version. |
| "Retries are free, just retry everything." | A retried write can charge twice or create twice; reads retry, writes queue, and the difference is the point. |
| "Offline can be handled later." | Offline handled later is a client rewritten later; the queue is in the client from the first write. |

## Red flags

- Screens calling the network directly, bypassing the client.
- A write retried blindly, or a token refresh that loops.
- No timeout — a request that hangs until the user gives up.
- A raw status code handed to a screen to interpret.
- A write made offline that is lost instead of queued.

## Golden run

- **Input:** A loans app with a token-authenticated API: a loans list read, a loan application write, and a token that expires.
- **Expected output:** One client: the read retries with backoff, the write queues when offline, the 401 refreshes once and retries once, and errors are named.
- **Pass criteria:** The read retries, the offline write is queued and visible, the refresh happens once, and the tests pass.
- **Cost:** medium — client, auth refresh, retry rules, offline queue, and tests.
- **Context:** ~970 tokens to load the full skill; ~39 tokens descriptions-first.

## Done means

- [ ] One client serves every screen; no screen calls the network by hand.
- [ ] Reads retry with a limit; writes never retry blindly.
- [ ] A 401 refreshes once, then fails and says so.
- [ ] Offline writes are queued and visible to the user.
- [ ] Errors are named, and every screen handles them the same way.
- [ ] Tests cover retry, queue, and refresh, and they pass.
