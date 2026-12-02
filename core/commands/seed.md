---
name: seed
description: "Seed a database with the data a feature needs to demo or test: realistic rows, repeatable, safe to re-run; use it when a feature needs data before it can be shown or tested."
cost: low
model_tier: default
group: build
---

## Purpose

Seed a database with the data a feature needs to demo or test: realistic rows, repeatable, safe to re-run; use it when a feature needs data before it can be shown or tested.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:database-engineer | Writes the seed from the data model. |
| 2 | skill:seed-data | Writes the seed from the data model, idempotent by natural key, and keeps it with the migration flow so it stays repeatable. |

## Inputs

- The data model and the rows the feature needs.
- The migration template from core/templates/migration.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: seed written — realistic rows, re-runnable, demo and tests use it.
```

## Done means

- [ ] Seed rows look like real data, not filler.
- [ ] Running the seed twice changes nothing the second time.
- [ ] No real user data is used as seed data.
