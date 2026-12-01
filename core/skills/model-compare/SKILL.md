---
name: model-compare
description: Compare models on the same eval set — quality, cost, and latency side by side — so the choice is a number, not a preference; use it when a feature needs a model, or the current one is questioned.
invoked-by: both
cost: medium
---

## Purpose

A model is chosen by numbers, not by reputation: the same eval set, the same cases, run on each candidate, with the quality, the cost, and the latency written down side by side. Model-compare runs that comparison, so the choice is a table the team can read — and the model that loses is the model that is not chosen, even if it is the famous one.

The eval set is the same for every candidate. A comparison run on different cases for different models is not a comparison; it is two demos, and the better demo wins by accident.

## Inputs

- The candidate models, and what each one costs per call.
- The eval set the comparison runs on — the same set for every candidate.
- The weights: how much quality, cost, and latency each matter for this feature.
- The current model, if one is in use, and why it is questioned.

## Steps

1. Write the comparison from the model-comparison template: the candidates, the eval set, and the weights.
2. Run the same eval set on every candidate, with the same cases and the same pass bar — no candidate gets easier cases.
3. Record the three numbers for each: the eval score, the cost per thousand calls, and the latency at the 95th percentile.
4. Score the candidates by the weights: the best quality is not the winner if it costs ten times more for a feature that runs a million times a day.
5. Name the winner and the runner-up, with the reasons — and the conditions under which the choice changes, so the next comparison starts from this one.
6. Record the comparison in the project, so the choice can be defended later.

## Outputs

- A comparison table: eval score, cost, and latency for each candidate.
- A winner and a runner-up, with the reasons and the change conditions.
- A recorded comparison the choice can be defended from.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The famous model is obviously the best." | Famous is not a number; the eval set decides, and the famous model loses sometimes. |
| "Cost does not matter for this feature." | Cost matters for every feature that runs more than once; the cost per thousand calls is in the table, or the table is incomplete. |
| "Each model can be judged on its own cases." | Different cases for different models is not a comparison; the same eval set runs on every candidate. |

## Red flags

- A comparison run on different cases per model.
- A table missing cost or latency.
- A winner chosen by preference instead of by the weights.
- No runner-up, and no conditions under which the choice changes.
- A comparison that was never recorded.

## Golden run

- **Input:** A loan-summary feature: three candidate models, the ten-case eval set, and weights that favour quality over cost.
- **Expected output:** A table with the eval score, cost, and latency for all three, a winner chosen by the weights, and the change conditions recorded.
- **Pass criteria:** Every candidate ran the same eval set, all three numbers are recorded, and the winner follows the weights.
- **Cost:** medium — eval runs, cost and latency measurement, and the comparison.
- **Context:** ~949 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] Every candidate ran the same eval set with the same pass bar.
- [ ] The eval score, the cost, and the latency are recorded for each.
- [ ] The winner follows the weights, not a preference.
- [ ] The runner-up and the change conditions are named.
- [ ] The comparison is recorded in the project.
- [ ] The table came from the model-comparison template.
