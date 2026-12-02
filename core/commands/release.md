---
name: release
description: "Prepare a release: run the release checklist, write the changelog entry and PR description, bump the version, note rollout and rollback; use it when a reviewed, tested change is ready to ship."
cost: medium
model_tier: default
group: ship
---

## Purpose

Prepare a release: run the release checklist, write the changelog entry and PR description, bump the version, note rollout and rollback; use it when a reviewed, tested change is ready to ship.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:shield-engineer | Runs the Shield gate: `python3 scripts/peak_shield.py` must be green before the release proceeds. |
| 2 | skill:shield-scan | Triages the gate result; a BLOCK finding stops the release unless the security-director grants a written, dated, owned exception. |
| 3 | agent:producer | Owns the release: checklist, changelog, version, rollout and rollback. |
| 4 | skill:release | Runs the release flow from the changelog template. |
| 5 | skill:release-rollout | Plans the rollout in stages, with the start signal per stage and the stop signal for the whole rollout. |

## Inputs

- The reviewed, tested change.
- The Shield gate result: green, or a written exception from the security-director.
- The changelog template from core/templates/changelog.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: release prepared — checklist green, Shield gate green, changelog entry written, version bumped, rollback noted.
```

## Done means

- [ ] The checklist is green with evidence for each item.
- [ ] The Shield gate is green, or a written, dated, owned exception covers the red result.
- [ ] The changelog entry says what changed and why.
- [ ] Rollout and rollback are written down before the release ships.
