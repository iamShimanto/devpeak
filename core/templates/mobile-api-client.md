<!--
When to use: for the app's API client — copy it, name the endpoints, the retry rules, and the offline queue.
When not to use: for an app with no server; an offline-only app needs no client.
-->

# API client — <app>

## Base

- Base URL: <url>
- Auth: <scheme, and how the token refreshes>

## Endpoints

| Endpoint | Read / Write | Retry | Offline |
| --- | --- | --- | --- |
| <endpoint> | <read / write> | <retries with backoff / never> | <queued / refused> |

## Rules

- Reads retry with a limit and a backoff; writes are never retried blindly.
- A 401 refreshes the token once and retries once — then it fails and says so.
- Every write made offline goes into the queue, and the queue is visible.
- Errors are named: <no connection / unauthorised / server error> — never a raw status code.

## Test

- [ ] A read that retries, a write that queues offline, and a 401 that refreshes once.
