<!--
When to use: for one API, to fix the error vocabulary every client must handle — codes, shapes, and which errors may be retried.
When not to use: do not copy the whole list into every endpoint doc; this file is the single source of truth, and endpoints link here.
-->

# Error contract — <API name>

<One or two sentences: the API this covers, and the rule that every error from it follows this contract.>

## Error shape

```json
{
  "error": {
    "code": "<MACHINE_CODE>",
    "message": "<human-readable message>",
    "details": "<optional — field-level detail, never secrets>"
  }
}
```

## Error codes

| Code | HTTP status | Meaning | Retry? |
| ---- | ----------- | ------- | ------ |
| `<CODE>` | <e.g. 400> | <what went wrong> | <No — fix the request> |
| `<CODE>` | <e.g. 401> | <what went wrong> | <No — re-authenticate> |
| `<CODE>` | <e.g. 429> | <what went wrong> | <Yes — after the Retry-After delay> |
| `<CODE>` | <e.g. 500> | <what went wrong> | <Yes — with backoff> |
| `<CODE>` | <e.g. 503> | <what went wrong> | <Yes — with backoff> |

## Retry rules

- Retryable: <which codes, and the backoff — e.g. exponential, max <N> attempts>
- Never retry: <which codes, and why — e.g. a retry would duplicate the action>
- Idempotency: <how a client safely retries a write — e.g. Idempotency-Key header>

## What errors never leak

<What must never appear in an error response: secrets, stack traces, internal hostnames, or another user's data.>
