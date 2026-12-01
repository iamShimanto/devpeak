<!--
When to use: when one API needs a single, consistent error shape that every endpoint returns and every client can rely on.
When not to use: for a one-off error in a single endpoint — fix that endpoint's spec instead; for logging format, use the logging-config template.
-->

# Error response shape: <API>

This spec defines the error response shape for `<API>` — its fields, codes, messages, and which errors are retryable.

## Shape

- Every error response is JSON with exactly these fields: `<fields, e.g. error.code, error.message, error.details, error.request_id>`.
- `code` is a stable machine-readable string such as `<EXAMPLE_CODE>`; it never changes wording between releases.
- `message` is a short human-readable sentence, safe to show to the caller; it never contains a stack trace, SQL, or an internal path.
- `details` holds one entry per broken field, each with `<field>`, `<code>`, and `<message>`; it is omitted when the error is not field-specific.
- `request_id` matches the id in the logs, so support can find the full story from one value.

## Status codes and codes

- `400` `VALIDATION_FAILED` — the request shape or a field value is wrong.
- `401` `UNAUTHENTICATED` — no valid session or token; `403` `FORBIDDEN` — signed in but not allowed.
- `404` `NOT_FOUND` — the resource does not exist or is not visible to the caller.
- `409` `CONFLICT` — a uniqueness or state rule was broken; `422` `UNPROCESSABLE` — valid shape, forbidden state.
- `429` `RATE_LIMITED` — see the rate-limit-spec template; `500` `INTERNAL_ERROR` — something unexpected failed.
- `503` `UNAVAILABLE` — a dependency is down; the client may retry. Never invent a new code without adding it here first.

## Messages

- Messages name what went wrong and what the caller can do: e.g. `"<example-message>"`.
- The same failure always produces the same message; do not vary wording by code path.
- Messages are in `<language>`; field names in messages use the API's field names, not database column names.
- Never echo user input back inside a message without escaping it — a crafted value must not break the JSON or the log.

## Retryable versus not

- Retryable: `429` (after the stated wait), `503`, and network-level failures; retry with backoff, at most `<n>` times.
- Never retry: `400`, `401`, `403`, `404`, `409`, `422` — retrying the same request will fail the same way.
- `500` is retryable once, then the caller must stop and report it; repeated `500`s are a bug, not a flaky network.
- Idempotent requests (safe retries) are marked by `<how, e.g. the Idempotency-Key header>`; non-idempotent ones must not be retried blindly.

## Logging and headers

- Every error is logged with `<log-fields, e.g. request_id, code, status, route, user id if known>` at level `<level>`.
- `500` logs also include the stack trace and the failing operation; the response never does.
- Error responses include the header `<header, e.g. X-Request-Id: <id>>` so the caller can quote it.
- A `429` response includes `Retry-After` in seconds; a `503` may include it when a recovery time is known.

## Tests to write

- One test per code in the table, checking status, code, message, and the exact field set.
- Test that a `500` response contains no stack trace, SQL, or internal path.
- Test that `details` lists every broken field at once, not just the first one found.
