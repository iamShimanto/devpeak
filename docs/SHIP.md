# Ship and operate

DevPeak ships a service the same way every time: gates, build,
migrations, switch, live check, record — and a rollback plan written
before the deploy, not during the outage. This guide explains the
Ship and operate family (24 skills), the crew (8 agents), the
templates, and the tool (`scripts/peak_ship.py`).

## The deploy, in order

One deploy is a sequence, not a moment. The order is fixed, and a
step that fails stops the deploy at that step:

1. **Gates** — code-review verdict APPROVED, tests green, Shield gate
   green, release checklist complete, environment audit green. A
   missing gate stops the deploy and names what is missing.
2. **Build** — the production artefact, built from the reviewed commit
   or tag, never from a local copy. The artefact's identity (image
   tag, build id, version) is recorded, so the deploy traces back to
   the exact change.
3. **Migrations** — before the new code serves traffic. A migration
   that fails stops the deploy before the switch.
4. **Switch** — traffic moves in the checklist's order, one service at
   a time, never all at once.
5. **Live check** — health endpoint, main pages, login, the new
   behaviour visible, and the one metric that says the version works.
   A failed check rolls back now; it never waits to see if the errors
   settle.
6. **Record** — version, time, artefact, migration results, and the
   live-check result, in the release checklist.

The skills that own each step: `deploy-checklist` writes the list,
`deploy` runs it, `deploy-verification` proves the live service,
`rollback-plan` is the way back, `env-audit` proves the target is
ready, and `release` prepares the package (checklist, changelog,
version, rollout note, rollback note).

## Containers

`docker-setup` writes the image definition and the compose file from
the templates (`core/templates/dockerfile.md`,
`core/templates/docker-compose.md`): pinned base image, one install
step, a non-root user, the health endpoint exposed, and an ignore file
that keeps secrets, local environment files, and build caches out of
the image. The proof is a build from a clean checkout and a container
that answers health — a build that only works with a warm cache is a
build that will fail on the deploy machine. No secret is ever baked
into an image; secrets arrive through the environment.

`kubernetes-setup` writes the manifests — deployment, service,
config — with resource requests and limits, readiness and liveness
probes wired to the real health endpoint, and a rolling update that
keeps the old version serving until the new one proves itself.
Secrets go by reference to the secret store, never as values in a
manifest. Manifests are applied from version control, in the right
order, and the previous version is kept for undo.

## CI

`ci-setup` writes the pipeline from the template
(`core/templates/ci-workflow.md`): install, lint, typecheck, test,
build, and the studio checks — each step with the exact command, each
step required, least-privilege permissions, and the merge blocked while
any required step is red. Every step the pipeline runs is a step a
developer can run locally with the same command, so a red pipeline is
never a mystery. The proof is a scratch branch with a deliberately
failing test that goes red and stays unmerged — a gate never tested
is a gate assumed.

The studio's own pipeline (`.github/workflows/validate.yml`) is the
example: validate, sync-drift check, hook tests, Shield scan and
fixtures, evals, the three self-tests (memory, context, research),
the context-metrics report, and the Peak Ship self-test. The
`release-gate` job runs the full Shield suite on every tag — a red
Shield result blocks the tag.

## Health and monitoring

`health-check` defines the proof that a service is healthy: an
endpoint answering status, version, and one line per dependency,
with three states — healthy (traffic flows), degraded (traffic
flows, someone is told), down (traffic stops). Each dependency gets
a cheap, read-only probe. The down case is proven, not assumed: stop
one dependency and confirm the endpoint stops claiming healthy.

`monitoring-setup` picks the signals — errors, latency, saturation,
and the business signal that says the service is doing its job —
builds the dashboard (`core/templates/monitoring-dashboard.md`), and
writes the alert rules: signal, line, duration before firing, and
the person reached. Every alert names a real action, and an alert is
proven to fire and reach the right person. The alert list is reviewed
on a schedule; an alert that fires without action is removed.

`uptime-slo` sets the target as a number with its error budget in
minutes per period. While budget remains, the team ships; when the
budget is spent, shipping pauses and reliability work comes first.

`logging-setup` gives the service one log shape — time, level,
service, request id, message — with levels that mean something and
a redaction list that keeps secrets, tokens, and personal data out
of the logs. The redaction is proven with a fake credential logged
through the logger: the output holds the field name and a redacted
marker, never the value.

`cost-monitor` watches what the service costs to run — compute,
storage, traffic, third-party calls — against the budget, per
service, every month. An overrun names its driver (the resource and
the change that moved it) and its fix, with an owner and a date.
Running costs are kept apart from decision costs: `cost-scan`
(Phase 8) prices options before they are chosen; this skill watches
what runs.

## Rollback, incidents, and the way back

`rollback-plan` is written before the deploy: the last good version
and its artefact, the steps in order (stop, restore, reverse the
migrations, prove), the decider, the trigger evidence, and a time
budget. The plan is rehearsed on a copy where one exists, or walked
through with the team where it does not.

`incident-comms` runs the communication on the plan's schedule: the
first message within minutes, updates at the interval the plan
names (even when nothing changed), separate messages per audience
(users, team, manager), and the all-clear only after the service is
proven back. What is unknown is stated as unknown, never as fact.

`postmortem` is written within days, blameless: a timeline built
from logs and alerts, the cause with evidence, three honest lists
(what went well, badly, and by luck), and changes with owners and
dates. The lesson is recorded as an instinct in Peak Memory, so the
next session does not repeat the mistake.

`on-call-handover` makes a rotation change a real transfer: services
and their state, what is already broken, fragile areas, recent
changes, and the escalation path with contacts — read, questioned,
and confirmed, with the incoming person able to receive alerts,
reach the dashboards, and run a rollback.

`backup-plan` and `restore-runbook` work as a pair: the plan names
what is copied, how often, where it lives, and how long it is kept;
the runbook restores to a safe place first, proves the copy, and
only then cuts over with writes stopped. A backup that has never
been restored is a backup assumed to work — the proof runs on a
schedule.

`disaster-recovery` covers what the normal plans do not: region
loss, data loss, provider loss. Each disaster has a declaring
signal, one decider and one runner, an order of return, and targets
as numbers (how much data may be lost, how long the return may
take). The plan is rehearsed on a schedule, against copies, and
fixed from the rehearsal.

`load-test` finds the breaking point before users do: a traffic
shape built from real use, staged ramp-hold-peak against a copy of
the service (never production), measurements at each stage, and a
fix for the resource that failed first, with an owner and a date.

## Release and rollout

The `release` skill prepares: checklist, changelog entry, PR
description, version bump with one line of reasoning, rollout note,
rollback note. `release-rollout` moves the version to users in
stages — a small first share, then more — each stage starting on its
signals (error rate, latency, business signal inside their range
for the window), never on a timer. The stop signal hands the
rollback-plan skill the failure. `version-tag` cuts the tag from
what changed (breaking, feature, fix) on green gates, and a pushed
tag is never moved — a mistake earns a new version.

The `/release` command runs the Shield gate first: a red Shield
result blocks the tag, unless the security-director grants a
written, dated, owned exception.

## The tool: peak_ship.py

`scripts/peak_ship.py` (stdlib only) is the deploy tool for small
services — the honest local equivalent of a container or VPS
deploy, with the same order and the same rollback rule. It deploys
into versioned release directories under `.devpeak/ship/`:

```bash
# Deploy version 0.3.0 from ./build, on port 8100
python3 scripts/peak_ship.py --root <project> deploy \
  --version 0.3.0 --source ./build --port 8100

# Check health (optionally: expect a version)
python3 scripts/peak_ship.py --root <project> health \
  --port 8100 --expect-version 0.3.0

# Roll back to the previous version, proven by health
python3 scripts/peak_ship.py --root <project> rollback --port 8100

# Prove the tool itself, in a fresh temp dir
python3 scripts/peak_ship.py self-test
```

The service starts with `node server.js` by default (`--start`
overrides it) and must serve `GET /health` answering JSON with
`"status": "healthy"` and a `"version"` field. The health check
reads only 127.0.0.1. A deploy whose health check fails rolls back
to the previous version automatically, then reports the failure —
a bad deploy never stays live. State lives in
`.devpeak/ship/state.json`: current and previous versions, the
running pid, and the deploy history.

The self-test proves the whole flow: a good version deploys, a bad
version fails health and rolls back on its own, a fixed version
deploys, and a manual rollback returns to the good version — all
proven by the health check at each step.

## What is not proven here

Docker and Kubernetes are not available on this VM, so the
container and cluster skills are written and statically validated
(validator + evals + Shield + hook), not executed against a real
runtime — the proof run uses `peak_ship.py` as the local
equivalent, and says so. A real live-VPS deploy proof needs Sir's
go and his VPS. A live harness run of `/docker`, `/ci`, or
`/deploy` needs a real harness on Sir's machine.
