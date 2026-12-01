---
name: monitoring-setup
description: Set up monitoring for one service — what is measured, what alerts, and who is woken; use it when a service ships and before it matters.
invoked-by: both
cost: medium
---

## Purpose

A service nobody watches fails quietly, and quiet failures last the longest. Monitoring-setup decides what the service measures — errors, latency, saturation, and the business signal that says the service is doing its job — and what happens when a number crosses a line: who is told, how, and how quickly. A metric with no alert is a number nobody reads; an alert with no owner is a message nobody answers.

The setup also decides what not to alert on. Every alert must name a real action — a page that wakes someone means someone must do something — so the team learns that an alert means trouble, not noise. An alert that fires and is ignored teaches the team to ignore the next one too, and the next one is the outage.

## Inputs

- The service and its performance budget.
- The signals that matter: errors, latency, saturation, and the business signal.
- The alert rules and who each one reaches, and how.
- The dashboard template in core/templates/monitoring-dashboard.md.

## Steps

1. Pick the signals from the service's performance budget: the error rate, the latency at the slow end, the saturation of the resource that runs out first, and the one business signal — orders, signups, jobs done — that says the service is doing its job.
2. Write the dashboard from the monitoring-dashboard template: one panel per signal, with the current value, the budget line, and the recent history, so a glance says whether the service is well.
3. Write the alert rules: each rule names the signal, the line it must not cross, how long it must stay over the line before firing, and who it reaches. A rule that fires on a single spike is a rule that trains the team to ignore it.
4. Prove an alert fires: drive the signal over its line on a copy of the service, or in a rehearsal, and confirm the right person is reached. An alert never proven is an alert assumed.
5. Record the on-call rotation the alerts feed — see the on-call-handover skill — so every alert has a named person at every hour, and no alert goes to a list nobody reads.
6. Review the alerts on a schedule: remove the ones that fire without action, tighten the ones that fire too late. An alert list that only grows is a list the team stops reading.

## Outputs

- A dashboard with one panel per signal, budget lines, and recent history.
- Alert rules naming the signal, the line, the duration, and the person reached.
- Proof that an alert fires and reaches the right person.
- An on-call rotation behind the alerts, with a named person at every hour.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will add alerts once the service matters." | A service matters the moment it serves users; the alerts exist before the first user, not after the first outage. |
| "More alerts are safer than fewer." | More alerts are noisier, and noise teaches the team to ignore them; every alert names an action, or it does not exist. |
| "The dashboard is enough, we check it daily." | A dashboard checked daily finds yesterday's outage; alerts find the outage while it is happening. |
| "Alerting on one spike is fine, better safe." | A spike that fires an alert trains the team to ignore the next one; the rule waits long enough to mean something. |

## Red flags

- A signal is measured but has no alert, or an alert has no owner.
- An alert fires on a single spike, or fires and nobody acts.
- The business signal — the one that says the service works — is not measured.
- An alert was never proven to fire and reach the right person.
- The alert list only grows and is never reviewed.

## Golden run

- **Input:** a Node service with a performance budget, a health endpoint, and no monitoring.
- **Expected output:** a dashboard with error, latency, saturation, and business panels; alert rules with lines, durations, and owners; a proven alert firing to the right person.
- **Pass criteria:** every signal has a panel and a budget line, every alert names an action and an owner, and the firing proof is recorded.
- **Cost:** medium — dashboard, rules, firing proof.
- **Context:** ~1226 tokens to load the full skill; ~33 tokens descriptions-first.

## Done means

- [ ] Errors, latency, saturation, and the business signal are all measured.
- [ ] Every panel shows the current value, the budget line, and recent history.
- [ ] Every alert names its signal, its line, its duration, and the person it reaches.
- [ ] An alert was proven to fire and reach the right person.
- [ ] Every alert names a real action, or it does not exist.
- [ ] The on-call rotation behind the alerts names a person at every hour.
- [ ] The dashboard came from the monitoring-dashboard template, and any change to the template is named.
