<!--
When to use: when one endpoint or route group must be protected from too many calls — abuse, a runaway client, or a costly operation.
When not to use: for business quotas like "each plan gets N exports a month" — those are plan limits, not rate limits; for auth failures, use the auth-endpoint template.
-->

# Rate limit: <Endpoint or route group>

This spec defines one rate limit for `<Endpoint or route group>` — the limit, the window, the key, and the response when it is hit.

## Limit and window

- Limit: `<n>` requests per `<window, e.g. 60 seconds>`; the window is `<fixed | sliding>`.
- The limit applies per `<key>` (see below); it is not a global cap on the whole service.
- Burst allowance: `<burst, e.g. none — the limit is hard / up to <n> extra requests in a short burst>`.
- The numbers come from `<basis, e.g. measured normal use is <n> per window; the limit is <multiple> above that>` — not from a guess.

## Key

- The limit key is `<key, e.g. the signed-in user id / the API key / the client IP>`.
- Unauthenticated requests are keyed by `<key>`; a missing key means the request is counted under `<fallback>`, never uncounted.
- The key must not let one caller exhaust another's budget: shared keys (one IP for many users) use `<rule, e.g. the user id when signed in, the IP only when anonymous>`.
- Key material (an IP, a token id) is stored only as `<hashed-or-plain>` and kept for `<retention>`.

## Counting

- Every request to the limited routes counts, including requests that later fail validation — a flood of bad requests is still a flood.
- Requests that the middleware rejects before this limit (e.g. bad signature) `<do | do not>` count; state the choice.
- The counter lives in `<storage, e.g. Redis key <key-format>>` with an expiry equal to the window; a counter store outage `<fails-open | fails-closed>` because `<reason>`.
- Counters are per route group, not per exact URL — query strings do not create separate budgets.

## Response when hit

- Status `429` with the API's error-response shape and code `RATE_LIMITED`.
- Headers: `Retry-After: <seconds>` and `<headers, e.g. X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset>`.
- The body message tells the caller how long to wait, e.g. `"<example-message>"`; it never reveals other callers' usage.
- A limited request performs no work: no database write, no side effect, no queued job — the limit is checked first.

## Exemptions and changes

- Exempt: `<who-is-exempt, e.g. health checks from <source>, the <internal-service> service account>`; nobody else.
- Raising the limit is a config change in `<where>`; lowering it is safe at any time, raising it needs `<approval-or-note>`.
- The limit is visible to callers in `<docs-place>` so a client can plan retries instead of discovering the limit by failing.

## Tests to write

- `<n>` requests pass, the `<n+1>`th returns `429` with `Retry-After` and the limit headers.
- Two different keys do not share a budget; after the window passes, the budget is full again.
- A burst of invalid requests still counts, and a limited request leaves no side effect behind.
