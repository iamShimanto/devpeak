---
name: app-release
description: Release the app to the stores — version, staged rollout, monitoring, and a rollback that works; use it when a build is ready to reach users.
invoked-by: both
cost: high
---

## Purpose

A release is not an upload; it is a promise to every user that the new version is better than the old one, and a plan for when it is not. App-release runs the release the studio way: version named, rollout staged, monitoring watched, and a rollback that has been rehearsed — so a bad release is a bad hour, not a bad week.

The staged rollout is the whole skill. A release to everyone at once is a bug to everyone at once; a release to five percent is a bug to five percent, found while the other ninety-five are still on the good version.

## Inputs

- The build: version, build number, and what changed.
- The rollout plan: percentages, stages, and the signals that advance or stop it.
- The monitoring: crash rate, and the number that stops the rollout.
- The rollback: the previous version, and how it reaches users.

## Steps

1. Name the version from the mobile-app-release-checklist template and write the changelog from what actually changed — not from what was hoped.
2. Run the release gates first: tests green, Shield clean, store listing current, and the previous version named as the rollback.
3. Upload the build and start the staged rollout at the smallest stage the plan allows.
4. Watch the signals at each stage: crash rate against the stop number, and the support inbox for the first real report.
5. Advance a stage only when the signals are green; stop the rollout the moment a signal goes red — stopping is the plan working, not the plan failing.
6. Record the release: version, stages, signals, and the decision at each stage, in the project.

## Outputs

- A released version, rolled out in stages with the signals recorded.
- A rollback that is named and rehearsed, not hoped for.
- A release record naming every stage and every decision.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We can release to everyone, the tests passed." | Tests pass on a device the team owns; a staged rollout is the test on the devices the team does not own. |
| "The rollback can be worked out if we need it." | A rollback worked out during an incident is a rollback that takes hours; the previous version is named before the release starts. |
| "Monitoring can wait until after the release." | A release without monitoring is a release nobody can see failing; the crash rate and the stop number are set before the first user gets the build. |

## Red flags

- A release to everyone at once, with no stages.
- No stop number — nobody knows what crash rate stops the rollout.
- A rollback that has never been rehearsed.
- A changelog that describes hopes instead of changes.
- No release record — nobody can say which version is where.

## Golden run

- **Input:** A loans app version 1.4.0, ready to release, with a staged rollout plan of 5%, 25%, 100% and a crash-rate stop number.
- **Expected output:** Version 1.4.0 released in stages, signals green at each stage, the record naming every stage and decision, and the previous version 1.3.0 named as the rollback.
- **Pass criteria:** The rollout advanced on green signals, the record is complete, and the rollback version is named.
- **Cost:** high — gates, staged rollout, signal watch, and the release record.
- **Context:** ~993 tokens to load the full skill; ~35 tokens descriptions-first.

## Done means

- [ ] The version is named and the changelog says what actually changed.
- [ ] The release gates were green before the upload.
- [ ] The rollout ran in stages, advancing only on green signals.
- [ ] The stop number was set before the first stage, and it was respected.
- [ ] The rollback version is named and the rollback is rehearsed.
- [ ] The release record names every stage and every decision.
- [ ] The release came from the mobile-app-release-checklist template.
