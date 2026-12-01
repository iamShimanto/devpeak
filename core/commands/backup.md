---
name: backup
description: Back up a project's data: take a copy, prove the copy restores, and record where it lives; use it on a schedule and before any risky change.
cost: low
model_tier: default
group: ship
---

## Purpose

Back up a project's data: take a copy, prove the copy restores, and record where it lives; use it on a schedule and before any risky change.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:database-engineer | Takes the backup from the data model. |
| 2 | skill:migration | Keeps the backup with the migration flow so it stays repeatable. |

## Inputs

- The data to back up and where the copy must live.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: backup taken — copy stored, restore proven on a copy, location recorded.
```

## Done means

- [ ] The backup was taken from the live data, not from a stale copy.
- [ ] The restore was proven on a copy, not assumed.
- [ ] The backup location is recorded where the team can find it.
