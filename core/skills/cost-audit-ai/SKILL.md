---
name: cost-audit-ai
description: Audit what the AI features actually cost — per feature, per call, per user — and find the spend that buys nothing; use it when the AI bill grows or before a feature scales.
invoked-by: both
cost: medium
---

## Purpose

An AI bill grows quietly: one more call per user, one longer prompt, one model that costs twice as much for the same answer. Cost-audit-ai reads the telemetry and names the spend — per feature, per call, per user — so the team knows what the AI costs and which of it buys nothing.

The audit is per feature, not per bill. A total that went up tells nobody what to fix; a feature whose cost per call doubled tells the team exactly where to look.

## Inputs

- The telemetry: every AI call with its feature, tokens, cost, and outcome.
- The bill: what was actually charged, and for which period.
- The budgets: what each feature is allowed to cost.
- The features that scaled recently, or are about to.

## Steps

1. Pull the telemetry from the ai-telemetry skill and total it per feature: calls, tokens, cost, and the cost per successful call.
2. Compare with the bill: the telemetry and the charge must agree, and a gap is investigated, not ignored.
3. Find the waste: the repeated prompts the llm-caching skill would answer for free, the prompts that grew without a reason, and the calls whose answers were never used.
4. Compare each feature with its budget from the ai-cost-budget template, and name the features over budget and why.
5. Recommend the fix per feature: a cache, a shorter prompt, a cheaper model from the model-compare skill, or a limit on who can call it.
6. Record the audit: the numbers, the waste found, and the fixes — so the next audit starts from this one.

## Outputs

- A cost breakdown per feature, per call, and per user.
- The waste named: repeats, grown prompts, and unused answers.
- A fix per over-budget feature, and a recorded audit.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The total is fine, no need to break it down." | A total that is fine hides the feature that doubled; the audit is per feature, or it is not an audit. |
| "The telemetry and the bill will never agree exactly." | They must agree closely enough to trust, and a gap is investigated; a gap ignored is spend nobody can explain. |
| "The fix can wait until the bill hurts." | The fix waiting until the bill hurts is the bill hurting for a month first; the audit names the fix now. |

## Red flags

- An audit of the total only, with no per-feature breakdown.
- Telemetry and the bill disagreeing, with no investigation.
- Waste found and no fix named.
- A feature over budget with no reason recorded.
- No audit recorded — the next audit starts from nothing.

## Golden run

- **Input:** A product with three AI features and a month of telemetry: one feature's cost per call doubled, one feature repeats the same prompt daily.
- **Expected output:** A breakdown naming the doubled feature and the repeats, the waste quantified, and a fix per feature: a cache for the repeats, a shorter prompt for the doubled one.
- **Pass criteria:** Every feature's cost is named, the waste is quantified, and each over-budget feature has a fix.
- **Cost:** medium — telemetry pull, bill comparison, waste hunt, and the recorded audit.
- **Context:** ~933 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The cost is broken down per feature, per call, and per user.
- [ ] The telemetry and the bill agree, or the gap is investigated.
- [ ] The waste is named and quantified.
- [ ] Every over-budget feature has a fix and a reason.
- [ ] The audit is recorded, with the numbers.
- [ ] The budget came from the ai-cost-budget template.
