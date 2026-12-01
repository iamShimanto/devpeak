---
name: experiment-design
description: Design one experiment — the hypothesis, the measurement, and the decision — before it runs; use it whenever a change must be judged by its result, not by who proposed it.
invoked-by: model
cost: medium
---

## Purpose

An experiment is a question with a measurement attached. Without
the question, it is a change. Without the measurement, it is a
hope. This skill designs the experiment before it runs: what is
being tested, what would prove it, how it is measured, and what
decision follows each possible result — so the result, whatever
it is, decides something.

It designs the experiment; the growth-engineer runs it, and the
loop turns its result into the next experiment.

## Inputs

- The question: what is being tested, and why it matters.
- The funnel step it should move, and the number it should move
  — from funnel-analysis.
- The measurement: how the result is read, and what counts as a
  win.

## Steps

1. Write the hypothesis in one sentence: changing X will move
   number Y by Z, because of reason R. A hypothesis without a
   number is a wish.
2. Name the control and the variant, and what stays the same
   between them. Two things changed at once is an experiment
   that proves nothing.
3. Define the measurement before the experiment starts: the
   metric, the window, and the bar for a win. A bar set after
   the result is a bar set to match the result.
4. Decide the decisions in advance: if it wins, what ships; if
   it loses, what is learned; if it is flat, what is tried next.
5. Check that the experiment can be measured at all — the events
   exist, the funnel reads them — before it starts. An
   experiment that cannot be measured is not run.

## Outputs

- The experiment design: hypothesis, control, variant,
  measurement, and the decisions for each outcome.
- The proof that it can be measured.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will see how it goes." | See how it goes is a result with no bar, which is a result that means anything. |
| "Just ship it and watch." | Shipping is the experiment without the design — and without the design, the watch proves nothing. |
| "The change is obviously better." | Obviously better is the most common way to ship a worse result. Measure it. |
| "We do not have enough traffic." | Not enough traffic is a design fact: it says the experiment needs a bigger change, or a longer window. |

## Red flags

- A hypothesis with no number in it.
- Two things changed in one variant.
- A measurement defined after the experiment started.
- A decision left open for every outcome.

## Golden run

- **Input:** the loans landing page: the hypothesis is that
  asking only for an email first will lift signups by 20%, from
  funnel-analysis.
- **Expected output:** the design names the control and the
  variant, the signup metric, the two-week window, the 20% bar,
  and the decisions for win, lose, and flat.
- **Pass criteria:** hypothesis has a number; one thing changes;
  measurement and bar set before the run; decisions named for
  each outcome.
- **Cost:** medium — one question, one design.
- **Context:** ~880 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The hypothesis names the number it should move.
- [ ] Only one thing changes between control and variant.
- [ ] The measurement and the bar were set before the run.
- [ ] Decisions are named for win, lose, and flat.
- [ ] The experiment was proved measurable before it started.
