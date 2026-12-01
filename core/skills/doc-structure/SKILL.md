---
name: doc-structure
description: Design the documentation structure for a project — what docs exist, where each lives, and what each must answer — before any of them is written; use it when a project has no docs yet or its docs have grown into a maze.
invoked-by: model
cost: low
---

## Purpose

Docs without a structure grow into a maze: three READMEs, a guide
nobody can find, an API reference buried under release notes. The
reader's question is always the same — where do I find how to do
this? — and the structure is the answer. This skill designs the
structure before any doc is written: what docs exist, where each
one lives, and what question each one answers.

It designs the map, not the docs themselves — the writing belongs
to the skill for each doc.

## Inputs

- The project: what it is, who reads its docs, and what they need
  to do.
- The existing docs, if any, and where readers get lost in them.
- The studio's doc kinds: README, guides, reference, ADRs,
  runbooks, changelog.

## Steps

1. List the readers: the new developer, the user, the operator,
   the future maintainer — and the one question each asks first.
2. List the docs each reader needs, and give each doc one job.
   A doc with two jobs gets split; a question with no doc gets
   one.
3. Place each doc: the path it lives at, and the link from the
   README that leads to it. A doc nobody can navigate to does not
   exist.
4. Name what each doc must NOT contain — the README does not hold
   the API reference, the guide does not hold the changelog — so
   the docs stop duplicating each other.
5. Write the structure down as the docs index, and check it: can
   each reader reach their answer in two clicks from the README?

## Outputs

- The docs structure: the index, with one job per doc.
- A list of docs to write, docs to merge, and docs to delete.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will organise it later." | Later is when there are forty docs and nobody knows which one is true. |
| "One big doc is simpler." | One big doc is a maze with no map. Small docs with one job each are findable. |
| "Everyone knows where things are." | Everyone who built it knows. The new developer does not, and they are the reader. |
| "Structure is bureaucracy." | Structure is the difference between a library and a pile of books. |

## Red flags

- A question with no doc that answers it.
- A doc with two jobs.
- A doc with no link from the README or the index.
- Two docs answering the same question differently.

## Golden run

- **Input:** the loans service has a README, a user guide buried
  in a chat thread, and API notes in three places — and a new
  developer asks where the deploy steps are.
- **Expected output:** the structure names README, user guide,
  API reference, deploy runbook, and ADRs, each with its path and
  its one job; the deploy steps live in the runbook, linked from
  the README.
- **Pass criteria:** every reader's first question has a doc; every
  doc has one job and a path; two clicks from the README reach any
  answer.
- **Cost:** low — one reader list, one structure, one index.
- **Context:** ~858 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] Every reader's first question has a doc.
- [ ] Every doc has one job and a path.
- [ ] No two docs answer the same question differently.
- [ ] Any answer is reachable in two clicks from the README.
