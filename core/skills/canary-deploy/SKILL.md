---
name: canary-deploy
description: Release a new version to a small share of traffic first and let its own signals decide whether it spreads — the shares, the bake window, and the stop line; use it when a release reaches users and a bad one must hurt few of them before it is stopped.
invoked-by: both
cost: medium
---

## Purpose

A release that reaches every user at once reaches every user with its bug at once. Canary-deploy releases to a slice instead: a small share of traffic gets the new version first, its error rate and latency are watched for a full bake window, and only green signals let the share grow. A canary that is promoted on a timer instead of on its signals is a staged rollout in name only — it ships the bug on schedule, to fewer people first.

The canary is the sharp end of the rollout, not the rollout itself. The neighbours draw the boundary. release-rollout plans the stages — the order, the shares, the signals that start each stage; canary-deploy runs one stage as a live traffic slice and judges it. deploy-verification proves a deploy after it has landed; a canary is judged while it is landing, on the slice's own traffic, before the next share moves. rollback-plan takes over when the canary's stop signal fires — the canary decides to stop, the rollback-plan decides how to get back. feature-flag switches behaviour inside a version at runtime, with no deploy; a canary shifts traffic between two deployed versions. A canary with no written stop line is a canary that keeps spreading while it burns.

## Inputs

- The release: its version, its changelog, and its rollback note — see the release skill.
- The canary stages: the share at each stage and who the share covers.
- The signals that judge a stage: error rate, latency, and the business signal, each with its line and its bake window.
- The stop line: the reading that ends the canary and hands rollback-plan the failure.
- The live traffic split: how the share is actually routed — by weight, by header, by region — and how it is read back.

## Steps

1. Write the stages before any traffic moves: a small first share (a few percent, or one region, or one group), then the steps up to all users. Each stage names its share, who it covers, and its bake window. A stage with no window is a stage that is judged on a glance.
2. Name the signal lines for every stage: the error rate, the latency, and the business signal must all sit inside their normal range for the whole bake window before the next stage starts. A stage that starts on time instead of on evidence is not a stage.
3. Name the stop line: the reading that ends the canary at once — the error rate, the latency, or the business signal crossing its line. The stop is automatic in judgement, even where a person runs the shift.
4. Route the first share and watch it for its full window. Route by a stable key — the user, the account, or a hash of the request — so the same user lands on the same side every time. Counting arrivals (every Nth request) is racy under concurrent traffic: which requests land in the slice changes run to run, so the slice measured is not the slice promised. Read the signals from the canary slice alone, never from the whole service — the whole service's numbers hide a burning slice behind healthy traffic.
5. Promote one stage at a time, recording the signals at the end of each window, until all users have the release. A stage skipped to save time is a stage whose evidence was never seen.
6. If a stage's signals cross the stop line, stop at once: shift the traffic back to the last good version and hand rollback-plan the failure, with the readings that fired the stop. A canary that is watched instead of stopped becomes an incident.
7. Record the whole canary with the release: stages, shares, signal readings, and the time each stage started and ended. A canary with no record is a canary nobody can audit.

## Outputs

- Written stages with shares, coverage, and bake windows, from a small first share to all users.
- A signal line per stage and a stop line for the whole canary.
- Signal readings recorded at the end of every stage window, read from the canary slice alone.
- The stop record, if the canary stopped: the reading that fired it and the version traffic returned to.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The first share can be half the users, it is only a small change." | A small change with a bug is still a bug for half the users; the first share is small on purpose. |
| "The timer is enough, the signals will be fine." | A stage that starts on time instead of on evidence ships the bug on schedule; the signals decide, not the clock. |
| "The whole service looks healthy, so the canary is fine." | The whole service's numbers hide a burning slice behind healthy traffic — the slice is judged alone. |
| "We can watch a bad stage a little longer, it might settle." | A stage past its stop line is an incident in progress; watching it is choosing to let it spread. |
| "Skipping a stage saves time and the earlier ones looked good." | A skipped stage is evidence never seen; the stages run in order, each with its window. |

## Red flags

- The first share is most users, or the stages have no written bake window.
- A stage is promoted on a timer instead of on its signals.
- The signals are read from the whole service instead of the canary slice.
- The share is routed by arrival count under concurrent traffic, so the slice measured is not the slice promised.
- The stop line is missing, so a bad canary keeps spreading.
- A stage is skipped to save time.
- The signal readings are not recorded, so the canary cannot be audited.

## Golden run

- **Input:** the loans service runs version 0.3.0. Release 0.4.0 is ready, with error-rate and latency budgets: error rate at or below 0.5%, p95 latency at or below 200 ms, each judged over a 30-minute bake window. Stages: 1%, 5%, 25%, 50%, then 100%.
- **Expected output:** stage 1% runs its window on 1,000 requests with 2 errors (0.2%) and p95 140 ms — inside both lines — and promotes to 5%. Stage 5% runs its window on 2,000 requests with 20 errors (1.0%) — past the 0.5% line — so the canary stops at once, traffic returns to 0.3.0, and rollback-plan takes over with the readings that fired the stop. The record names each stage, share, and reading.
- **Pass criteria:** every stage started on its signals, no stage was skipped, the stop fired on the breach, traffic returned to 0.3.0, and the record names each stage, share, and reading.
- **Cost:** medium — stages, windows, readings, record.
- **Context:** ~1813 tokens to load the full skill; ~62 tokens descriptions-first.

## Done means

- [ ] Every stage is written with its share, coverage, and bake window.
- [ ] Every stage has signal lines, and the canary has a stop line.
- [ ] The signals are read from the canary slice alone, never the whole service.
- [ ] Every stage started on its signals; no stage was skipped.
- [ ] A breach stopped the canary at once and traffic returned to the last good version.
- [ ] The record names each stage, share, and reading.
- [ ] The stop, if it fired, names the reading that fired it.
- [ ] No release reaches all users without passing through the canary first.
