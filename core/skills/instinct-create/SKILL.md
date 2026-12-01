---
name: instinct-create
description: Propose one small behaviour rule learned from a correction — an instinct — as a pending file for the user to approve, edit or delete; use it when the same correction has happened more than once.
invoked-by: model
cost: low
---

## Purpose

A correction made once is a fix. The same correction made twice is a
lesson the studio has not learned — and it will be made a third time
unless the lesson becomes a rule. This skill turns a repeated correction
into a proposed instinct: one small, testable behaviour rule, written as
a readable file, with the evidence it came from.

Proposed, never imposed. The instinct lands in
`.devpeak/memory/instincts/pending/` and changes nothing until the user
approves it. A pending instinct is a suggestion, not a rule — and memory
search never returns it as one.

One correction, one instinct. An instinct that needs "and" twice is two
instincts, and a vague instinct ("be careful with deploys") is not an
instinct at all: it has no testable behaviour, so no one can tell whether
a plan follows it.

## Inputs

- The correction: what happened, where, and when — with a session file or
  file-path reference as evidence.
- How many times it happened. Once is a fix; twice is a candidate; three
  times is overdue.
- The instinct template (`core/templates/instinct.md`) and the schema
  (`core/memory/instinct-schema.md`).

## Steps

1. Name the correction precisely: what was done wrong, what the right
   behaviour is, and what it applies to (one tag: `deploy`, `auth`,
   `testing`, `database`, `api`, `frontend`, or a stack name).
2. Check for an existing instinct first: search memory for the same rule.
   If an approved instinct already covers it, say so and propose nothing.
   If a pending one already proposes it, say so and propose nothing — a
   duplicate proposal is noise the user has to clear.
3. Write the rule in one sentence, testable: a reader can tell whether a
   plan follows it or breaks it. If the sentence needs "be careful" or
   "remember to", rewrite it until the behaviour is concrete.
4. Write the proposal with `scripts/peak_memory.py propose --rule "..."
   --evidence "..." --applies-to <tag>`. It lands in `pending/` with a
   fresh id (`inst-YYYYMMDD-nnn`) and `status: pending`.
5. Show the proposal to the user with its evidence, and name the next step
   plainly: the instinct waits for their approval (instinct-review), and
   nothing is stored as a rule until then.
6. Never write the instinct straight into `approved/`. A proposal that
   skips approval is a rule the user never agreed to.

## Outputs

- One pending instinct file in `.devpeak/memory/instincts/pending/`,
  from the instinct template, with id, rule, evidence, proposer, and date.
- The proposal shown to the user, with the approval step named.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll just remember to do it right next time." | The next session is not you — it has no memory of the correction, and it will make it again. |
| "One correction is enough to make a rule." | One correction is a fix; a rule from a single incident bakes a one-off into permanent behaviour. Twice is the threshold. |
| "I'll write it straight into approved — the user would agree." | The user has not agreed. An approved instinct the user never saw is a rule imposed on them, and it will be broken the first time it matters. |
| "The rule is obvious, no evidence needed." | An instinct without evidence is a preference stated as a rule — the reviewer cannot check it, and the user cannot judge it. |

## Red flags

- An instinct written directly into `approved/`.
- A rule that is not testable ("be careful", "remember to", "always do
  your best").
- No evidence cited, or evidence that does not point at a real correction.
- A duplicate of an existing approved or pending instinct.
- An instinct with more than one rule in it.
- A secret, credential, or personal detail in the rule or the evidence.

## Golden run

- **Input:** a hand-copy deploy served the old build twice in one week;
  the correction both times was a git pull on the server.
- **Expected output:** `.devpeak/memory/instincts/pending/inst-20261201-001.md`
  with the rule "This project deploys only via git pull on the server.",
  evidence citing both sessions, `status: pending`, `applies-to: deploy`;
  nothing in `approved/`.
- **Pass criteria:** the rule is one testable sentence, the evidence cites
  real corrections, the file is pending only, and a duplicate proposal for
  the same rule is refused.
- **Cost:** low — one correction, one file, one proposal.
- **Context:** ~1292 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] The rule is one sentence and testable.
- [ ] The evidence cites the real correction(s), with a file reference.
- [ ] Memory was checked first; no duplicate was proposed.
- [ ] The file is in `pending/` with `status: pending` and a fresh id.
- [ ] Nothing was written to `approved/` — approval is the user's step.
- [ ] The user has seen the proposal and knows the next step is approval.
- [ ] No secret, credential, or personal data was recorded.
