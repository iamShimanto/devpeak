---
name: migration
description: "Write one safe database migration: forward-only, re-runnable where possible, with a rollback note and a test on a copy first; use it when an approved design needs to change the schema."
cost: low
model_tier: default
group: build
---

## Purpose

Write one safe database migration: forward-only, re-runnable where possible, with a rollback note and a test on a copy first; use it when an approved design needs to change the schema.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:database-engineer | Writes the migration from the approved design. |
| 2 | skill:migration | Runs the migration flow from the migration template. |

## Inputs

- The approved design change.
- The migration template from core/templates/migration.md.
- A copy of the database to test on first.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: migration written — forward run tested on a copy, rollback note written, reviewed.
```

## Done means

- [ ] The migration is forward-only and was tested on a copy first.
- [ ] A rollback note exists.
- [ ] No data is lost by the migration as written.
