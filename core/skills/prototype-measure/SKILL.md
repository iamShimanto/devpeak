---
name: prototype-measure
description: Measure whether a prototype answered its question — success criteria set before the build, evidence collected during it, verdict after — so the prototype is judged on its question, not on how it looked; use it when a prototype is done and its answer needs proving.
invoked-by: model
cost: medium
---

## Purpose

A prototype is a question with a build attached, and this skill
judges the build against the question. Success criteria are set
before the build starts, evidence is collected while it runs,
and the verdict comes after: the prototype answered its
question, it did not, or it answered it only partly — with the
evidence for each claim.

This is not experiment. experiment runs a controlled
control-vs-variant test to judge a change; prototype-measure
judges one prototype against its original question, with no
control and no variant. And it is not context-measure, which
measures tokens; this skill measures whether the prototype
answered what it was built to ask.

## Inputs

- The question the prototype was built to answer.
- The success criteria set before the build — the bars, in
  numbers where a number fits.
- The evidence collected during the build and the test: what
  was observed, by whom, and when.

## Steps

1. Set the success criteria before the build: the question, the
   bar for answered, and what evidence would count. Criteria
   set after the build are criteria set to match the build.
2. Collect evidence while the prototype runs: observations,
   timings, quotes, and counts — dated, and tied to the
   criterion they speak to. Evidence collected from memory
   after the fact is a story, not evidence.
3. Compare each criterion to its evidence: answered, not
   answered, or partly answered. A criterion with no evidence
   is a criterion unjudged, not a criterion passed.
4. Write the verdict: the question answered, not answered, or
   partly answered, with the evidence for each criterion and
   the gaps where evidence is missing.
5. Hand the verdict to prototype-review, which turns it into
   the KEEP, KILL, or EXTEND decision. Measuring is not
   deciding; the verdict is the input, not the decision.

## Outputs

- The measurement: each pre-set criterion judged against its
  evidence.
- The verdict on the question, with the gaps where evidence is
  missing.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We know it worked, we saw it." | Saw it is not evidence; without criteria and records, two watchers remember two different demos. |
| "The criteria can be written now, after the build." | Criteria written after the build are written to fit the build, and every build passes its own criteria. |
| "One good reaction is enough." | One reaction is a data point of one; a verdict needs the criterion and the count behind it. |
| "The verdict is obvious, skip the write-up." | An obvious verdict with no write-up is a verdict nobody can check, challenge, or reuse. |

## Red flags

- Success criteria written after the prototype was built.
- A criterion judged with no evidence behind it.
- A verdict that claims the question answered with a sample of one.
- A measurement that judges the prototype's polish instead of its question.

## Golden run

- **Input:** the loans landing page prototype set its criterion
  before the build: five of five viewers name the rate and the
  term in under ten seconds; evidence is five timed viewings.
- **Expected output:** the measurement judges the criterion
  partly answered — four of five named both in time, one named
  neither — and the verdict is partly answered, with the gap
  named.
- **Pass criteria:** criteria were set before the build; each
  criterion is judged against dated evidence; the verdict names
  the gap.
- **Cost:** medium — one question, one measurement, one verdict.
- **Context:** ~1073 tokens to load the full skill; ~66 tokens descriptions-first.

## Done means

- [ ] The success criteria were set before the build started.
- [ ] Evidence was collected during the run, dated and tied to its criterion.
- [ ] Every criterion is judged answered, not answered, or partly answered.
- [ ] The verdict states the question's answer and names the evidence gaps.
- [ ] The verdict was handed to prototype-review for the decision.
