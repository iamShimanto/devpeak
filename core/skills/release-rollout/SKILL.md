---
name: release-rollout
description: Roll a release out to users in stages — the order, the traffic share at each stage, and the signal that lets the next stage start; use it when a release reaches users and whenever the rollout needs to change.
invoked-by: both
cost: medium
---

## Purpose

A release that reaches every user at once reaches every user with its bug at once. Release-rollout stages the arrival: a small share first, then more, each stage starting only when the previous stage's signals are green — error rate, latency, and the business signal all inside their range. A stage that starts on a timer instead of on evidence is a stage that ships the bug on schedule.

The rollout is part of the release skill's package, not a replacement for it: the release skill prepares the version, the changelog, and the rollback note; this skill moves the version to users in stages and watches it land. A rollout with no written stages is a rollout that becomes all-at-once the moment someone is in a hurry.

## Inputs

- The release: its version, its changelog, and its rollback note — see the release skill.
- The stages: who gets the release first, and how much traffic each stage carries.
- The signals that let a stage start, and the signal that stops the rollout.

## Steps

1. Write the stages: the first share (a small one — a few percent, or one region, or one group), then the steps up to all users. Each stage names its share and who it covers.
2. Name the signal for each stage: the error rate, the latency, and the business signal must all sit inside their normal range for the window the stage names before the next stage starts. A stage that starts on time instead of on evidence is not a stage.
3. Name the stop signal: the error rate, the latency, or the business signal crossing its line stops the rollout and hands the rollback-plan skill the failure. The stop is automatic in judgement, even where a person runs it.
4. Run the first stage and watch it for its full window. Record the signals at the end of the window; the record is what lets the next stage start.
5. Advance one stage at a time, recording the signals at each window's end, until all users have the release. A stage skipped to save time is a stage whose evidence was never seen.
6. Record the whole rollout with the release: stages, shares, signal readings, and the time each stage started. A rollout with no record is a rollout nobody can audit.

## Outputs

- Written stages with shares and coverage, from a small first share to all users.
- A start signal per stage and a stop signal for the whole rollout.
- Signal readings recorded at the end of every stage window.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "All at once is simpler and it worked last time." | All at once worked until the release that did not; stages exist for the release that carries a bug nobody saw. |
| "The first stage can be half the users, it is only a small change." | A small change with a bug is still a bug for half the users; the first share is small on purpose. |
| "The timer is enough, the signals will be fine." | A stage that starts on time instead of on evidence ships the bug on schedule; the signals decide, not the clock. |
| "We can skip a stage if the earlier ones look good." | A skipped stage is evidence never seen; the stages run in order, each with its window. |

## Red flags

- The rollout has no written stages, or the first share is most users.
- A stage starts on a timer instead of on its signals.
- The stop signal is missing, so a bad rollout keeps advancing.
- A stage is skipped to save time.
- The signal readings are not recorded, so the rollout cannot be audited.

## Golden run

- **Input:** a release of version 0.3.0, ready to reach users, with error-rate and latency budgets.
- **Expected output:** stages of 5%, 25%, 50%, then all users, each starting on green signals for its window, with readings recorded at each stage.
- **Pass criteria:** every stage started on evidence, no stage was skipped, and the record names each stage, share, and reading.
- **Cost:** medium — stages, windows, readings, record.
- **Context:** ~1190 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] The stages are written, from a small first share to all users.
- [ ] Every stage names its share and who it covers.
- [ ] Every stage started on its signals, not on a timer.
- [ ] The stop signal is named, and would hand the rollback to the rollback-plan skill.
- [ ] Signal readings are recorded at the end of every stage window.
- [ ] No stage was skipped.
- [ ] The rollout is recorded with the release.
- [ ] The rollout is distinct from the release skill: release prepares, this skill moves the version to users.
