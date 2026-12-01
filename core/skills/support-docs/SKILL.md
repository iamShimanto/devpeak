---
name: support-docs
description: Write the support content for a product — the FAQ and the support page — from the questions users actually ask; use it when support tickets repeat the same questions.
invoked-by: model
cost: low
---

## Purpose

Support tickets repeat themselves. The same five questions arrive
every week, and each one costs a human an answer — unless the
answer is already written where the user looks first. Support docs
are those answers: the FAQ for the questions users actually ask,
and the support page for what to do when the FAQ is not enough.

This skill writes them from the real questions — the tickets, the
messages, the confused clicks — using the faq-doc template
(`core/templates/faq-doc.md`) and the support-page template
(`core/templates/support-page.md`). It never invents a question
nobody asked.

## Inputs

- The real questions: support tickets, messages, and the places
  users get stuck.
- The faq-doc template (`core/templates/faq-doc.md`) and the
  support-page template (`core/templates/support-page.md`).
- The answers, checked against the product as it is.

## Steps

1. Collect the questions users actually asked, and rank them by
   how often they arrive. A question nobody asked does not go in
   the FAQ.
2. Write each answer short and true, checked against the product
   — the steps, the limit, the error message — not from memory.
3. Order the FAQ by frequency, not by topic: the question most
   people ask comes first.
4. Write the support page: where to get help, what to include in
   a report, and what response to expect.
5. Check the docs against the next week's tickets: did the same
   questions still arrive? If they did, the answer is wrong, or
   in the wrong place.

## Outputs

- The FAQ, ordered by frequency, with true answers.
- The support page, with the report template and expectations.
- The list of questions that kept arriving anyway, for the next
  round.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Users should search first." | Users search first and find nothing. The FAQ is what they should find. |
| "I know what they ask." | What you think they ask is not what the tickets say. Read the tickets. |
| "The answer is in the user guide." | The guide explains the feature. The FAQ answers the question — short, and first. |
| "Support is a people job." | Support is a people job for the questions no doc can answer. The repeated ones belong in the FAQ. |

## Red flags

- A FAQ question nobody actually asked.
- An answer checked against memory instead of the product.
- An FAQ ordered by topic instead of by frequency.
- A support page with no report template and no expectations.

## Golden run

- **Input:** the loans service gets the same three tickets weekly:
  the 5 MB upload limit, the approve permission, and the reset
  password flow.
- **Expected output:** the FAQ leads with those three, each with
  a short true answer, and the support page names what to include
  in a report.
- **Pass criteria:** every FAQ question came from a real ticket;
  every answer was checked against the product; the order is by
  frequency.
- **Cost:** low — one ticket read, one FAQ, one support page.
- **Context:** ~877 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] Every FAQ question came from a real ticket or message.
- [ ] Every answer was checked against the product.
- [ ] The FAQ is ordered by frequency.
- [ ] The support page names what to include and what to expect.
