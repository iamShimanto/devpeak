<!--
When to use: when an outside service must push events into this system and each event must be processed exactly once.
When not to use: for endpoints this system calls out to — those are outbound clients, not receivers; for polling a provider, use the cron-job template instead.
-->

# Webhook receiver: <Provider> <Event>

This spec defines one inbound webhook receiver for `<Provider>` events of type `<Event>` — verification, idempotency, retries, and the response contract.

## Endpoint and provider setup

- Method and path: `POST /api/webhooks/<provider>`; the provider is configured to send `<Event>` to this URL.
- The provider sends `<content-type>` with headers `<headers, e.g. <signature-header>>`.
- The receiver must answer quickly (under `<ms>`); slow work goes to a queue job, never into the webhook handler.
- Document the provider's dashboard settings — URL, events subscribed, secret name — in `<where-documented>`.

## Verification

- Verify the signature with `<algorithm>` using the secret stored as `<env-var-name>`; never hard-code the secret.
- Verification uses the raw request body, before any JSON parsing re-serialises it.
- A missing or invalid signature returns `401` and the event is discarded, with no retry and no partial processing.
- Clock skew of up to `<seconds>` is tolerated when the provider sends a timestamp; older messages are rejected.

## Idempotency and duplicate delivery

- The provider's event id is `<id-field>`; store it in `<storage>` before processing starts.
- An event id already seen returns `200` immediately without re-running any side effect.
- Processing must be safe to run twice for the same event id even if the first run crashed mid-way — guard each side effect, e.g. `<example-guard>`.
- Keep seen event ids for `<retention>`; after that, a redelivery is treated as new.

## Processing and retries

- On a valid event: validate the payload, then enqueue `<queue-job-name>` with `<payload-fields>`; do not process inline.
- Payload validation failures return `400` and are not retried by the provider — log them for a human to fix.
- Transient failures inside the job follow the queue-job retry policy; the webhook itself returns `200` once the job is safely queued.
- If enqueueing fails, return `500` so the provider retries; log the failure with the event id.

## Response contract

- `200` means received and accepted (queued); it does not mean the event is fully processed.
- `401` bad signature; `400` malformed or unknown event type; `500` could not accept the event.
- Responses carry no sensitive data and no internal detail — a short JSON body such as `{"received": true}`.
- Never redirect a webhook (`3xx`); providers treat redirects as failures.

## Tests to write

- Valid signed event, bad signature, missing signature, replayed event id, unknown event type, and malformed payload.
- Test that the same event delivered twice causes the side effect exactly once.
- Test that a slow downstream job does not slow the webhook response past `<ms>`.
