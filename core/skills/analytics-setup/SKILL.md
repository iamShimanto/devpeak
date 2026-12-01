---
name: analytics-setup
description: Set up analytics for a product — what is measured, how it is sent, and what is never collected — so decisions are made from numbers, not guesses; use it when a product starts or its numbers stop being trusted.
invoked-by: model
cost: medium
---

## Purpose

A product without analytics is run on opinion. A product with bad
analytics is run on wrong numbers, which is worse. This skill sets
up the measurement properly: what is measured, how each event is
defined, how it is sent, and what is never collected — so the
numbers the team reads are numbers it can trust.

It sets up the wiring and the event definitions, not the analysis —
funnel-analysis and the product-analyst read the numbers this
skill makes true.

## Inputs

- The product: the journeys that matter, and the numbers that
  would change a decision.
- The analytics tool in use, and its privacy rules.
- The events to track, each with its definition and its trigger.

## Steps

1. List the numbers that would change a decision — signups,
   activation, the core action — and nothing else. An event nobody
   acts on is noise.
2. Define each event once: name, trigger, and the properties it
   carries. Two definitions of the same event is two different
   numbers.
3. Wire the events where they happen — server-side where the truth
   lives, client-side only where the server cannot see it — and
   prove each one fires by doing the action and watching it land.
4. Write down what is never collected: passwords, tokens, personal
   data that the product does not need. The privacy line is part
   of the setup, not an afterthought.
5. Check the numbers after a week: do they match reality — the
   database, the support tickets, the sales? A number that does
   not match reality is a broken wire.

## Outputs

- The analytics setup: events defined, wired, and proved.
- The privacy line: what is never collected.
- The check against reality after a week.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will add analytics later." | Later means the first month of behaviour is gone forever. |
| "Client-side is easier." | Client-side is easier and wrong whenever an ad blocker, a bot, or a failed request is involved. |
| "More events is better." | More events is more noise. An event nobody acts on is a cost, not a measurement. |
| "The numbers look right." | Look right is not checked. Reality is the database — compare them. |

## Red flags

- An event with no definition, or two definitions.
- A server-side truth measured client-side.
- Personal data collected without a named need.
- Numbers never compared against reality.

## Golden run

- **Input:** the loans service needs to know signups, first loan
  created, and first loan approved — and nothing else.
- **Expected output:** three events defined once, wired
  server-side, each proved by doing the action and watching it
  land; no personal data collected.
- **Pass criteria:** each event fired and landed; the counts match
  the database after a week; the privacy line is written.
- **Cost:** medium — three events, three proofs, one check.
- **Context:** ~873 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] Every event has one definition and one trigger.
- [ ] Each event was proved by doing the action and watching it land.
- [ ] Server-side truth is measured server-side.
- [ ] What is never collected is written down.
- [ ] The numbers match reality after a week.
