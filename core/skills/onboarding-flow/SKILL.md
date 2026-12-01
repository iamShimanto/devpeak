---
name: onboarding-flow
description: Design or fix one onboarding flow — the steps from signup to the first success — so a new user reaches value before they leave; use it when signups stall before activation.
invoked-by: both
cost: medium
---

## Purpose

Signup is not activation. A user who signs up and never reaches
the first success is a user lost — and the onboarding flow is what
stands between the two. This skill designs the flow as the shortest
path from signup to value: the steps in order, the friction
removed, and the moment the user first succeeds — because a user
who succeeds once comes back, and a user who stalls leaves.

It designs the flow, not the screens — the screens belong to the
build, but the flow decides what the screens must do.

## Inputs

- The first success: the one action that makes a new user a user.
- The current flow: every step from signup to that success, as it
  is.
- The numbers: where users stop, and how many reach the success.

## Steps

1. Name the first success in one sentence — the action, not the
   account. "Creates their first loan" is a success; "signs up"
   is not.
2. Walk the current flow as a new user, and list every step
   between signup and that success.
3. Remove every step that does not serve the success: the optional
   field, the extra screen, the question that can wait. Each
   removed step is a user who no longer leaves there.
4. Order what is left so the success comes as early as possible,
   and make each step show progress toward it.
5. Measure the flow: how many signups reach the success, and how
   long it takes. A flow without a measurement is a flow nobody
   knows is broken.

## Outputs

- The onboarding flow: steps in order, friction removed, success
  named.
- The measurement: signups reaching the first success, and the
  time it takes.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Users will explore on their own." | Exploring is what users do after they succeed. Before that, they need a path. |
| "We need the profile data first." | Data that can wait must wait. Every field before the success is a user who leaves. |
| "The flow is only three steps." | Three steps with one confusing one is a flow that loses users at that step. |
| "Activation will improve itself." | Activation improves when the flow improves. It does not improve on its own. |

## Red flags

- A first success that is really just signup.
- A step before the success that the success does not need.
- A flow never walked as a new user.
- No measurement of signups reaching the success.

## Golden run

- **Input:** the loans service: 100 signups a week, 20 create a
  first loan; the flow asks for a full profile, a document, and a
  phone verification before the loan form appears.
- **Expected output:** the flow moves the loan form first and the
  profile, document, and verification after the first loan is
  created; the measurement shows more signups reaching it.
- **Pass criteria:** first success named as an action; every
  unnecessary step removed or moved after it; the flow measured.
- **Cost:** medium — one walk-through, one redesign, one measurement.
- **Context:** ~859 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The first success is named as an action, not signup.
- [ ] Every step before it serves it.
- [ ] The flow was walked as a new user.
- [ ] Signups reaching the success are measured.
