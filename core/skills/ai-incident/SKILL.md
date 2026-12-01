---
name: ai-incident
description: Run the AI failure runbook — a wrong answer, an abusive output, a leak — with the fix, the tell, and the prevention; use it when an AI feature fails in front of a user.
invoked-by: both
cost: medium
---

## Purpose

An AI feature fails differently from other software: it does not crash, it answers — wrongly, abusively, or with data it should not have. Ai-incident runs the failure like an incident: stop the harm, tell the user, fix the cause, and record what changes — so the same wrong answer does not come back next week wearing a different prompt.

The tell is part of the fix. A wrong answer corrected silently is a user who no longer trusts the feature; a wrong answer owned, corrected, and explained is a user who stays.

## Inputs

- The failure: what the feature did, and who saw it.
- The runbook: the steps for this kind of failure, from the ai-incident-runbook template.
- The guardrails and the eval set, to find where the failure got through.
- The users affected, and what they must be told.

## Steps

1. Stop the harm first: disable the feature, or the input that triggers it — the incident-comms skill owns the message, and the message goes out before the fix.
2. Record what happened: the input, the output, and the guardrail that should have caught it — with the evidence, not the summary.
3. Find the cause: the prompt that allowed it, the guardrail that missed it, or the data that taught it — the eval set gains the case, so the failure is now a test.
4. Fix the cause: the prompt, the guardrail, or the data — and run the eval set, including the new case, before the feature returns.
5. Tell the users what happened and what changed, in plain words — the incident-comms skill writes the message, and the message says what the team did, not what the team hopes.
6. Record the incident with the postmortem skill: what happened, what fixed it, and what prevents it.

## Outputs

- The harm stopped, and the users told.
- The cause fixed, with the failure now a case in the eval set.
- A postmortem naming what happened and what prevents it.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The wrong answer was only seen once, it will not happen again." | Once seen is once too often for a wrong answer; the case joins the eval set, or it happens again. |
| "Telling the users makes it worse." | Silence makes it worse; the users already saw it, and the tell is what keeps their trust. |
| "The fix can be the prompt, the runbook can wait." | A fix without a runbook is a fix nobody can repeat; the runbook is written from the incident, while it is fresh. |

## Red flags

- A failure with no record — the evidence is gone.
- The feature back online with the same eval set that missed the failure.
- Users affected and never told.
- A fix that is a hope instead of a tested change.
- No postmortem — the same failure returns next week.

## Golden run

- **Input:** A loan-summary feature that invented a loan amount for one customer, seen by that customer.
- **Expected output:** The feature disabled, the customer told, the invented-number case in the eval set, the guardrail fixed, the evals green, and the postmortem recorded.
- **Pass criteria:** The harm stopped, the case is now a test, the evals are green, and the customer was told.
- **Cost:** medium — stop, tell, fix, eval, and the postmortem.
- **Context:** ~949 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The harm was stopped before the fix, and the users were told.
- [ ] The failure is now a case in the eval set.
- [ ] The eval set ran green, including the new case, before the feature returned.
- [ ] The postmortem names what happened and what prevents it.
- [ ] The runbook came from the ai-incident-runbook template.
