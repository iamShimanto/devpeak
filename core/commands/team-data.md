---
name: team-data
description: "Run the data crew for one feature: the data lead owns the model, the database engineer owns the schema and migrations; use it when a feature changes what is stored."
cost: medium
model_tier: default
group: team
---

## Purpose

Run the data crew for one feature: the data lead owns the model, the database engineer owns the schema and migrations; use it when a feature changes what is stored.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:data-lead | Owns the data model, integrity, migrations and query performance. |
| 2 | agent:database-engineer | Writes the schema changes and migrations. |
| 3 | skill:schema-design | Runs the design flow. |
| 4 | skill:migration | Runs the migration flow. |

## Inputs

- The spec section for the feature.
- The existing data model.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: data crew finished — model designed, migrations written and tested on a copy, reviewed.
```

## Done means

- [ ] The model was designed before any table changed.
- [ ] Migrations are forward-only and tested on a copy first.
- [ ] The work is handed to review.
