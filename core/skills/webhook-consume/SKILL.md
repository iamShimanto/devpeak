---
name: webhook-consume
description: Consume one inbound webhook — verify it, handle it once, and fail safely — so another system's events change this system correctly; use it when a provider or partner sends events.
invoked-by: model
cost: medium
---

## Purpose

A webhook is another system telling yours that something
happened — a payment, a shipment, a change. The failures are
quiet and costly: an event handled twice, an event from a
stranger accepted, an event that arrives out of order and moves
the state backwards. This skill consumes webhooks so each event
is verified, handled once, in order, and safely when it fails.

It consumes one provider's webhooks for one product. It never
trusts an event it did not verify, and never changes state twice
for one event.

## Inputs

- The provider: its events, its signature scheme, and its retry
  behaviour.
- The events this product handles, and what each one must change.
- The idempotency store: where handled event ids live.

## Steps

1. Read the provider's official docs — version-checked — for its
   webhook events and signature scheme, and record the citations.
2. Verify the signature on every event before touching state. An
   unverified event is an order from a stranger, and it is
   refused, with a log line.
3. Record the event id before handling, and skip any event whose
   id is already recorded. A duplicate delivery is the provider
   retrying, not a second event.
4. Handle each event against the current state: an older event
   must not overwrite a newer state. Where order matters, check
   the event's time against the record's time.
5. Answer fast and handle slowly: return 200 as soon as the
   event is accepted, and do the work after. A slow answer is a
   retry, and a retry is a duplicate.

## Outputs

- The webhook consumer: verification, idempotency, ordering,
  fast answers.
- The test evidence: a bad signature refused, a duplicate
  skipped, an out-of-order event handled correctly.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The provider would not send a bad event." | The provider would not. Anyone else on the internet would, and the endpoint is public. |
| "Duplicates are rare." | Duplicates are the retry mechanism. Rare is not never, and never is what the idempotency store is for. |
| "Order does not matter here." | Order matters the first time an old event arrives after a new one and moves the state backwards. |
| "Slow is fine, it still works." | Slow is a retry, and a retry is a duplicate. Fast answers are part of the contract. |

## Red flags

- An event handled before its signature was verified.
- No record of handled event ids.
- An out-of-order event that overwrites newer state.
- A handler that does slow work before answering.
- A failed event with no retry or dead-letter path.

## Golden run

- **Input:** the loans service consumes payment webhooks:
  payment succeeded and payment failed, with the provider's
  signature scheme.
- **Expected output:** a bad signature is refused, a duplicate
  delivery is skipped, an old event does not overwrite a newer
  state, and the answer is fast.
- **Pass criteria:** verification first; idempotency proved;
  ordering proved; fast answer proved.
- **Cost:** medium — one provider, two events, three proofs.
- **Context:** ~917 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Every event's signature is verified before state changes.
- [ ] Handled event ids are recorded; duplicates are skipped.
- [ ] Out-of-order events cannot move state backwards.
- [ ] The answer is fast; the work happens after.
- [ ] Failures have a retry or dead-letter path.
