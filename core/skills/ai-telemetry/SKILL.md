---
name: ai-telemetry
description: Log every AI call — latency, tokens, cost, and outcome, never the user's data — so the feature can be measured, billed, and debugged; use it when an AI feature runs in production.
invoked-by: both
cost: medium
---

## Purpose

An AI feature without telemetry is a feature nobody can see: nobody knows what it costs, how slow it is, or whether it is getting worse. Ai-telemetry logs every call — the latency, the tokens, the cost, and the outcome — so the feature can be measured, the bill can be explained, and a regression can be found in the numbers instead of in the support inbox.

The log never holds the user's data in full. A log that holds the prompt is a copy of the user's data in a place nobody audits; the log holds the shape of the call, not its content.

## Inputs

- The calls to log: every AI call the feature makes.
- The fields: latency, tokens, cost, model, outcome — and what is never logged.
- The store: where the logs live, and how long they are kept.
- The alerts: the numbers that page someone when they move.

## Steps

1. Define the log record from the ai-cost-budget template's telemetry section: latency, tokens, cost, model, outcome — and the fields that are never logged.
2. Log every call at the endpoint, not in the feature: the llm-endpoint skill owns the call, and the log is written there, once.
3. Never log the user's data in full: the prompt is logged as its shape and length, the answer as its shape and length — the content stays out.
4. Aggregate by feature and by day, so the cost-audit-ai skill can read the totals without reading a million lines.
5. Set the alerts: latency above the budget, cost above the budget, and the error rate above its line — each one paging the owner.
6. Prove it: run a call and read its log line, then check the aggregates add up to the bill.

## Outputs

- A log record for every call, with latency, tokens, cost, and outcome.
- Aggregates per feature per day, readable by the cost audit.
- Alerts on latency, cost, and error rate.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Logging every call is too much data." | A log line per call is small; the bill without it is large, and the regression without it is invisible. |
| "The prompt must be logged, or debugging is impossible." | Debugging needs the shape and the failure, not the user's words; the content stays out, and the feature is still debuggable. |
| "Alerts can wait until the feature is big." | Alerts waiting until the feature is big is the first big bill arriving unannounced; the alerts are set with the logging. |

## Red flags

- A call with no log line.
- A log line holding the user's data in full.
- No aggregates — the cost audit must read raw lines.
- No alerts on latency, cost, or error rate.
- A log the team cannot read, or a log nobody reads.

## Golden run

- **Input:** A loan-summary feature in production: a hundred calls a day, a cost budget, and a latency budget.
- **Expected output:** A log line per call with latency, tokens, cost, and outcome; daily aggregates per feature; alerts on the budgets; and the aggregates matching the bill.
- **Pass criteria:** Every call has a log line, no log line holds user data, and the aggregates match the bill.
- **Cost:** medium — log record, aggregation, alerts, and the bill check.
- **Context:** ~945 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Every AI call has a log line with latency, tokens, cost, and outcome.
- [ ] No log line holds the user's data in full.
- [ ] The aggregates per feature per day are readable.
- [ ] Alerts are set on latency, cost, and error rate.
- [ ] The aggregates match the bill.
- [ ] The record came from the ai-cost-budget template's telemetry section.
