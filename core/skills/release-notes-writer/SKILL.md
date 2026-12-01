---
name: release-notes-writer
description: Write the release notes for one release — what is new, what is fixed, and what to watch — in the users' language; use it when a release ships.
invoked-by: model
cost: low
---

## Purpose

Release notes are the release's announcement to its users. They
say what is new, what is fixed, and what to watch — in the users'
language, not the code's. A user reading them should be able to
decide whether to upgrade now, and what will be different when
they do.

This skill writes the notes using the release-notes template
(`core/templates/release-notes.md`). It is not the release skill:
that skill prepares the release — checklist, changelog, version.
This skill writes the notes the users read.

## Inputs

- The release: version, date, and the changes in it.
- The release-notes template
  (`core/templates/release-notes.md`).
- The breaking changes, from the changelog entry.

## Steps

1. List the changes in the release from the merged work.
2. Lead with what the user gains: the new capability, in one
   line each, in the user's words.
3. List the fixes the same way: what was broken, and what it does
   now.
4. Name the breaking changes and point at the migration guide —
   do not repeat the migration steps, link them.
5. Read the notes as a user deciding whether to upgrade: is the
   decision obvious from the notes alone?

## Outputs

- The release notes, in the users' language.
- The link to the migration guide for any breaking change.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The changelog is the release notes." | The changelog is the record. The notes are the announcement — shorter, and written for the reader deciding to upgrade. |
| "Users do not read release notes." | Users do not read them because the last set was a commit dump. A short true set gets read. |
| "The features speak for themselves." | Features speak only to the user who already upgraded. The notes are what convince them to. |
| "Breaking changes are in the changelog." | They are — and the notes must point at them, not hide them. |

## Red flags

- Notes written as a commit dump.
- A new feature described in code terms instead of user terms.
- A breaking change with no link to the migration guide.
- A fix listed that the user cannot observe.

## Golden run

- **Input:** release 0.3.0: search is new, the approve bug is
  fixed, and approve now requires the owner role.
- **Expected output:** the notes lead with search, name the fix,
  and point at the migration guide for the role change.
- **Pass criteria:** user language throughout; breaking change
  linked, not buried; every listed item is in the release.
- **Cost:** low — one change list, one set of notes.
- **Context:** ~756 tokens to load the full skill; ~35 tokens descriptions-first.

## Done means

- [ ] New capabilities lead, in the users' language.
- [ ] Fixes name what was broken and what it does now.
- [ ] Breaking changes link to the migration guide.
- [ ] Every listed item is in the release.
