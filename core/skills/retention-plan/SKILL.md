---
name: retention-plan
description: Write the plan that keeps users coming back — who leaves, when, and what brings them back — from the numbers as they are; use it when users sign up once and never return.
invoked-by: model
cost: medium
---

## Purpose

Getting a user is half the job. Keeping them is the other half,
and it is the half that compounds: a user who returns is worth
more than a user who signs up and leaves. A retention plan names
who leaves, when they leave, and what brings them back — so the
work goes to the moment that matters, not to the loudest request.

This skill writes the plan from the numbers: the cohorts, the
drop-offs, and the actions that correlate with staying.

## Inputs

- The cohorts: users by signup week, and how many are still
  active after 1, 4, and 12 weeks.
- The actions that correlate with staying: what the retained
  users did that the churned ones did not.
- The moments users leave: the step, the silence, the failure.

## Steps

1. Draw the cohorts: for each signup week, the share still active
   after 1, 4, and 12 weeks. A retention plan without cohorts is
   a guess about who leaves.
2. Find the cliff: the week where the most users stop. The cliff
   is where the plan belongs.
3. Compare the retained with the churned: what did the retained
   do in their first week that the churned did not? The difference
   is the behaviour to drive.
4. Name the interventions for the cliff: the nudge, the fix, the
   missing feature — one per cause, each with the cohort it should
   move.
5. Set the bar: the cohort retention the plan must reach, and the
   date it will be judged.

## Outputs

- The retention plan: the cliff, the interventions, and the bar.
- The cohort table it was built from.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Churn is normal." | Normal is a number. The cohort table says whether this churn is normal or a cliff. |
| "Users just lose interest." | Lose interest is a symptom. The cliff says where, and the comparison says why. |
| "We need more features to retain." | More features retain nobody until the cliff is understood. The plan starts at the cliff. |
| "Retention is a later problem." | Later is when the users are gone. Retention is cheapest at the cliff, while they are still here. |

## Red flags

- A plan written without cohorts.
- The cliff named by feeling instead of by week.
- An intervention with no cohort it should move.
- A plan with no bar and no judgement date.

## Golden run

- **Input:** the loans service: 40% of signups are active after
  week 1, 15% after week 4; the cliff is week 2, and retained
  users all created a loan in week 1 while churned users did not.
- **Expected output:** the plan names the week-2 cliff, the
  intervention (drive the first loan in week 1), and the bar
  (week-4 retention to 25% by next quarter).
- **Pass criteria:** cohorts drawn; cliff named by week;
  retained-vs-churned comparison done; bar set.
- **Cost:** medium — one cohort table, one plan.
- **Context:** ~836 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Cohorts are drawn for 1, 4, and 12 weeks.
- [ ] The cliff is named by week.
- [ ] Retained users were compared with churned ones.
- [ ] Each intervention names the cohort it should move.
- [ ] A bar and a judgement date are set.
