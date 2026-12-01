---
name: payment-integrate
description: Integrate one payment provider — charges, refunds, webhooks, and failure handling — with money handled safely and testably; use it when a product takes its first payment or changes provider.
invoked-by: model
cost: high
---

## Purpose

Money is the one integration where a bug is a loss, not an
inconvenience: a double charge, a missed refund, a webhook
treated twice. This skill integrates the provider the safe way —
charges through the provider's idempotent API, webhooks verified
and handled once, refunds tested, and every failure path named
before the first real payment.

It integrates one provider for one product. It never stores card
details, never logs a secret, and never trusts a webhook it did
not verify.

## Inputs

- The provider: its API, its webhook events, and its test mode.
- The flows: charge, refund, subscription change, and failure.
- The money rules: currency, tax, and what happens when a payment
  fails.

## Steps

1. Read the provider's official docs — version-checked — for the
   flows needed, and record the citations. Payment APIs change,
   and memory of last year's API is a bug.
2. Wire the charge through the provider's idempotent call: one
   key per charge, so a retry never charges twice.
3. Wire the webhooks: verify the signature on every event,
   record the event id, and handle each event once. An unverified
   webhook is an order from a stranger.
4. Wire the refund and the failure paths: the declined card, the
   expired card, the failed webhook — each with the message the
   user sees and the state the order ends in.
5. Test in the provider's test mode end to end: charge, refund,
   failed card, duplicate webhook, and a webhook with a bad
   signature — all green before any real money moves.

## Outputs

- The payment integration: charges, refunds, webhooks, failures.
- The test evidence: every flow proved in test mode.
- The money rules, written where the team can find them.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Webhooks are just notifications." | Webhooks are orders to change state. An unverified one is an order from a stranger. |
| "Retries rarely happen." | Rarely is not never, and a retry without idempotency is a double charge. |
| "Test mode is enough to skim." | Test mode is where the failures are found cheaply. Skimming it finds them in production, expensively. |
| "The provider handles all of that." | The provider handles its side. Your side — the order state, the duplicate, the refund — is yours. |

## Red flags

- A charge without an idempotency key.
- A webhook accepted without signature verification.
- A webhook handled without recording its event id.
- A refund or failure path never tested.
- A card number, or a secret, in a log or a test.

## Golden run

- **Input:** the loans service takes its first payment: a
  subscription charge, a refund flow, and the provider's webhooks
  for payment success and failure.
- **Expected output:** charges are idempotent, webhooks are
  verified and handled once, refunds work, and the failed-card
  and bad-signature cases are proved in test mode.
- **Pass criteria:** every flow tested in test mode; no double
  charge on retry; no unverified webhook accepted; no secret in
  any log.
- **Cost:** high — one provider, four flows, full test-mode proof.
- **Context:** ~927 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] Charges carry an idempotency key.
- [ ] Webhooks are signature-verified and handled once.
- [ ] Refunds and every failure path are tested in test mode.
- [ ] No card detail or secret is logged or stored.
- [ ] No real money moved before the test-mode proof.
