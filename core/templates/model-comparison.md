<!--
When to use: for comparing models — copy it, run the same eval set on every candidate, and record the winner by the weights.
When not to use: for choosing a model by reputation; the eval set decides, and the table is the decision.
-->

# Model comparison — <feature>

## Candidates

| Model | Cost per 1,000 calls |
| --- | --- |
| <model> | <cost> |

## Eval set

- Set: <where it lives>
- Weights: <quality / cost / latency, and how much each matters>

## Results

| Model | Eval score | Cost / 1k calls | Latency p95 |
| --- | --- | --- | --- |
| <model> | <score> | <cost> | <latency> |

## Decision

- Winner: <model, and why — by the weights>
- Runner-up: <model>
- The choice changes when: <the conditions>

## Record

- Date: <date>
- Compared by: <who>
