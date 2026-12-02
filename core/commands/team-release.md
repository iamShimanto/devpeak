---
name: team-release
description: "Run the release crew for a version: the producer owns the release, the quality director owns the gate; use it when a version is ready to ship."
cost: medium
model_tier: default
group: team
---

## Purpose

Run the release crew for a version: the producer owns the release, the quality director owns the gate; use it when a version is ready to ship.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Owns the release: checklist, changelog, version, rollout and rollback. |
| 2 | agent:quality-director | Owns the gate: shippable or not, on the evidence. |
| 3 | skill:release | Runs the release flow. |

## Inputs

- The reviewed, tested changes for the version.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: release crew finished — checklist green, changelog written, version bumped, shipped.
```

## Done means

- [ ] The gate was passed on evidence, not on a promise.
- [ ] The changelog says what changed and why.
- [ ] Rollout and rollback are written down.
