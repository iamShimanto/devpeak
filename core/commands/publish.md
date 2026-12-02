---
name: publish
description: "Publish a release: make the version public, announce it where users look, and link the changelog; use it when the release is ready to be seen."
cost: medium
model_tier: default
group: ship
---

## Purpose

Publish a release: make the version public, announce it where users look, and link the changelog; use it when the release is ready to be seen.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Owns the publish: version public, announcement, changelog linked. |
| 2 | skill:release-rollout | Moves the version to users in stages, on green signals. |
| 3 | skill:release | Keeps the announcement tied to the changelog entry. |

## Inputs

- The prepared release and where its users look.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: release published — version public, announcement out, changelog linked.
```

## Done means

- [ ] The published version is the version that was reviewed and tested.
- [ ] The announcement links the changelog, not a guess at it.
- [ ] The publish is recorded in the release notes.
