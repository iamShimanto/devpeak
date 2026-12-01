---
name: changelog-scan
description: Read the release notes and changelog between the version in use and the target version — breaking changes, deprecations, and migration notes — and list what the upgrade must handle; use it before any version moves.
invoked-by: model
cost: low
---

## Purpose

A version move is a list of small breakages, and the changelog is
where they are written down — if anyone reads it before the upgrade
instead of after. This skill reads the release notes between the
version in use and the target version and lists what the upgrade
must handle: breaking changes, deprecations, behaviour changes, and
migration notes, each with the version it arrived in.

This skill reads notes; it does not plan the move. The upgrade-scan
skill takes this list and turns it into the ordered upgrade plan
with its rollback. A changelog-scan that finds no breaking changes
has still done its job — the report says "none found between these
versions", with the versions named, so the next reader knows the
range that was checked.

## Inputs

- The library or tool, the version in use, and the target version.
- Its changelog or release notes, from the project's own releases.
- The changelog-scan template
  (`core/templates/changelog-scan.md`).

## Steps

1. Record the version in use and the target version, exactly. A
   range with a fuzzy end ("latest") is not a range.
2. Read every release note between the two versions, in order. Do
   not skip minor versions — a breaking change hides in a minor
   release more often than in a major one.
3. List every breaking change with the version it arrived in and
   what it breaks in this project. A breaking change that does not
   touch this project is listed as not-applicable, not left out.
4. List every deprecation with its removal version, and every
   behaviour change that could change a test result.
5. Copy the migration notes the project itself publishes, with
   their source. A migration note from a third party is marked as
   third-party, not as the project's own guidance.
6. Write the report from the template and hand it to upgrade-scan
   where a move is planned, or to the spec-writer where the version
   choice is being decided.

## Outputs

- The changelog report: breaking changes, deprecations, behaviour
  changes, migration notes — each with its version.
- The not-applicable list: breaking changes that do not touch this
  project, named so the check is visible.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It is only a minor version, nothing breaks." | Minor versions break things. The changelog is the check, not the version number. |
| "I will read the notes if the upgrade fails." | Reading after the failure means the failure was the discovery method. |
| "The major version notes are enough." | A breaking change that arrived in a minor release is still a breaking change. |
| "Nobody reads changelogs for this library." | Then nobody knows what changed, and the upgrade is a guess. |

## Red flags

- A version range with a fuzzy end.
- A minor version skipped in the read.
- A breaking change left out because it "probably does not affect us".
- A migration note from a third party presented as the project's own.
- An upgrade planned with no changelog report behind it.

## Golden run

- **Input:** the project runs Next.js 15 and the plan moves to 16.
- **Expected output:** the report lists the breaking changes
  between 15 and 16 with their versions, marks two as
  not-applicable to this project, lists one deprecation with its
  removal version, and copies the project's own migration note with
  its source.
- **Pass criteria:** the range is exact, every release between the
  versions was read, every breaking change is listed or marked
  not-applicable, migration notes carry their source.
- **Cost:** low — one changelog read, one report.
- **Context:** ~1056 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] The version range is exact at both ends.
- [ ] Every release between the versions was read, in order.
- [ ] Every breaking change is listed or marked not-applicable.
- [ ] Deprecations carry their removal versions.
- [ ] Migration notes carry their source.
