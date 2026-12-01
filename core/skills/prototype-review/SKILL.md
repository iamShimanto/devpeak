---
name: prototype-review
description: Review a prototype against the question it was built to answer and give the verdict — KEEP, KILL, or EXTEND — so a prototype never drifts into a product by accident; use it when a prototype is finished and the team must decide what happens to it.
invoked-by: model
cost: medium
---

## Purpose

A prototype is built to answer one question, and its review
asks whether it did. This skill reviews the prototype against
that question — what was learned, what the prototype proves,
what it does not prove — and ends with a verdict: KEEP means
rebuild it properly, KILL means delete it, EXTEND means one
more question, timeboxed.

This is not code-review. code-review reviews production code
for correctness, security, and readability before it merges.
prototype-review reviews a throwaway thing against its
question, and its verdict can be to throw it away. A prototype
that passes code-review is still a prototype.

## Inputs

- The question the prototype was built to answer, and the
  success criteria set before the build.
- The prototype itself, running, with its stub or real data.
- The evidence collected during the build — what was observed,
  not what was hoped.

## Steps

1. Restate the question in one sentence, and read the success
   criteria set before the build. A review that re-reads the
   question after seeing the result is a review that moves the
   goalposts.
2. Check each criterion against the evidence: answered, not
   answered, or answered only partly. An answer with no
   evidence behind it is an opinion.
3. Name what the prototype does not prove: the shortcuts, the
   stubbed parts, the flows nobody tried. A prototype's gaps
   are the most useful thing it produces.
4. Give the verdict: KEEP when the question is answered and the
   thing is worth building properly; KILL when the question is
   answered and the answer is no, or the question no longer
   matters; EXTEND when one more question, named and
   timeboxed, is worth asking before deciding.
5. Record the verdict with its reasons and the next step, so
   the decision survives the meeting. A verdict nobody wrote
   down is a verdict nobody keeps.

## Outputs

- The verdict — KEEP, KILL, or EXTEND — with the evidence for
  each criterion and the gaps the prototype does not cover.
- The next step the verdict implies: the rebuild, the deletion,
  or the one timeboxed extension.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It works, so let us ship it." | A prototype that works is a prototype that answered a question, not a product that passed review. |
| "We spent a week on it, we cannot kill it." | Sunk cost is not a verdict; a week spent learning the answer is no is a week well spent. |
| "Let us extend it a bit more." | Extend without a named question and a timebox is a prototype becoming a product by drift. |
| "The review can wait until after the demo." | A demo without a review is a sales pitch; the review is what stops the pitch from becoming the plan. |

## Red flags

- A verdict with no evidence cited for any criterion.
- KEEP given for a prototype whose question was never answered.
- EXTEND with no named question and no timebox.
- A prototype reviewed against its code quality instead of its question.

## Golden run

- **Input:** the loans landing page prototype asked whether
  users understand the loan offer in under ten seconds; the
  success criterion was five of five viewers naming the rate
  and the term.
- **Expected output:** the review finds four of five viewers
  named both, one named neither, and the verdict is EXTEND —
  one more question, timeboxed to two days, on whether a
  simpler headline fixes the fifth.
- **Pass criteria:** each criterion is judged against evidence;
  the verdict is one of KEEP, KILL, or EXTEND; EXTEND names
  the question and the timebox.
- **Cost:** medium — one prototype, one question, one verdict.
- **Context:** ~1095 tokens to load the full skill; ~61 tokens descriptions-first.

## Done means

- [ ] The question and the pre-set criteria were restated before judging.
- [ ] Every criterion is judged answered, not answered, or partly answered, with evidence.
- [ ] The gaps the prototype does not prove are named.
- [ ] The verdict is KEEP, KILL, or EXTEND — and EXTEND names its question and timebox.
- [ ] The verdict and its reasons are recorded.
