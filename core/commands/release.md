---
name: release
description: Prepare a release: run the release checklist, write the changelog entry and PR description, bump the version, note rollout and rollback; use it when a reviewed, tested change is ready to ship.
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
| 1 | agent:producer | Owns the release: checklist, changelog, version, rollout and rollback. |
| 2 | skill:release | Runs the release flow from the changelog template. |

## Inputs

- The reviewed, tested change.
- The changelog template from core/templates/changelog.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: release prepared — checklist green, changelog entry written, version bumped, rollback noted.
```

## Done means

- [ ] The checklist is green with evidence for each item.
- [ ] The changelog entry says what changed and why.
- [ ] Rollout and rollback are written down before the release ships.
