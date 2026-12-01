---
name: funnel-analysis
description: Analyse one funnel — where users enter, where they leave, and what moves them — from the numbers as they are; use it when a number stalls and nobody knows where it leaks.
invoked-by: model
cost: medium
---

## Purpose

A funnel is a story told in numbers: this many arrived, this many
continued, this many finished. When the final number stalls, the
story says where it leaks — and the leak is where the fix belongs.
This skill reads the funnel as it is, finds the step with the
biggest drop, and names what would move it — with the numbers, not
with an opinion about which step looks wrong.

It analyses the funnel; it does not run the experiment that fixes
it — that belongs to experiment-design and the growth-engineer.

## Inputs

- The funnel: the steps, in order, with the numbers at each step.
- The analytics, from analytics-setup — numbers that were proved,
  not guessed.
- The segments that matter: new vs returning, channel, device.

## Steps

1. Write the funnel as a table: each step, the count, and the
   conversion from the step before. A funnel without the counts
   is an opinion.
2. Find the biggest drop — the step where the most users leave,
   in absolute numbers, not just in percentage.
3. Split the drop by segment: is it everyone, or one channel, one
   device, one kind of user? A leak that is really one segment is
   a different fix.
4. Name the most likely cause for that step, from evidence: the
   support tickets at that step, the errors, the time spent.
5. Recommend the one fix to try first, with the number it should
   move — so the experiment that follows has a bar to beat.

## Outputs

- The funnel table, with the biggest drop named.
- The segment split, and the recommended first fix with its bar.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The funnel looks fine." | Looks fine is not a number. The table says where it leaks. |
| "The drop is normal." | Normal is a number too — compare it with last month, not with a feeling. |
| "It is probably the price." | Probably is a guess. The segment split says whether it is the price or the page. |
| "We need more data first." | The funnel is the data. More data is what you collect after the fix, to judge it. |

## Red flags

- A funnel analysed without counts.
- The biggest drop named by percentage instead of by people lost.
- A recommendation with no number it should move.
- Numbers from analytics that were never proved.

## Golden run

- **Input:** the loans funnel: 1,000 visit, 400 sign up, 120
  create a loan, 60 get approved. The signup-to-loan step loses
  280 people; the split shows mobile users leave at twice the
  rate of desktop.
- **Expected output:** the analysis names the signup-to-loan
  step as the biggest drop, shows the mobile split, and
  recommends the mobile loan form fix with a bar.
- **Pass criteria:** table with counts; biggest drop by people
  lost; segment split done; the fix has a number to beat.
- **Cost:** medium — one funnel, one split, one recommendation.
- **Context:** ~835 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The funnel is a table with counts at every step.
- [ ] The biggest drop is named by people lost.
- [ ] The drop is split by segment.
- [ ] The recommended fix has a number it should move.
