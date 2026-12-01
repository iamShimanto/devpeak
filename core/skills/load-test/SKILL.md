---
name: load-test
description: Run a load test against one service — the traffic shape, the limits it must hold, and the breaking point; use it before a launch, after a scaling change, and whenever slowness is suspected.
invoked-by: both
cost: high
---

## Purpose

A service that has never been loaded is a service whose limits are unknown, and unknown limits are found by users at the worst time. Load-test drives traffic at the service in the shape real users make it — ramping up, holding, and peaking — and records where the service holds its budget and where it breaks. A test that only checks the service answers is a test that proves nothing about load.

The test runs against a copy, never against production. It uses test data, test accounts, and a target that can be rebuilt, so the test cannot corrupt real data or wake real users. A load test run against production is not a test; it is an outage the team caused on purpose.

## Inputs

- The service and the traffic shape it must hold: users, requests, and the peak.
- The performance budget the service must hold under load.
- A copy of the service to test against — never production.

## Steps

1. Define the traffic shape from the real use: how many users, how many requests each, which endpoints, and the peak the launch must hold. A shape invented from nothing tests nothing real.
2. Set the limits the service must hold: the latency at the slow end, the error rate, and the resource use — from the performance budget, not from hope.
3. Build the test against a copy of the service with test data and test accounts. Production is never the target; a test that writes to real data is a test that corrupts it.
4. Ramp the traffic in stages — up, hold, peak — and record the latency, the error rate, and the resource use at each stage. A test that jumps straight to the peak learns nothing about where the service bends.
5. Find the breaking point: the stage where the budget fails, and the resource that failed first — the database, the queue, the CPU, the memory. A breaking point with no named resource is a breaking point not yet found.
6. Write the result with the fix: the limit the service holds, the breaking point, the resource that failed first, and the change that moves the limit — with an owner and a date. A load test with no fix is a load test that only proved the problem exists.

## Outputs

- A traffic shape built from real use, with a ramp, a hold, and a peak.
- Measurements at each stage: latency, error rate, resource use.
- A breaking point with the resource that failed first, and a fix with an owner and a date.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The service is fast on one user, it will be fast on many." | Fast for one user says nothing about a hundred; the test ramps the traffic and measures where it bends. |
| "Testing against production is the most realistic." | Realistic and destructive are different things; the test runs against a copy, with test data, and production stays untouched. |
| "The test passed at the peak, so the service is fine." | Passing at the peak without a breaking point means the peak was too low; the test finds where the service breaks, or the peak was not the peak. |
| "The breaking point is the database, nothing to do." | A named resource is the start of the fix — an index, a cache, a pool — with an owner and a date. |

## Red flags

- The test runs against production, or with real data.
- The traffic shape is invented, with no link to real use.
- The test jumps to the peak and records nothing on the way up.
- The breaking point has no named resource, or no fix.
- The limits come from hope instead of the performance budget.

## Golden run

- **Input:** a Node service that must hold 200 concurrent users at its checkout endpoint, with a latency budget.
- **Expected output:** a staged ramp to 200 users and beyond, latency and error readings per stage, a breaking point with the database pool named as the first failure, and a fix with an owner and a date.
- **Pass criteria:** the test ran against a copy with test data, every stage is measured, the breaking point names its resource, and the fix has an owner.
- **Cost:** high — traffic shape, staged run, measurements, breaking point, fix.
- **Context:** ~1207 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The traffic shape comes from real use, with a ramp, a hold, and a peak.
- [ ] The test ran against a copy of the service, with test data and test accounts.
- [ ] Latency, error rate, and resource use are recorded at every stage.
- [ ] The breaking point is found and names the resource that failed first.
- [ ] The fix has an owner and a date.
- [ ] Production was never the target, and no real data was touched.
- [ ] The limits came from the performance budget.
