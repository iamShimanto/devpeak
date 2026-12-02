---
name: version
description: "Bump the project's version the semantic way and record what the bump means; use it with every release."
cost: low
model_tier: fast
group: ship
---

## Purpose

Bump the project's version the semantic way and record what the bump means; use it with every release.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Decides the bump from what changed: breaking, feature, or fix. |
| 2 | skill:version-tag | Cuts the tag with the reasoning, on green gates. |
| 3 | skill:release | Records the version in the changelog and the release notes. |

## Inputs

- What changed since the last version.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: version bumped — new version, reason, changelog updated.
```

## Done means

- [ ] The bump matches what changed: breaking, feature, or fix.
- [ ] The changelog entry matches the new version.
- [ ] The version is recorded in one place, not three.
