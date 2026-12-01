---
name: upgrade-scan
description: Research the upgrade path between two versions — breaking changes, codemods, the order of steps, and the rollback — and write the plan the upgrade will follow; use it before any version moves.
invoked-by: model
cost: medium
---

## Purpose

A version move fails in the middle more often than at the start:
the third breaking change was never read, the codemod was never
run, the rollback was never written. This skill takes the
changelog-scan report and turns it into the ordered upgrade plan:
what changes first, what the codemod handles, what must be done by
hand, how the upgrade is proven, and how it is rolled back if it
goes wrong.

This skill plans the move; changelog-scan reads the notes. A plan
written without the changelog report behind it is a plan written
from memory, and the skill refuses that shape: no report, no plan.

## Inputs

- The changelog-scan report for the version range.
- The project as it stands: the code the breaking changes touch.
- The migration template (`core/templates/migration.md`).

## Steps

1. Take the changelog-scan report and mark each breaking change
   with where it touches this project: the files, the tests, the
   config. A breaking change with no touchpoint is marked
   not-applicable, not left out.
2. Order the steps: codemods first (they are mechanical), then the
   hand changes in dependency order, then the config changes. A
   step that depends on another step lists it.
3. For each step, write how it is proven: the test, the command, or
   the check that shows the step worked. A step with no proof is a
   step nobody can tell worked.
4. Write the rollback: how to get back to the old version, what
   must be reversed in which order, and what data (if any) cannot
   be rolled back. A rollback that was never written is a rollback
   that will be invented under pressure.
5. Name the owner and the window: who runs the upgrade, and when
   the service may be down or degraded. An upgrade with no owner is
   an upgrade nobody is responsible for.
6. Hand the plan to the team. The plan is followed in order; a step
   skipped without a written reason is a deviation, not a shortcut.

## Outputs

- The upgrade plan: ordered steps, each with its proof.
- The rollback: the reverse order, with what cannot be rolled back.
- The owner and the window.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will upgrade and fix what breaks." | Fixing what breaks after the upgrade is the failure mode this skill prevents. The plan names the breaks first. |
| "The codemod handles everything." | A codemod handles the mechanical part. The hand changes and the config are still the plan's job. |
| "Rollback is just reinstalling the old version." | Reinstalling the old version does not reverse a migration or restore changed data. The rollback is written, not assumed. |
| "The upgrade is small, it does not need a plan." | A small upgrade with no rollback is a small upgrade that can still take the service down. |

## Red flags

- A plan written with no changelog report behind it.
- A step with no proof.
- A rollback missing, or "reinstall the old version" with no detail.
- Steps in an order their dependencies do not support.
- An upgrade with no owner and no window.

## Golden run

- **Input:** the project moves PostgreSQL 15 to 16, with the
  changelog-scan report listing two breaking changes and one
  behaviour change.
- **Expected output:** the plan orders the steps (backup first,
  then the codemod-equivalent config change, then the hand change
  in the query layer, then the proof queries); each step names its
  proof; the rollback lists the reverse order and names the one
  thing that cannot be rolled back (a migration already applied to
  live data); owner and window named.
- **Pass criteria:** every breaking change mapped to a touchpoint,
  steps in dependency order, each step with a proof, rollback
  written with its limits, owner and window named.
- **Cost:** medium — one report read, one plan written.
- **Context:** ~1101 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] Every breaking change is mapped to its touchpoint or marked not-applicable.
- [ ] Steps are in dependency order, codemods first.
- [ ] Every step names its proof.
- [ ] The rollback is written, with what cannot be rolled back.
- [ ] Owner and window are named.
