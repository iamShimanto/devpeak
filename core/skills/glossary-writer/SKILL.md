---
name: glossary-writer
description: Write the glossary for a project — every term, its meaning, and what it is not — so the team stops arguing about words; use it when a project grows its own vocabulary.
invoked-by: model
cost: low
---

## Purpose

Every project grows its own vocabulary — loan, approval, owner,
active — and every term that means two things to two people is a
bug waiting to happen. A glossary pins each term down: what it
means here, what it does not mean, and who owns the definition.
When the team argues about words, the glossary ends the argument.

This skill writes the glossary using the glossary-doc template
(`core/templates/glossary-doc.md`), from the terms the project
actually uses.

## Inputs

- The terms the project uses: from the code, the docs, and the
  conversations where people argued about them.
- The glossary-doc template
  (`core/templates/glossary-doc.md`).
- The owner of each definition, where one exists.

## Steps

1. Collect the terms from the code and the docs — the names that
   appear in routes, models, and guides.
2. For each term, write what it means in this project, in one or
   two sentences, and what it is not — the near-meaning it is
   confused with.
3. Check each definition against the code: does the code agree
   with the words? A term the code contradicts is a term that
   needs renaming, not redefining.
4. Order the glossary alphabetically, and link it from the README
   and the architecture overview.
5. When a new term appears, add it here first — the glossary is
   where a term is born, not where it is buried.

## Outputs

- The glossary, linked from the README and the architecture
  overview.
- A list of terms where the code contradicts the words, handed to
  the team for renaming.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Everyone knows what it means." | Everyone knows what it means to them. Two people, two meanings, one bug. |
| "The code defines it." | The code defines it for the reader of the code. The glossary defines it for everyone else. |
| "It is just words." | Words are the spec. A wrong word is a wrong feature. |
| "We will add it later." | Later is when the argument happens, and the glossary is not there to end it. |

## Red flags

- A term with two meanings in the same project.
- A definition the code contradicts.
- A glossary nobody can find from the README.
- A new term used in the docs before it is defined.

## Golden run

- **Input:** the loans service uses "approve" to mean both
  "a manager approves a loan" and "the system marks a loan
  approved" — and the team argues about which is which.
- **Expected output:** the glossary defines "approve" (the
  manager's action) and "approved" (the loan's state), says what
  each is not, and links from the README.
- **Pass criteria:** every term has one meaning; the code agrees
  with the words; the glossary is linked.
- **Cost:** low — one term list, one glossary.
- **Context:** ~807 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] Every term the project uses has one meaning.
- [ ] Each definition says what the term is not.
- [ ] The code agrees with the words.
- [ ] The glossary is linked from the README.
