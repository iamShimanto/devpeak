---
name: research-first
description: Research first, code second — decide what the plan must check before the spec cites it, write the research brief, and assemble the citation pack the spec may use; use it whenever the plan touches a library, API, or pattern the studio has not used before.
invoked-by: model
cost: medium
---

## Purpose

A spec that cites an API from memory is a spec that will be wrong in
exactly the place nobody checks. This skill is the gate before the
spec: it looks at the brief, lists every library, API, and pattern
the plan has not used before, and turns each one into a research
task with a question, a source, and a pass line. Nothing unfamiliar
reaches the spec without a citation, and the citation is checked
before the build starts — version, date, and source, in writing.

Research-first is the entry point, not the whole job. It writes the
brief and hands the checking to docs-check, source-verify, and the
other research skills; it assembles their findings into the evidence
pack the spec cites. The research-lead owns the evidence standard:
what counts as a citation, what is stale, and when a plan is refused
for missing one.

## Inputs

- The brief, and the spec it will become.
- The list of libraries, APIs, and patterns the plan touches, with
  which of them the studio has used before and which it has not.
- The research-brief template (`core/templates/research-brief.md`).
- The evidence-pack template (`core/templates/evidence-pack.md`).

## Steps

1. List every library, API, and pattern the plan touches. Mark each
   one used-before or unfamiliar. An item nobody is sure about counts
   as unfamiliar — uncertainty is the thing research exists for.
2. For each unfamiliar item, write one research question: what the
   spec needs to know, and what would change if the answer were
   different. A question with no decision behind it is not research,
   it is reading.
3. Write the research brief from the template: the questions, the
   sources to check first (the official docs, not a blog post), and
   the pass line for each one.
4. Hand each question to the skill that answers it: docs-check for
   the official docs, source-verify for a claim, compare-options
   where two options compete, api-explore for an unfamiliar API,
   changelog-scan where a version moved.
5. Collect the findings into the evidence pack: one entry per claim,
   with source URL, version, and date checked. A finding without
   those three is a rumour, not evidence.
6. Hand the pack to the spec-writer. The spec cites the pack, never
   the memory of the person who did the research.
7. If a question has no answer in the official docs, record it as a
   gap with the docs-gap skill — an open question with an owner, not
   a guess written into the spec.

## Outputs

- The research brief, with one question per unfamiliar item.
- The evidence pack: every claim the spec may cite, with source URL,
  version, and date checked.
- The list of gaps the docs did not answer, each with an owner.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I have used this library before." | Used before is not used at this version. The docs-check takes minutes; the wrong API takes a rebuild. |
| "The docs are long, I will skim the blog post." | A blog post is a snapshot of someone else's version. The spec cites the official docs or it cites nothing. |
| "This is a small detail, research can wait." | A small detail in the spec becomes a large rewrite in the build. Research is cheapest before the spec is written. |
| "I will research it while I build." | Research during the build means the spec was written on a guess, and the build inherits the guess. |

## Red flags

- A spec that cites a library, API, or pattern with no citation.
- An unfamiliar item marked used-before without evidence.
- A citation with a URL but no version or no date checked.
- A gap in the docs answered by guessing instead of recorded as open.
- Research started after the spec was already written.

## Golden run

- **Input:** a loans feature that needs a queue: the brief names
  BullMQ, which the studio has used, and a retry policy the studio
  has not set before.
- **Expected output:** a research brief with one question (the retry
  and backoff options for BullMQ 5.x); docs-check verifies the
  official docs; the evidence pack cites the docs URL, version 5.x,
  and the date checked; the spec cites the pack.
- **Pass criteria:** every unfamiliar item has a question, every
  question has a cited answer, the pack carries URL + version + date
  for each claim, and no claim in the spec is cited from memory.
- **Cost:** medium — one brief, one docs check, one pack.
- **Context:** ~1276 tokens to load the full skill; ~63 tokens descriptions-first.

## Done means

- [ ] Every unfamiliar item in the plan has a research question.
- [ ] The brief names the official docs as the first source.
- [ ] The evidence pack carries source URL, version, and date for every claim.
- [ ] Gaps are recorded as open questions with owners, never guessed.
- [ ] The spec cites the pack, not memory.
