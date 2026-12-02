---
name: schema
description: "Design the data model for one feature: entities, fields, relations, indexes and what not to store; use it when a spec needs a data model before any table is created."
cost: low
model_tier: default
group: build
---

## Purpose

Design the data model for one feature: entities, fields, relations, indexes and what not to store; use it when a spec needs a data model before any table is created.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:data-lead | Owns the model: entities, relations, indexes, what not to store. |
| 2 | skill:schema-design | Runs the design flow and writes the model down. |

## Inputs

- The spec section for the feature.
- The existing model, so the new one fits it.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: data model written — entities, fields, relations, indexes, reviewed by the data lead.
```

## Done means

- [ ] The model is written down before any table exists.
- [ ] Relations and indexes are stated, not implied.
- [ ] What not to store is listed.
