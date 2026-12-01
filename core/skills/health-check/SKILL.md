---
name: health-check
description: Define and run the health check for one service — its endpoint, its dependency checks, and what healthy actually means; use it after every deploy and whenever a service feels wrong.
invoked-by: both
cost: low
---

## Purpose

Healthy is a claim the service must prove, not a feeling the deployer has. Health-check defines the proof: an endpoint that answers, a check on each dependency the service needs, and a clear line between healthy, degraded, and down — so the deploy, the monitor, and the load balancer all read the same answer. A health endpoint that always answers 200 is a health endpoint that lies, and the first time it lies is the first time a broken service keeps getting traffic.

The check also has to be cheap and safe. It runs often, so it must not write data, must not run a slow query, and must not hold a secret. A health check that writes to the database turns a monitoring probe into a load test.

## Inputs

- The service and its health endpoint.
- The dependencies the service needs: database, queue, cache, and what each one proves.
- The template in core/templates/health-check.md.

## Steps

1. Write the health endpoint from the health-check template: a read-only probe that answers with the service status, its version, and one line per dependency — up or down, with the time the check ran.
2. Give each dependency a cheap probe: a short query that proves the connection works, never a full scan, never a write. A probe that writes data is a probe that changes what it measures.
3. Define the three states and what each one does: healthy means traffic flows, degraded means traffic flows but someone is told, down means traffic stops. A state with no action is a label, not a check.
4. Call the endpoint from outside the service — the way the deploy and the monitor will — and confirm the answer matches the service's real state: healthy when it works, down when a dependency is stopped.
5. Prove the lie is impossible: stop one dependency and confirm the endpoint stops claiming healthy. A check that stays green with a dead database is a check that must be fixed before the deploy.
6. Record the endpoint, the states, and the probe results in the release checklist, so the deploy-verification step can call exactly this endpoint.

## Outputs

- A health endpoint that answers with status, version, and one line per dependency.
- A probe for each dependency that is cheap and read-only.
- Three states — healthy, degraded, down — each with its action.
- Proof that a dead dependency turns the answer down.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The service answers, so it is healthy." | Answering is not healthy; the endpoint must prove its dependencies work, or it lies about the service. |
| "A database write in the probe proves more." | A write in a probe changes the data it checks and loads the database on every call; the probe reads, never writes. |
| "Degraded is just healthy with a warning." | Degraded with no action is healthy with a lie attached; each state names what happens next. |
| "We will test the down case when it happens." | The down case tested now is a rehearsal; the down case tested when it happens is the incident. |

## Red flags

- The endpoint answers healthy while a dependency is down.
- A probe writes data, runs a slow query, or holds a secret.
- The states are named but no state changes what happens to traffic.
- The endpoint is only ever called from inside the service.
- The deploy has no health endpoint to call, so the live check is a guess.

## Golden run

- **Input:** a Node service with no health endpoint, backed by Postgres and a queue.
- **Expected output:** an endpoint answering status, version, and one line per dependency; cheap read-only probes; the endpoint turning down when Postgres is stopped.
- **Pass criteria:** the endpoint answers from outside the service, each dependency has a probe, and the stopped-database proof shows the answer turning down.
- **Cost:** low — endpoint, probes, down-proof.
- **Context:** ~1173 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] The endpoint answers with status, version, and one line per dependency.
- [ ] Every probe is cheap and read-only, and no probe writes data.
- [ ] Healthy, degraded, and down each name what happens to traffic.
- [ ] The endpoint is called from outside the service, the way the deploy will call it.
- [ ] Stopping one dependency turns the answer down — proven, not assumed.
- [ ] The endpoint and its states are recorded in the release checklist.
- [ ] The check came from the health-check template, and any change to the template is named.
