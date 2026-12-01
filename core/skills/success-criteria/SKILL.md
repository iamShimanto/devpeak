---
name: success-criteria
description: Make the goal measurable — three to five criteria, each with a number, a measurement, and a deadline; use it before the brief is approved, so done is a measurement, not an opinion.
invoked-by: both
cost: medium
---

## Purpose

A goal without a measurement is an opinion with a budget: at the end, one person says it worked and another says it did not, and there is no number to settle it. Success criteria are the measurements agreed before the work starts — three to five of them, each with a number, a way of measuring it, and a deadline — so done is a reading, not a debate. They are written before the brief is approved, because criteria written after the build are fitted to what was built, not to what was wanted.

The neighbours draw the boundary of this skill. spec-writer writes acceptance criteria for one feature; success-criteria are for the whole goal, and one goal's criteria are served by many features' acceptance. feasibility asks whether the goal can be built at all; the criteria say what counts as built well, and they are written only once feasibility says it can be built. And project-brief states the goal; the criteria make the goal measurable, and the brief is not approved until they are in it. When the question is whether one feature is done, use the spec's acceptance criteria instead.

## Inputs

- The goal, from discovery or from the user, before it is a brief.
- Who decides success, and what they would accept as proof.
- How each criterion can be measured — the number, the source, the method.
- The deadline each criterion must be met by.

## Steps

1. Ask the user what would make them say the goal worked — in their words, before any numbers.
2. Turn each answer into a criterion with a number: not "borrowers like statements" but "8 in 10 borrowers open their statement within 7 days".
3. For each criterion, write how it is measured: the source of the number, and who measures it.
4. Give each criterion a deadline: the date by which the number must hold.
5. Keep three to five criteria. More than five measures everything and decides nothing.
6. Check the criteria against feasibility: a criterion that cannot be measured, or cannot be met, is not a criterion — it is a wish, and it must be rewritten or dropped.
7. Put the criteria in the brief, and get the brief approved with them in it. Criteria added after approval are not the agreement.

## Outputs

- Three to five criteria, each with a number, a measurement, and a deadline.
- The dropped wishes, with why they were not criteria.
- The brief, carrying the criteria it will be judged against.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Success is obvious, it does not need measuring | Obvious success is obvious only to the person saying it — the other person in the room disagrees, and there is no number to settle it |
| Numbers can be added after the build | Numbers added after the build are fitted to what was built; the criteria must judge the build, not describe it |
| Five criteria are too few for a big goal | Five criteria decide; fifteen criteria are a report nobody reads, and the goal is judged by whichever one is convenient |
| A criterion without a deadline is still a criterion | Without a deadline it is a hope — it can always be met later, which means it is never tested |

## Red flags

- A criterion has no number.
- A criterion has no measurement — nobody knows where the number comes from.
- A criterion has no deadline.
- More than five criteria, so no one of them decides.
- A criterion was added to the brief after it was approved.
- A criterion cannot be measured or cannot be met, and it stayed anyway.

## Golden run

- **Input:** the goal for monthly statements in the loans app: borrowers should get a correct statement every month without asking support.
- **Expected output:** three to five criteria, each with a number, a measurement, and a deadline, in the brief.
- **Pass criteria:** every criterion has a number, a named measurement source, and a deadline; there are at most five; and the brief carries them before approval.
- **Cost:** medium — a written set of measurements, no code.
- **Context:** ~1174 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] Three to five criteria are written.
- [ ] Every criterion has a number.
- [ ] Every criterion names its measurement: source and method.
- [ ] Every criterion has a deadline.
- [ ] Criteria that cannot be measured or met were rewritten or dropped.
- [ ] Dropped wishes are recorded with why they were not criteria.
- [ ] The brief carries the criteria.
- [ ] The criteria were in the brief before it was approved.
