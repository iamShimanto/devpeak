---
name: flaky
description: "Triage a flaky test: reproduce the flakiness, find whether the test or the code is at fault, fix it or quarantine it the same day; use it when a test passes and fails without a code change."
cost: low
model_tier: default
group: quality
---

## Purpose

Triage a flaky test: reproduce the flakiness, find whether the test or the code is at fault, fix it or quarantine it the same day; use it when a test passes and fails without a code change.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:e2e-engineer | Owns flaky-test triage: reproduce, decide test or code, fix or quarantine. |
| 2 | skill:flaky-fix | Triages the flaky test: reproduce, find the cause, fix it or quarantine it the same day. |

## Inputs

- The flaky test and its recent runs.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: flaky test triaged — cause found, fixed or quarantined the same day, with the reason written down.
```

## Done means

- [ ] The flakiness was reproduced, not dismissed as a one-off.
- [ ] The verdict names test or code, with evidence.
- [ ] A quarantined test is labelled and tracked, not silently skipped.
