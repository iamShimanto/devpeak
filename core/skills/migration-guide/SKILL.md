---
name: migration-guide
description: Write the guide for moving from an old version or system — the steps in order, the breaking changes, and the rollback — so the upgrade works the first time; use it whenever a release breaks compatibility or a system is replaced.
invoked-by: model
cost: medium
---

## Purpose

An upgrade is a journey, and the migration guide is the map. It
says what changes, in what order, what breaks, and how to get back
if it goes wrong — because an upgrade without a guide is an
experiment run on production. A good guide is written before the
release, tested on a copy, and read by the person doing the
upgrade, not by the person who wrote the change.

This skill writes the guide using the migration-guide-doc template
(`core/templates/migration-guide-doc.md`). It is not the migration
skill: that skill writes the database migration itself. This one
writes the human guide for the people moving across it.

## Inputs

- The change: what breaks, what moves, and in what order.
- The migration itself, and its rollback.
- The migration-guide-doc template
  (`core/templates/migration-guide-doc.md`).
- A copy of the system to test the guide on.

## Steps

1. List every breaking change and every manual step the upgrade
   needs, from the actual changes — not from memory.
2. Order the steps: what must happen first, what can happen in
   parallel, and what must never be skipped.
3. Write the rollback for each step that changes state: how to get
   back, and how to know the rollback worked.
4. Test the guide on a copy of the system, following it exactly.
   Every place the tester stops is a missing step.
5. Write the guide from the template with the tested steps, the
   breaking changes up front, and the rollback beside each risky
   step.

## Outputs

- The migration guide, tested on a copy.
- The list of places where the tester stopped, fixed in the guide.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The changelog covers it." | The changelog says what changed. The guide says how to move across it, step by step. |
| "Upgrades are straightforward." | Straightforward until the third step fails and there is no way back written down. |
| "I will test it during the upgrade." | During the upgrade is production. The guide is tested on a copy, before. |
| "Rollback is obvious." | Rollback is obvious to the author. At 3am, with the system half-moved, it is not. |

## Red flags

- A guide written from memory instead of tested on a copy.
- A breaking change listed without its migration step.
- A state-changing step with no rollback.
- A step order that was never followed end to end.

## Golden run

- **Input:** the loans service moves from v1 to v2: the approve
  endpoint changes, the loan status values change, and the
  database needs a migration with a rollback.
- **Expected output:** the guide lists the breaking changes up
  front, the steps in order, the rollback for the migration, and
  the test run on a copy that passed.
- **Pass criteria:** every breaking change has its step; every
  state-changing step has a rollback; the guide was followed on a
  copy without stopping.
- **Cost:** medium — one change list, one test run on a copy, one guide.
- **Context:** ~878 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] Every breaking change has its migration step.
- [ ] Every state-changing step has a rollback.
- [ ] The guide was followed end to end on a copy.
- [ ] Breaking changes are listed up front.
