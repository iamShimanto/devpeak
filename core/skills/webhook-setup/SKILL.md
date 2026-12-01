---
name: webhook-setup
description: Send webhooks out of a project — signing, delivery, and retries — so other systems learn about events reliably; use it when the spec calls for notifying outside systems.
invoked-by: model
cost: medium
---

## Purpose

Other systems learn about a project through webhooks: a loan is approved, a payment lands, and an outside system must hear about it promptly and trust that the message really came from this project. This skill sets up sending webhooks out of a project in one run — the events, the signing that proves the sender, the delivery, and the retries that make delivery reliable. A webhook that arrives twice, arrives unsigned, or silently never arrives breaks the system on the other end.

The distinction matters: webhook-setup sends webhooks out. It owns the event, the signature, the delivery attempt, and the retry. webhook-consume receives webhooks in: it verifies someone else's signature and acts on their event. Sending and receiving are opposite directions with opposite risks, and one skill must never be used for the other's job.

## Inputs

- The approved spec, with the events the project sends and which outside systems receive each one.
- The data model: the records the events describe, and what each event payload must contain.
- The subscription list: which outside system subscribes to which events, and at which endpoint.
- The project's queue setup, so delivery runs in the background instead of inside a request.
- The signing secret handling, so the secret is stored safely and never committed or logged.
- The project's logging and alerting, so a failing endpoint is visible before the subscriber complains.

## Steps

1. Read the spec for the events. Note each event, what triggers it, who receives it, and what the payload must contain. If a payload field is missing, stop and raise it — do not invent what an outside system needs to act on a loan approval.
2. Define the events in one place: each event has a name, a version, and a payload shape. A payload carries ids and the facts the receiver needs — never a secret, never a whole record the receiver is not allowed to see.
3. Write the signing: every delivery is signed with the subscriber's secret, and the signature travels in a header the receiver can verify. The secret is read from safe storage at delivery time; it is never committed, never logged, and never sent in the payload.
4. Queue every delivery as a background job. The request that triggers the event returns at once; it never waits for an outside endpoint to answer.
5. Set the retry policy and write it down: how many attempts, how long between them, and which responses retry. A delivery that fails for good must stop retrying and be recorded as failed, not retried forever.
6. Make delivery idempotent for the receiver: every event carries a stable delivery id, so a retried delivery is recognisable as the same event, not a second loan approval.
7. Handle a failing endpoint: after the retries are spent, mark the subscription as failing, keep the failed deliveries visible, and alert the team. A dead endpoint must not block deliveries to healthy subscribers.
8. Add the safeguards: a timeout on every delivery attempt, a rate limit per subscriber, and a way to pause one subscription without touching the others.
9. Write the tests: an event is delivered with the right payload and a verifiable signature, a transient failure retries as stated, a permanent failure stops and is recorded, a retried delivery carries the same delivery id, and a failing subscriber does not block a healthy one.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the setup to code-review with the event list, the signing method, and the retry policy attached. Do not merge until the review verdict is in.

## Outputs

- An event list, defined in one place, with a name, version, and payload shape per event.
- Signing on every delivery, with the secret read from safe storage.
- Queued delivery with a written retry policy, including which failures stop retrying.
- A stable delivery id on every event, so retries are recognisable.
- Failing-endpoint handling: failed deliveries recorded, the subscription marked, the team alerted.
- Per-subscriber timeout, rate limit, and pause, so one bad endpoint cannot block the rest.
- Passing tests for delivery, signature, retry, give-up, and duplicate delivery ids.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Signing can come later, the endpoint is trusted | An unsigned webhook is a message anyone can forge; trust without a signature is a guess |
| Delivery can happen inline, it is only one call | A slow endpoint then blocks the request, and an endpoint outage fails the user's action |
| Retries can be unlimited, the endpoint will recover | An endpoint that never recovers is retried forever, and the queue fills with dead deliveries |
| A retry can resend the event as if it were new | The receiver then acts twice on one loan approval, because nothing told it the two were the same |
| One failing subscriber can wait, the others are fine | A shared queue blocked by one dead endpoint delays every subscriber, healthy ones included |

## Red flags

- A delivery goes out unsigned, or the signature cannot be verified by the receiver.
- A delivery happens inside the request instead of in a background job.
- A failed delivery retries forever, or a permanent failure is retried like a transient one.
- A retried delivery carries a new id, so the receiver cannot tell it from a new event.
- A failing endpoint blocks deliveries to healthy subscribers.
- A webhook was added without a test for the give-up case.

## Golden run

- **Input:** the loans API spec asks for a loan-approved webhook: when a loan is approved, the subscribed outside system receives an event with the loan id, the borrower id, and the approved amount, signed, with up to 5 retries on transient failures.
- **Expected output:** a loan-approved event with a versioned payload, a signed delivery to the subscriber's endpoint, a queued delivery with a written retry policy, a stable delivery id, failing-endpoint handling, and tests covering delivery, signature, retry, give-up, and duplicate ids.
- **Pass criteria:** every test passes, lint and type checks pass, the delivered payload carries the right loan id and amount with a verifiable signature, a transient failure retries and then delivers, and a retried delivery carries the same delivery id.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1884 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The events are defined in one place, with a name, version, and payload shape each.
- [ ] Every delivery is signed, and the secret is never committed, logged, or sent in the payload.
- [ ] Every delivery is queued; no request waits for an outside endpoint.
- [ ] The retry policy is written down, including which failures stop retrying.
- [ ] Every event carries a stable delivery id, so a retry is recognisable.
- [ ] A failing endpoint is marked, its failed deliveries are recorded, and the team is alerted.
- [ ] One failing subscriber never blocks deliveries to healthy subscribers.
- [ ] Tests cover delivery, signature, retry, give-up, and duplicate delivery ids, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The setup has been handed to code-review and not merged before its verdict.
