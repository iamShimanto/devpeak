---
name: schema-design
description: Design the data model for one feature — entities, fields, relations, indexes, and what not to store on PostgreSQL; use it when a spec needs a data model before any table is created.
invoked-by: both
cost: low
---

## Purpose

A good data model is decided before the first table exists, because every migration after that is a correction. This skill designs the model for exactly one feature in one run — its entities, their fields, their relations, and the indexes the feature's real reads need. It also names what the feature must not store, which is as much a design decision as what it stores: secrets, plain-text passwords, and data the product has no right to keep never reach a table.

The output is a design, not a migration. The migration skill turns this design into a safe, forward-only migration; this skill names the migration skill rather than repeating its steps. The crud-module skill builds the feature on top of this model.

## Inputs

- The approved spec, with the feature's data needs: what it stores, what it reads, what it writes.
- The feature's access patterns: what gets read often, what gets written often, and what must never be slow.
- The existing schema, so the new model fits what already exists instead of duplicating it.
- The project's data and security rules.

## Steps

1. Read the spec section for this feature. List every piece of data it needs to keep, and for each one, ask whether it is stored, derived, or does not belong in the system at all.
2. Name the entities: one per real thing the feature tracks, named after the domain, not after the implementation. If an entity needs a diagram with twenty boxes to explain, it is two models — split it now.
3. Define the fields for each entity: name, type, whether it is required, and the rule that makes a value valid. Mark the fields that identify a record and the fields that must be unique.
4. Define the relations: how entities connect, in which direction, and what happens to the related rows when one side is deleted. A relation that points both ways without a reason is a mistake — pick the direction the feature actually uses.
5. Add the integrity rules: constraints and uniqueness where the data must hold at the database level, not only in application code. If a rule can only be checked in the application, write down why.
6. Add the indexes the feature's real reads need: one per hot query, named after the query it serves. Do not add an index for a query nobody runs — it is a write tax, not a safety net.
7. Write the "do not store" list: secrets, plain-text passwords, full tokens, and anything the spec does not ask the feature to keep. Passwords are stored as a hash with a salt, never as the value itself.
8. Write the design down as one document: entities, fields, relations, integrity rules, indexes with their queries, and the do-not-store list. Include one example record per entity so a reader can see the shape.
9. Check the design against the existing schema: no duplicated entity, no field that already lives elsewhere under another name, no relation that contradicts an existing one. Fix the overlaps now, while they are cheap.
10. Hand the design to the data lead for review, with the access patterns attached. Do not start the migration until the review verdict is in.

## Outputs

- One written data-model design for the feature: entities, fields, relations, integrity rules, and indexes.
- A do-not-store list, with the reason for each exclusion.
- One example record per entity, showing the shape a reader can check.
- A handoff to the data lead, with the access patterns attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The model is obvious, build the tables straight away | A model that was never written down is a model nobody reviewed — the first migration becomes the review |
| Add indexes for every column, just in case | Every index is a write tax and a maintenance cost; an index without a query is pure overhead |
| Store the extra field, it might be useful later | Data stored without a purpose is data that must be protected, migrated, and eventually deleted |
| Integrity can live in the application only | Application checks are bypassed by every other path to the database; the database is the last guard |

## Red flags

- An entity nobody can explain in one plain sentence.
- A relation that points both ways with no reason given.
- A field duplicated from another table under a different name.
- An index with no query named to justify it.
- A secret, a plain-text password, or a full token in the field list.
- The design was never written down — the tables were built from memory.

## Golden run

- **Brief/input:** the spec asks for a simple task list: tasks have a title, a status, and an owner; the feature lists a user's tasks often and looks up one task by id.
- **Expected output shape:** a design document naming a tasks entity with its fields and a status rule, a relation to the users entity, a uniqueness rule where it applies, an index serving the list-by-owner query, a do-not-store list, and one example task record.
- **Pass criteria:** every field has a type and a required-or-optional mark, every relation names its direction and delete behaviour, every index names the query it serves, and the do-not-store list covers secrets and plain-text passwords.
- **Cost:** low — one focused run, one focused run, local only, no external calls.
- **Context:** ~1588 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] Every entity is named after the domain and explainable in one plain sentence.
- [ ] Every field has a name, a type, a required-or-optional mark, and a validation rule.
- [ ] Every relation names its direction and what happens on delete.
- [ ] Integrity rules are stated at the database level where the data must hold.
- [ ] Every index names the query it serves; no index exists without one.
- [ ] The do-not-store list covers secrets, plain-text passwords, and full tokens.
- [ ] One example record per entity shows the shape a reader can check.
- [ ] The design was checked against the existing schema for duplicates and contradictions.
- [ ] The design was handed to the data lead and not built on before its verdict.
- [ ] No migration was written from this design until the design was reviewed.
