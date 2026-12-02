---
name: docker
description: "Containerise one service: write its image definition and compose file from the release checklist, then verify the image builds and the service answers health; use it when a service needs to ship as a container."
cost: medium
model_tier: default
group: ship
---

## Purpose

Containerise one service: write its image definition and compose file from the release checklist, then verify the image builds and the service answers health; use it when a service needs to ship as a container.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:docker-engineer | Writes the image definition and proves the image builds. |
| 2 | skill:docker-setup | Writes the image definition and compose file from the templates, and proves the build and the health proof. |
| 3 | skill:health-check | Proves the running container answers health with the deployed version. |
| 4 | skill:release | Records the image in the release checklist. |

## Inputs

- The service and its runtime needs.
- The release checklist for the service.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: container built — image builds, service answers health inside the container, recorded in the release.
```

## Done means

- [ ] The image builds from a clean checkout.
- [ ] The service answers health inside the container.
- [ ] No secret is baked into the image.
