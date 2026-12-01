---
name: activation-metric
description: Define and measure the one activation metric — the action that makes a new user a user — so the team optimises for the right number; use it when the team argues about what counts as an active user.
invoked-by: model
cost: medium
---

## Purpose

Every product needs one number that says a new user has become a
user. Without it, the team optimises for signups — and signups are
not users. The activation metric is that number: the one action,
done in the first days, that predicts the user stays. Defining it
is a decision, and measuring it is the discipline that follows.

This skill defines the metric from the evidence and wires its
measurement — it does not choose it by opinion.

## Inputs

- The actions a new user can take in their first days.
- The cohorts: which early actions predict still being active at
  week 4.
- The analytics, from analytics-setup, that can measure it.

## Steps

1. List the actions a new user takes in their first week, with
   the share of users who take each one.
2. For each action, check the cohort: do users who took it stay
   at week 4, and users who did not leave? The action with the
   strongest split is the candidate.
3. Test the candidate against the traps: is it too easy (everyone
   does it, so it predicts nothing), too late (it happens after
   the user already stayed), or gameable (it can be done without
   value)?
4. Define the metric in one sentence: the action, the window, and
   the bar. Write it down where the team can see it, and refuse
   to change it without evidence.
5. Wire the measurement and report the metric every week, with
   the cohort behind it. A metric nobody reads is a metric nobody
   optimises for.

## Outputs

- The activation metric, defined in one sentence with its window.
- The evidence for it: the cohort split that chose it.
- The weekly report that keeps it visible.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Signups are the metric." | Signups are the top of the funnel. Activation is the moment a signup becomes a user — and that is the number that matters. |
| "Any action will do." | Any action will do for a vanity number. The metric must predict staying, or it predicts nothing. |
| "We will know it when we see it." | Knowing it when you see it is how three teams optimise for three different numbers. |
| "It is too early to define." | Too early is exactly when the definition matters — before the team optimises for the wrong thing. |

## Red flags

- A metric chosen by opinion instead of by cohort split.
- A metric everyone passes, so it predicts nothing.
- A metric that happens after the user already stayed.
- A metric defined but never reported.

## Golden run

- **Input:** the loans service: creating a first loan predicts
  week-4 activity strongly; signing up predicts nothing; viewing
  the dashboard happens after staying.
- **Expected output:** the metric is "creates a first loan within
  7 days of signup", with the cohort split as evidence.
- **Pass criteria:** candidate tested against the traps;
  definition in one sentence with window; measurement wired and
  reported.
- **Cost:** medium — one cohort split, one definition.
- **Context:** ~879 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The metric was chosen by cohort split, not opinion.
- [ ] It is defined in one sentence, with a window.
- [ ] It passed the too-easy, too-late, and gameable traps.
- [ ] It is measured and reported weekly.
