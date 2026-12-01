---
name: project-memory
description: Keep the project's durable memory true — add, correct, or remove facts in facts.md with their reasons and dates; use it when a decision changes, a convention is set, or a fact is found wrong.
invoked-by: both
cost: low
---

## Purpose

`facts.md` is the project's durable memory: the stack choices, the
conventions, the past incidents. It only works if it stays true — a fact
that was right in January and wrong in December is a trap, not a memory.
This skill keeps it true: add a fact when one is decided, correct one
when it changes, delete one when it is no longer true, each time with the
reason and the date.

A correction is not a silent rewrite. The old wording stays visible in
the entry's history note — what changed, when, and why — because a later
reader needs to know what the project used to believe. A fact corrected
without a trace is a fact nobody can trust.

This skill maintains facts. It records one new fact in passing (that is
remember), writes the session record (that is session-summary), and turns
repeated corrections into rules (that is instinct-create).

## Inputs

- The change: the fact to add, correct, or delete, with its reason.
- The current `facts.md`, read before any change.
- The project-memory template (`core/templates/project-memory.md`).

## Steps

1. Read `facts.md` before changing it. A change made without reading the
   file first can duplicate a fact that already exists, or contradict one
   that stands.
2. For an addition: check with memory-search that the fact does not already
   exist. If it does, correct it instead of adding a second copy.
3. For a correction: keep the old wording in a history note in the
   History section of `facts.md` — "was X until <date>, changed because
   <reason>" — then write the new wording with today's date. Never
   silently rewrite.
4. For a deletion: delete it in the same conversation it is found wrong,
   and say so. A wrong fact that stays is a wrong decision made again
   later. If the deletion would orphan an approved instinct that cites the
   fact, raise it — the instinct may need review too.
5. Every entry keeps its reason and its date. A fact added without a reason
   is a rumour; refuse to write it, and ask for the reason instead.
6. After the change, read `facts.md` back and confirm the file is true:
   no duplicates, no contradictions, no entry without a reason or a date.
7. If the change contradicts an approved instinct, raise it before
   finishing — the instinct may now be wrong, and only the user decides
   that.

## Outputs

- `facts.md`, true: additions, corrections, and deletions recorded with
  reasons and dates.
- A short note to the user: what changed and why.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll just edit the wording — the history doesn't matter." | A fact without a history cannot be trusted: nobody can tell what changed, when, or why, so nobody knows whether the old decision still stands. |
| "The fact is wrong, but deleting it might break something." | A wrong fact that stays is a wrong decision made again later. If something cites it, that something is named in the same conversation. |
| "I'll add it now and find the reason later." | A fact added without a reason is a rumour, and rumours get overturned by the first person who disagrees with them. |
| "facts.md is long, I'll just append at the bottom." | Appending without reading duplicates facts and contradicts them. Read first, then change. |

## Red flags

- A change made without reading `facts.md` first.
- A correction that silently rewrites the old wording.
- A duplicate fact added beside the original.
- An entry without a reason or a date.
- A wrong fact left in place "for now".
- A secret, credential, or personal detail in a fact.

## Golden run

- **Input:** the project moved from "deploys by hand copy" to "deploys
  only via git pull", and `facts.md` still says the old way.
- **Expected output:** the deploy fact is corrected with a history note
  ("was hand copy until 2026-12-01, changed because a hand copy served
  the old build"), dated today; no duplicate deploy fact exists; the
  approved instinct that cites the fact still stands.
- **Pass criteria:** the old wording is visible in the history note, the
  new wording carries its reason and date, there are no duplicates, and
  the file reads true end to end.
- **Cost:** low — one fact, one correction, one read-back.
- **Context:** ~1264 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] `facts.md` was read before it was changed.
- [ ] The addition, correction, or deletion carries its reason and date.
- [ ] A correction keeps the old wording in a history note.
- [ ] A deletion happened in the same conversation the fact was found wrong.
- [ ] No duplicates and no contradictions remain in the file.
- [ ] The file was read back after the change.
- [ ] A contradiction with an approved instinct was raised, not hidden.
- [ ] No secret, credential, or personal data was recorded.
