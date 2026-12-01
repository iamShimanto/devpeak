---
name: deploy-verification
description: Prove a deploy worked on the live service — health, surface, and the one metric that says the new version is doing its job; use it after every deploy and after every rollback.
invoked-by: both
cost: medium
---

## Purpose

A deploy is not done when the code is live; it is done when the live service is proven to work. Deploy-verification runs the proof: the health endpoint answers, the main pages load, login works, the new behaviour is visible, and the one metric that says the version works — error rate, latency, or the business signal — is in its normal range. A deploy verified only by its exit code is a deploy verified by the tool that ran it, and the tool cannot see the service.

The verification also decides. A check that fails rolls the deploy back — the rollback-plan skill takes over — it never waits to see if the errors settle. A failed check that is watched instead of acted on is a failed check that becomes an incident.

## Inputs

- The deployed version and where it runs.
- The health endpoint, the main pages, and the login flow.
- The metric that says the version works, and its normal range.

## Steps

1. Call the health endpoint from outside the service and confirm it answers healthy with the deployed version. A health answer naming the old version means the traffic never switched.
2. Check the surface with the smoke-check skill: the main pages load, login works, and there are no console errors. A page that loads but cannot log in is a page that is broken.
3. Check the new behaviour directly: the feature or fix this deploy carries must be visible on the live service, not only in the code. A deploy whose change cannot be seen is a deploy that may not have shipped.
4. Read the metric that says the version works — error rate, latency, or the business signal — and compare it with its normal range. A metric outside its range is a failed check, even if the pages load.
5. If every check passes, record the verification with the version, the time, and the metric values, in the release checklist. If any check fails, stop and hand the rollback-plan skill the failure — the deploy rolls back now, it does not wait.
6. Watch the metric for the window the deploy checklist names after the verification, and record the result. A deploy that passes at once and fails ten minutes later is a deploy the window was meant to catch.

## Outputs

- A health answer naming the deployed version.
- A surface check: pages, login, no console errors.
- Proof the new behaviour is visible on the live service.
- A metric reading inside its normal range, recorded with the version and time.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The deploy command exited zero, so it worked." | An exit code says the tool finished; the verification says the service works — only the second one counts. |
| "The pages load, the rest is detail." | Pages loading while the new behaviour is missing means the deploy did not ship; the change itself must be seen. |
| "The metric will settle on its own, give it time." | A metric outside its range is a failed check; waiting turns a rollback into an incident. |
| "Verification can be skipped for a small deploy." | Small deploys break services the same way; the verification runs every time. |

## Red flags

- The health answer names the old version, or is never called from outside.
- The new behaviour cannot be seen on the live service.
- The metric is outside its normal range and the deploy is left in place.
- A failed check is watched instead of rolling back.
- The verification is not recorded, so nobody can say the deploy was proven.

## Golden run

- **Input:** a deploy of version 0.3.0 with a visible fix, a health endpoint, and an error-rate budget.
- **Expected output:** a health answer naming 0.3.0, pages and login working, the fix visible live, and the error rate inside its range, all recorded.
- **Pass criteria:** every check passed with evidence, the version in the health answer matches the deploy, and the record names the metric values.
- **Cost:** medium — health, surface, behaviour, metric, record.
- **Context:** ~1186 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The health endpoint was called from outside and names the deployed version.
- [ ] The main pages load, login works, and there are no console errors.
- [ ] The change this deploy carries is visible on the live service.
- [ ] The metric is inside its normal range, and its values are recorded.
- [ ] A failed check would roll back — and did, where one failed.
- [ ] The verification is recorded with version, time, and metric values.
- [ ] The post-deploy watch window ran, and its result is recorded.
