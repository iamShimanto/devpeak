<!--
When to use: when this system pushes data to an outside receiver over HTTP — one contract per webhook, fixing the payload, signing, and retries.
When not to use: do not use it for events inside the system; those are event contracts. This is only for pushes that leave the system.
-->

# Webhook contract — <Webhook name>

<One or two sentences: what triggers this webhook, and who receives it.>

## Trigger

<The event that fires it — e.g. when <entity> changes state to <state> — and how soon after the change it is sent.>

## Endpoint and payload

- Receiver URL: <the URL the receiver registers — e.g. https://<receiver>/webhooks/<name>>
- Method: POST
- Content-Type: application/json

```json
{
  "event": "<event name>",
  "event_id": "<unique id>",
  "sent_at": "<ISO 8601 timestamp>",
  "data": { "<field>": "<type — what it means>" }
}
```

## Signing

<How the receiver verifies the call is really from us — e.g. HMAC-SHA256 over the raw body, in the <header> header, with the shared secret. Include how secrets rotate.>

## Retries

- On failure: <e.g. retry 5 times with exponential backoff over <time>>
- Considered delivered on: <e.g. any 2xx response>
- Dead after: <e.g. all retries exhausted — the event is logged and never re-sent automatically>

## Receiver's obligations

<What the receiver must do: respond within <N> seconds, be idempotent on event_id, never expose the shared secret, and tell us when its URL changes.>
