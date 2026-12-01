---
name: compare-options
description: Compare two or more approaches for one decision — stack, library, or shape — on the same criteria, agreed before scoring, and record the decision with its reversal cost; use it when a choice is contested or expensive to reverse.
invoked-by: model
cost: low
---

## Purpose

A decision between two options is only as good as the criteria it
was scored on. This skill fixes the criteria before scoring, scores
every option on the same ones, and records the decision with its
reason and its reversal cost — so the next person can see why this
option won, and what it would take to change it. It is the skill
behind the `/compare` command.

Criteria agreed after scoring are not criteria; they are a
justification for the option someone already wanted. The skill
refuses that shape: criteria first, evidence second, decision last.
Where the evidence needs checking, it hands the question to
docs-check or benchmark-scan instead of scoring from memory.

## Inputs

- The options and the decision they serve.
- The criteria, agreed before scoring: fit, cost, risk,
  reversibility, and whatever the decision needs.
- The compare-options template
  (`core/templates/compare-options.md`).

## Steps

1. Write the criteria down and get them agreed before any option is
   scored. Each criterion needs a weight or an order — "important"
   is not a weight.
2. For each option, gather evidence per criterion from the official
   docs or a benchmark, with the source named. An option scored from
   memory gets a blank for that criterion, not a guess.
3. Score every option on the same criteria, in the same table. A
   criterion that applies to one option applies to all of them.
4. Record the decision, its reason, and its reversal cost: what
   would have to change, and how expensive that change is, if the
   decision turns out wrong.
5. Record the runners-up and why they lost. A comparison that only
   names the winner cannot be revisited.
6. Hand the table to the spec-writer, who records it in the spec.
   The decision lives in the spec, not in a chat message.

## Outputs

- The comparison table: every option scored on the same criteria,
  with sources.
- The decision, its reason, and its reversal cost.
- The runners-up and why they lost.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The choice is obvious, we do not need a table." | An obvious choice with no table cannot be revisited when the facts change. |
| "I will score as I go, the criteria will emerge." | Criteria that emerge during scoring are written to fit the winner. |
| "This option is best on every criterion." | An option best on every criterion has a criterion missing — usually cost or risk. |
| "We can decide later." | Later means during the build, when the reversal cost is highest. |

## Red flags

- Criteria written after the scores.
- An option scored on criteria the others were not.
- A score with no source behind it.
- A decision with no reversal cost.
- Runners-up missing from the record.

## Golden run

- **Input:** the loans feature needs a queue: BullMQ vs pg-boss,
  for a Node service on PostgreSQL.
- **Expected output:** criteria agreed first (fit, cost, risk,
  reversibility); both scored on all four with docs sources; the
  decision names BullMQ, with the reason (PostgreSQL is already the
  store, but BullMQ on Redis gives the retry and delayed-job
  behaviour the feature needs) and the reversal cost (replace the
  queue module and its tests, about one day); pg-boss recorded as
  the runner-up.
- **Pass criteria:** same criteria for every option, every score
  sourced, decision with reason and reversal cost, runner-up
  recorded.
- **Cost:** low — one table, one decision.
- **Context:** ~1019 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] Criteria were agreed before scoring started.
- [ ] Every option is scored on the same criteria.
- [ ] Every score names its source.
- [ ] The decision names its reason and its reversal cost.
- [ ] Runners-up and why they lost are recorded.
