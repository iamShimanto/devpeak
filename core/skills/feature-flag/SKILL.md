---
name: feature-flag
description: Ship behaviour behind a flag so it can be switched on, rolled out, and killed without a deploy — the flag, its audiences, and its removal date; use it when behaviour must reach users gradually or be switched off fast.
invoked-by: both
cost: low
---

## Purpose

A deploy is the slowest way to turn behaviour off. Feature-flag puts the switch inside the version: the code ships dark, the flag turns it on for one audience at a time, and the kill switch turns it off in seconds with no deploy, no rebuild, no rollback. A flag with no removal date is not a flag — it is a permanent fork in the code that every future change must walk around.

The flag is a runtime switch, not a release. The neighbours draw the boundary. release-rollout moves a version to users in stages; a flag exposes behaviour inside a version that is already deployed. release ships a version; a flag decides who sees the behaviour that version carries. canary-deploy shifts traffic between two deployed versions and judges the new one; a flag switches behaviour within one version, and the same version serves both sides of the switch. deploy puts code live; a flag decides whether the live code runs. A flag whose default is on is not a flag — it is a deploy with extra steps, and the kill switch cannot save a rollout that never had an off state.

## Inputs

- The behaviour: what it does, and the flag that guards it — one flag, one behaviour, named for the behaviour.
- The audiences in order: who gets it first, and how much of each audience.
- The kill switch: how the flag turns off, who may turn it off, and how fast.
- The metric that judges each audience: the error rate, the latency, or the business signal, with its line.
- The removal date: when the flag comes out of the code.

## Steps

1. Name one flag for one behaviour, and write the flag's default: off. Code behind a flag that defaults on is code that ships the moment it deploys — the flag guards nothing.
2. Write the audiences in order: internal users first, then a small share of real users, then larger shares, then everyone. Each audience names who it covers and how the share is chosen — a stable rule, so the same user sees the same side of the flag every time.
3. Name the metric and its line for each audience: the error rate, the latency, or the business signal, with the reading that stops the rollout. An audience with no line is an audience that cannot say no.
4. Ship the code dark — flag off everywhere — and prove the deploy works with the flag off. A deploy that only works with the flag on is a deploy that was never dark.
5. Turn the flag on for one audience at a time, watching the metric for its full window before the next audience. A stage skipped to save time is evidence never seen.
6. If the metric crosses its line, kill the flag at once: one change, no deploy, and the behaviour is off for everyone. Record the reading that fired the kill and the time it took. A kill switch that needs a deploy is a rollback with a nicer name.
7. Set the removal date when the flag reaches everyone: the flag comes out of the code once the behaviour has run at 100% for the window the team names, and the old path goes with it. A flag left in after its job is done is a fork that rots.

## Outputs

- The flag: its name, its default (off), and the one behaviour it guards.
- Written audiences in order, each with its share and its selection rule.
- A metric and a line per audience, and the kill record if the flag was killed.
- The removal date: when the flag and the old path come out of the code.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The flag can default on, we want this live." | A flag that defaults on guards nothing — the behaviour ships with the deploy, and the kill switch cannot save a rollout that never had an off state. |
| "One flag can guard three behaviours, they ship together." | One flag, one behaviour — a shared flag cannot kill one behaviour without killing the others, and it cannot roll one out alone. |
| "We can clean the flag up later, after the launch settles." | Later never comes for flags; the removal date is set at launch, or the fork stays in the code forever. |
| "The kill switch can wait for the next deploy window." | A kill switch that needs a deploy is a rollback with a nicer name — the point of the flag is seconds, not a window. |
| "The same user seeing both sides is harmless." | A user who flips between old and new behaviour on every request gets a broken experience and unreadable metrics — the selection rule is stable. |

## Red flags

- The flag defaults on.
- One flag guards more than one behaviour.
- An audience has no metric line, or the selection rule is not stable per user.
- The kill switch needs a deploy.
- No removal date is set.
- A flag still in the code after its behaviour has run at 100% for its window.

## Golden run

- **Input:** the loans app ships a new statement page behind the flag `new-statement-page`, default off. Audiences: 12 internal staff accounts, then 10% of borrowers, then 50%, then 100%. The metric is the statement render error rate, line 0.5%. Removal: 30 days after the flag reaches 100%.
- **Expected output:** the code ships dark and the deploy proves green with the flag off. Internal users see the new page with no errors. At 10%: 2,400 renders in the window — 240 flag-on with 3 failures (1.25%) against 2,160 flag-off with 2 failures (0.09%) — past the 0.5% line — so the flag is killed in 40 seconds with one config change and no deploy, and the old page serves everyone again. The record names each audience, share, reading, and the kill time.
- **Pass criteria:** every audience was named with its share and selection rule, the kill worked without a deploy, the flag's default is off, the breach was caught by the flag's own metric before users reported it, and the removal date is set.
- **Cost:** low — one flag, audiences, one kill record.
- **Context:** ~1654 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] One flag guards one behaviour, and its default is off.
- [ ] Every audience is written with its share and a stable selection rule.
- [ ] Every audience has a metric line, and the kill switch needs no deploy.
- [ ] The code shipped dark and proved green with the flag off.
- [ ] Every audience started on its metric; no audience was skipped.
- [ ] A breach killed the flag at once, and the kill time is recorded.
- [ ] The removal date is set, and the flag comes out when its window ends.
- [ ] No behaviour reaches users without a flag that can kill it.
