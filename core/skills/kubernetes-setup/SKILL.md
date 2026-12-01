---
name: kubernetes-setup
description: Write the Kubernetes manifests for one service — deployment, service, and config — with resource limits, health probes, and a rollout that can roll back; use it when a service moves to a cluster and whenever its manifests change.
invoked-by: both
cost: high
---

## Purpose

A cluster does not forgive a manifest written by guesswork. Kubernetes-setup writes the manifests a service needs — deployment, service, config, and secrets by reference — with the numbers the cluster must have: resource requests and limits, replica counts, probe paths and timings, and a rollout strategy that keeps the old version serving until the new one proves itself. A manifest without limits lets one service eat the cluster; a manifest without probes lets a broken pod keep getting traffic.

The manifests are also the deploy's contract with the cluster. They are written from the project's real values — image tag, port, health path — and they are applied the same way every time, from version control, never by hand. A manifest applied by hand is a manifest the repository does not know about, and the next apply will undo it without warning.

## Inputs

- The service: its image, its port, its health endpoint.
- The cluster: its namespace, its resource shape, and how traffic reaches it.
- The config values the service needs, and where its secrets live (by reference, never in the manifest).

## Steps

1. Write the deployment manifest: the pinned image, the replica count, resource requests and limits, and the rollout strategy — rolling update with a max surge and a max unavailable that keep the service up during the change.
2. Wire the health probes to the health-check skill's endpoint: a readiness probe that keeps traffic away until the service is ready, and a liveness probe that restarts a pod that has truly stuck — with timings that give the service time to start before judging it.
3. Write the service manifest for the port the deployment serves, and the config manifest for the values the service reads. Secrets go by reference to the secret store; no secret value ever appears in a manifest.
4. Check the manifests before they are applied: the image tag matches the reviewed release, the limits are set, the probes point at a real endpoint, and no manifest holds a secret.
5. Apply from version control, in the order the cluster needs — config first, then deployment — and watch the rollout until every new pod is ready and the old ones are gone.
6. Prove the rollback path: the rollout history shows the previous version, and the undo command names it. A rollout with no way back is a deploy with no rollback plan.

## Outputs

- Deployment, service, and config manifests, written from the project's real values.
- Readiness and liveness probes wired to the real health endpoint.
- A rollout that keeps the service up, with the previous version kept for undo.
- A check that no manifest holds a secret value.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Limits can wait until the service is busy." | A service without limits eats the cluster the first time it is busy; limits are set before the first deploy. |
| "Probes are optional — the pods start fine." | A pod that starts but never becomes ready still gets traffic without a readiness probe; the probes are part of the manifest. |
| "Applying by hand is faster for one change." | A hand-applied manifest is invisible to the repository, and the next apply undoes it; every apply runs from version control. |
| "Secrets in the manifest are fine, the cluster is private." | A manifest is a file that gets copied and reviewed; secrets live in the secret store and are named by reference only. |

## Red flags

- A manifest has no resource requests or limits.
- A probe points at an endpoint that does not exist, or the timings restart a pod that is still starting.
- A secret value appears in a manifest instead of a reference.
- The image tag is unpinned, or does not match the reviewed release.
- The rollout cannot be undone, or the previous version is not kept.

## Golden run

- **Input:** a Node service with a /health endpoint, running on a cluster with a namespace and a secret store.
- **Expected output:** deployment, service, and config manifests with limits, readiness and liveness probes, a rolling update strategy, and secrets by reference only.
- **Pass criteria:** the manifests apply from version control, every pod becomes ready, the rollout keeps the service up, and the previous version is available for undo.
- **Cost:** high — manifests, probes, rollout proof, rollback proof.
- **Context:** ~1327 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] Every manifest names the pinned image that matches the reviewed release.
- [ ] Resource requests and limits are set for the service.
- [ ] Readiness and liveness probes point at the real health endpoint with sane timings.
- [ ] No secret value appears in any manifest; secrets are references only.
- [ ] The manifests applied from version control, in the right order.
- [ ] The rollout kept the service up, and every new pod became ready.
- [ ] The previous version is kept and the undo command names it.
- [ ] The manifests are committed with the project, and any change to them is reviewed.
