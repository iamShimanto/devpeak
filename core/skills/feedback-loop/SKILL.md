---
name: feedback-loop
description: Build the loop that turns user feedback into decisions — collect it, sort it, act on it, and tell the user what happened; use it when feedback piles up unread or decisions ignore it.
invoked-by: model
cost: medium
---

## Purpose

Feedback that is collected and never read is worse than no
feedback: it teaches users that speaking up changes nothing.
A feedback loop closes the circle — collect it, sort it, act on
the part that matters, and tell the user what happened — so the
next feedback is better, and the user who gave it stays.

This skill builds the loop, not the survey: the channels, the
sorting, the decision, and the reply.

## Inputs

- The feedback that exists: tickets, messages, reviews, and the
  places users complain.
- The decisions feedback should inform: what to build, what to
  fix, what to drop.
- The people who answer: who reads it, who decides, who replies.

## Steps

1. List every channel feedback arrives through, and put them in
   one place. Feedback in five places is feedback in no place.
2. Sort it by what it asks for: a bug, a missing feature, a
   confusion, a compliment. A bug sorted as a feature request is
   a bug that never gets fixed.
3. Decide on the top items in the open, with the evidence
   attached: how many asked, what it costs, what it wins.
4. Act on what was decided, and reply to the people who asked —
   including the ones whose request was refused, with the reason.
   A refused request with a reason keeps the user; a silent one
   loses them.
5. Measure the loop: how much feedback arrives, how fast it is
   sorted, and how much of it changed something.

## Outputs

- The feedback loop: channels, sorting, decision, reply.
- The record of decisions made from feedback, and the replies sent.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We read all the feedback." | Reading is not a loop. A loop ends with a decision and a reply. |
| "We cannot reply to everyone." | A public decision log is a reply to everyone at once. Silence is a reply too — the wrong one. |
| "Feedback is mostly noise." | Noise is unsorted feedback. Sorting is what turns it into signal. |
| "We will act on it later." | Later is when the user has already left, and their feedback with them. |

## Red flags

- Feedback collected in five places and read in none.
- A bug sorted as a feature request.
- A decision made without the feedback that asked for it.
- A refused request with no reply and no reason.

## Golden run

- **Input:** the loans service gets feedback in tickets, email,
  and chat; the top request — a loan search — was asked by 40
  users and never decided on.
- **Expected output:** the loop puts all three channels in one
  place, sorts the search request as a feature, decides to build
  it, and replies to the askers.
- **Pass criteria:** one place for feedback; sorting by kind;
  the top item decided with evidence; replies sent, including
  refusals.
- **Cost:** medium — one channel list, one sort, one decision, replies.
- **Context:** ~837 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] All feedback arrives in one place.
- [ ] It is sorted by what it asks for.
- [ ] The top items are decided with evidence.
- [ ] Replies were sent, including for refusals.
- [ ] The loop itself is measured.
