---
name: model-fallback
description: Design what happens when the model fails — the fallback chain, the degraded answer, and the moment a human is called; use it when an AI feature must keep working when its model does not.
invoked-by: both
cost: high
---

## Purpose

A model fails the way every service fails: it times out, it refuses, it returns something unusable. Model-fallback decides in advance what happens then — the next model in the chain, the degraded answer the user still gets, and the moment a human is called — so a model failure is a worse answer, not a dead feature.

The degraded answer is the design. A feature that shows nothing when the model fails is a feature that fails with it; a feature that shows the last good answer, or a simpler answer, keeps working — and tells the user it is degraded, because a degraded answer presented as a full one is a lie.

## Inputs

- The models in the chain, in order, and what each one costs.
- The degraded answer: what the user gets when every model fails.
- The failure the chain answers: timeout, refusal, unusable output.
- The human call: when the failure escalates instead of degrading.

## Steps

1. List the failure modes from the guardrail-policy template's failure section: timeout, refusal, and unusable output — each with its fallback.
2. Build the chain: the primary model, then the fallback, in order — and the rule for when the chain moves on, which is the failure, not the clock.
3. Design the degraded answer: the last good answer, a simpler answer, or a clear 'not available' — and the label that says it is degraded.
4. Set the human call: the failures that escalate instead of degrading, and what the human is told when they are called.
5. Test every failure mode: a timeout, a refusal, and an unusable output — each one observed, each one landing on its fallback.
6. Record the chain and the tests, so the next failure is met by the design and not by improvisation.

## Outputs

- A fallback chain with the order and the move-on rule.
- A degraded answer, labelled as degraded.
- An escalation rule for the failures that do not degrade.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The model rarely fails, the fallback can wait." | Rarely is not never, and the first failure in front of a user is the one that matters; the chain is designed before the failure, not during it. |
| "A degraded answer is a bad answer, better to show nothing." | Nothing is the worst answer; a degraded answer labelled as degraded is honest, and honesty keeps the user. |
| "The fallback can be the same model retried." | A retry is not a fallback; a fallback is a different model, or a degraded answer, or a human. |

## Red flags

- No fallback chain — a model failure is a dead feature.
- A degraded answer presented as a full one.
- A retry called a fallback.
- No escalation rule — every failure degrades, even the ones that must not.
- A failure mode that was never tested.

## Golden run

- **Input:** A loan-summary feature with a primary model, a cheaper fallback model, and a degraded answer of the last good summary.
- **Expected output:** A chain that moves to the fallback on timeout, serves the last good summary labelled as degraded when both fail, and escalates a refusal to a human.
- **Pass criteria:** The timeout, the refusal, and the unusable output each land on their designed fallback, and the degraded answer is labelled.
- **Cost:** high — chain, degraded answer, escalation, and the three failure tests.
- **Context:** ~980 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Every failure mode has a fallback, and the chain order is written.
- [ ] The degraded answer is labelled as degraded.
- [ ] The failures that escalate are named, with what the human is told.
- [ ] The timeout, the refusal, and the unusable output were each tested.
- [ ] The chain and the tests are recorded.
