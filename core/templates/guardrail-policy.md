<!--
When to use: for the guardrails of one AI feature — copy it, list the input and output rules, and name the trip response for each.
When not to use: for a feature with no users yet; the policy is written before the feature ships, not after the first incident.
-->

# Guardrail policy — <feature>

## Input rules

| Rule | What is checked | Trip response |
| --- | --- | --- |
| <rule> | <length / shape / forbidden content> | <refusal / retry / human> |

## Output rules

| Rule | What is checked | Trip response |
| --- | --- | --- |
| <rule> | <shape / forbidden content / invented numbers> | <refusal / retry / human> |

## Failures

| Failure mode | Fallback |
| --- | --- |
| Timeout | <next model / degraded answer / human> |
| Refusal | <human> |
| Unusable output | <retry once / degraded answer / human> |

## Logging

- Every trip is logged: <what tripped, and what happened>
- Trips are reviewed: <on what schedule>
