<!--
When to use: for one eval set — copy it, list the cases with their expected answers, and set the pass bar before the feature is built.
When not to use: for a feature judged by a demo; a demo is one input, and an eval set is the proof.
-->

# Eval set — <feature>

## Cases

| # | Case | Expected answer / source | Must never fail |
| --- | --- | --- | --- |
| 1 | <ordinary case> | <exact answer or source file> | <yes / no> |
| 2 | <edge case> | <exact answer or source file> | <yes / no> |
| 3 | <trap case> | <exact answer or source file> | <yes / no> |

## Pass bar

- Must pass: <count> of <total>
- Must-never-fail cases: <the ones whose failure blocks the ship>

## Runs

| Date | Pass | Failing cases |
| --- | --- | --- |
| <date> | <n / total> | <the failing cases, named> |

## Rule

- A failing case is fixed in the feature, never by editing the case — unless the case itself is wrong, and then the reason is recorded.
