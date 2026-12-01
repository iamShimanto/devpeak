---
name: chaos-test
description: Inject a real failure into a running system and prove it survives — killed database, slow dependency, lost disk — with a written hypothesis and a measured recovery; use it when a service must be proven resilient, not just assumed resilient.
invoked-by: model
cost: medium
---

## Purpose

Resilience is a claim until a failure proves it. A service can pass every unit test and still lose repayments when the database drops for ten seconds, hang forever when a dependency answers slowly, or corrupt data when the disk fills mid-write. Chaos-test injects one real failure into a running copy of the system, watches what actually happens, and records whether the system survived it — with numbers, not feelings.

Every experiment starts with a hypothesis written before the failure is injected: what the system should do, in numbers. "The loans list should keep answering from cache" is not a hypothesis; "GET /loans answers within 800 ms for 95% of requests while the database is down for 30 seconds, and zero repayments are lost" is. A hypothesis written after the experiment is a story told about the result, not a test.

The neighbours draw the boundary of this skill. load-test drives expected traffic at a healthy system to find its breaking point; chaos-test injects a failure into the system and proves it survives — traffic shape versus failure injection. disaster-recovery writes the plan for what happens when a whole region or database is gone; chaos-test proves the survival, one failure at a time, and its results feed the plan. incident-plan writes the response plan — severities, detection, containment, review; chaos-test is the rehearsal that produces the evidence the plan is built on, not the plan itself.

## Inputs

- The service and the failure to inject: killed database, slow dependency, full disk, dead queue, unreachable provider — one failure per experiment.
- The hypothesis: what the system should do, in numbers, while the failure lasts.
- A staging copy of the service with test data — never production, never real borrowers.
- The abort rule: the condition that stops the experiment immediately, and who may call it.

## Steps

1. Pick one failure and name its blast radius: which service, which users, which data it touches. One failure per experiment — two failures at once prove nothing about either.
2. Write the hypothesis before anything runs: the latency, error rate, and data-loss numbers the system must hold while the failure lasts. Include the recovery number: how fast the system must return to normal after the failure ends.
3. Write the abort rule and name who may call it: the error rate, latency, or data-loss signal that stops the experiment at once, and the person watching the dashboard while it runs. No experiment runs unwatched.
4. Prepare the staging copy: seeded test data, the same config shape as production, and a snapshot or reset so the experiment can be repeated from a clean state.
5. Inject the failure: kill the database connection for 30 seconds, add 5 seconds of latency to the payment provider, fill the disk to 98%, stop the queue worker. Record the exact injection — command, duration, target — so it can be repeated.
6. Watch and measure while the failure lasts: latency per endpoint, error rate, queue depth, and the data that must not be lost — every repayment recorded before the failure must still be recorded after it. Compare against the hypothesis, live.
7. End the failure and measure the recovery: time to normal latency, time to drain the queue, and a data check — row counts before and after must reconcile, with zero missing or duplicated repayments.
8. Write the result: hypothesis held or broken, the numbers, the weakest part the failure exposed, and the fix with an owner and a date. A chaos experiment with no fix is a problem proven and then ignored.
9. File the result where the disaster-recovery plan and the incident plan can cite it — the experiment's numbers are the evidence those plans rest on.

## Outputs

- A written hypothesis with numbers, and the abort rule with its watcher named.
- The experiment record: the exact injection, the measurements during the failure, and the recovery time.
- The verdict: hypothesis held or broken, with the numbers.
- The fix for the weakest part, with an owner and a date.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The system is well-built, it will survive a failure | Well-built is a claim; the experiment is the proof, and unproven resilience fails at the worst time |
| Testing in production is the only realistic test | A failure injected into production is an outage caused on purpose — the staging copy exists so the proof costs nothing real |
| The hypothesis can be written after, we know what good looks like | A hypothesis written after the result is a story, not a test — it can never fail, so it proves nothing |
| One experiment covers every failure at once | Two failures at once prove nothing about either — the fix cannot be aimed at a cause nobody isolated |

## Red flags

- The experiment runs against production, or with real borrower data.
- No hypothesis with numbers was written before the injection.
- No abort rule, or nobody watching while the experiment runs.
- Two failures injected at once, so the cause of any breakage is unknown.
- The recovery was never measured, or row counts were never reconciled.
- The weakest part found has no fix, owner, or date.

## Golden run

- **Input:** the loans service on staging, seeded with borrower Amina Rahman (b-1042) holding 3 loans totalling ৳245,000, must survive the database connection being killed for 30 seconds during a repayment of ৳10,000.
- **Expected output:** a hypothesis (GET /loans answers within 800 ms for 95% of requests from cache, zero repayments lost), an injection record (database killed 30 seconds), measurements showing the list stayed under 800 ms and the repayment was queued and applied after recovery, and a recovery time of 42 seconds to normal latency.
- **Pass criteria:** the experiment ran on staging with test data only, the hypothesis was written first, the repayment reconciles exactly once after recovery, and the recovery time is measured and recorded.
- **Cost:** medium — one staging experiment, one failure, one recovery measurement.
- **Context:** ~1745 tokens to load the full skill; ~60 tokens descriptions-first.

## Done means

- [ ] One failure per experiment, with its blast radius named.
- [ ] The hypothesis was written before the injection, in numbers.
- [ ] The abort rule is written and a watcher is named.
- [ ] The experiment ran on a staging copy with test data only.
- [ ] Latency, error rate, and data loss were measured during the failure.
- [ ] Recovery time was measured and row counts reconciled after the failure ended.
- [ ] The weakest part found has a fix with an owner and a date.
- [ ] The result is filed where the recovery and incident plans can cite it.
