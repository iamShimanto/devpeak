---
name: changelog
description: "Write the changelog entry for a change: what changed, why, and what it affects; use it with every release and every user-visible fix."
cost: low
model_tier: fast
group: ship
---

## Purpose

Write the changelog entry for a change: what changed, why, and what it affects; use it with every release and every user-visible fix.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Writes the entry: what changed, why, what it affects. |
| 2 | skill:release | Keeps the entry in the changelog format. |

## Inputs

- The change and who it affects.
- The changelog template from core/templates/changelog.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: changelog entry written — what, why, who it affects.
```

## Done means

- [ ] The entry says what changed in plain words.
- [ ] Breaking changes are named as breaking.
- [ ] The entry is in the changelog before the release ships.
