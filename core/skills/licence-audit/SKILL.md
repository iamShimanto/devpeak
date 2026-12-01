---
name: licence-audit
description: "Audit licences: dependency licences, the project's own licence, and content licences; use it when dependencies change and before every release."
invoked-by: both
cost: low
---

## Purpose

A licence audit reads every licence a project ships under: its dependencies, its own licence file, and its content. A dependency with no licence is a dependency the project has no right to use; a licence that conflicts with the project's own is a conflict that only gets louder after release. The audit ends with each licence named, and each conflict decided in writing.

This is the scan of what the project already ships, run before
every release. It is not the license-check skill: license-check
compares the licences of candidate libraries before one is adopted,
so the choice is made with the licence in the room. Audit what is
shipped; check before adopting — the two skills name each other so
the line between them stays visible.

## Inputs

- The dependency list with each package's licence.
- The project's own LICENSE file.
- The content: images, text, and media the project ships.
- The project's licence policy: what it allows, what it forbids.

## Steps

1. List every dependency with its licence, from the package metadata — not from memory.
2. Flag every dependency with no licence, and every licence that conflicts with the project's policy. Each conflict gets a decision in writing: keep, replace, or remove.
3. Check the project's own LICENSE file: present, non-empty, and matching what the project claims.
4. Check the content: every image, text, and media file used under a licence the project may use.
5. Write each item with its decision and its owner.

## Outputs

- Every dependency with its licence.
- Conflicts decided in writing: keep, replace, or remove.
- A verdict on the project's own licence and content.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Nobody reads licences." | Licence trouble arrives as a letter, not a reader; the audit is the cheap version. |
| "The package is small, so it does not matter." | Small packages carry the same licence as large ones. |
| "We will sort it out if anyone asks." | Sorting it out after release means re-shipping; sorting it now means one decision. |

## Red flags

- A dependency with no licence.
- A conflicting licence with no written decision.
- A LICENSE file missing or empty.
- Content used without a licence.
- A licence policy nobody wrote down.

## Golden run

- **Input:** a project with one dependency under a conflicting licence, one with no licence, and a LICENSE file that matches.
- **Expected output:** both problem dependencies listed with written decisions (replace one, remove the other); own licence confirmed; content confirmed.
- **Pass criteria:** every dependency listed with its licence, every conflict decided in writing, own licence and content confirmed.
- **Cost:** low — one dependency list plus licence check.
- **Context:** ~815 tokens to load the full skill; ~35 tokens descriptions-first.

## Done means

- [ ] Every dependency listed with its licence.
- [ ] Every conflict decided in writing.
- [ ] Own LICENSE file present and matching.
- [ ] Content licences checked.
- [ ] Decisions written with owners.
