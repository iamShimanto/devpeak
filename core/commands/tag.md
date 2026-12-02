---
name: tag
description: "Tag a release in version control so the exact shipped code can be found again; use it with every release."
cost: low
model_tier: fast
group: ship
---

## Purpose

Tag a release in version control so the exact shipped code can be found again; use it with every release.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Creates the tag from the release version. |
| 2 | skill:version-tag | Cuts the tag with the reasoning, on green gates. |
| 3 | skill:release | Records the tag in the release notes. |

## Inputs

- The release version and the commit it ships.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: tag created — version, commit, release notes linked.
```

## Done means

- [ ] The tag points at the exact commit that shipped.
- [ ] The tag name matches the release version.
- [ ] The release notes link the tag.
