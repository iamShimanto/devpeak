---
name: session-summary
description: Write the end-of-session summary — goal, decisions, files changed, tests, open risks — into Peak Memory so the next session starts from the record, not from scratch; use it at the end of every session.
invoked-by: model
cost: low
---

## Purpose

A session that ends without a summary ends as if it never happened. The
next session re-reads the code, re-asks the questions, and re-makes the
decisions — and it can re-make the mistakes too. This skill writes the
record: what the session set out to do, what it decided and why, what
changed, what the tests said, and what is still open.

The summary is written from the session log, not from memory. A summary
written from memory invents details — files that were not changed, tests
that were not run — and a later session will trust them because they are
written down. If the log is missing a detail, the summary says it is
missing; it does not fill the gap.

This skill writes the record. It does not hand work over (that is
session-handover), record a single durable fact (that is remember), or
propose a behaviour rule (that is instinct-create).

## Inputs

- The session log: what the session did, in order.
- The goal the session started with, and whether it was reached.
- The decisions, with reasons; the files changed; the tests run and their
  result; the open risks with owners.
- The session-summary template (`core/templates/session-summary.md`).

## Steps

1. Gather the facts from the session log: goal, decisions, files changed,
   tests, open risks. Do not rely on recall — check the log.
2. Write the summary with `scripts/peak_memory.py session --goal "..."
   --decisions "..." --files "..." --tests "..." --risks "..."`, or from
   the template when the script is not available. The file lands in
   `.devpeak/memory/sessions/YYYY-MM-DD-<slug>.md`.
3. Every decision in the summary carries its reason. A decision without a
   reason is a line the next session cannot trust.
4. List the tests that actually ran, with their result. A test that did
   not run is listed as not run — never as passed.
5. List open risks with owners. A risk without an owner is a risk nobody
   is watching.
6. Read the summary back and check it against the log: every file listed
   was changed, every test listed ran, every decision listed was made.
7. If a lesson in the summary is worth keeping as a durable fact, say so
   and name the remember skill; if a correction repeated, name
   instinct-create.

## Outputs

- One session file in `.devpeak/memory/sessions/`, from the
  session-summary template.
- A one-line confirmation to the user: where the summary lives.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll write it from memory, it's faster." | Memory invents details; a summary with invented tests is worse than no summary, because the next session trusts it. |
| "Nothing important happened." | A session with no decisions still changed files or ran tests — the next session needs to know what changed, even when nothing was decided. |
| "The chat history is the summary." | Chat history is not searchable by the next session, and it buries the decisions under the working. A summary is the decisions, on one page. |
| "I'll do it next session." | The next session does not know the summary is missing — it starts from scratch and re-makes the decisions. |

## Red flags

- A summary written without checking the session log.
- A decision listed without its reason.
- A test listed as passed that never ran.
- A risk listed without an owner.
- A secret, credential, or personal detail in the summary — the script
  refuses it, and the refusal is the guardrail working.

## Golden run

- **Input:** a session that built a loans feature: goal reached, two
  decisions (git-pull-only deploys; overdue loans sort first), three files
  changed, 10/10 tests passing, one open risk (rate limit untested).
- **Expected output:** `.devpeak/memory/sessions/2026-12-01-loans-feature.md`
  with goal, both decisions with reasons, the three files, the test result,
  and the open risk with its owner.
- **Pass criteria:** every file listed was changed, every test listed ran,
  every decision has its reason, the risk has an owner, and the file is
  found by a memory search for "loans".
- **Cost:** low — one page, written from the log.
- **Context:** ~1221 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] The summary states the goal and whether it was reached.
- [ ] Every decision carries its reason.
- [ ] Files changed and tests run are listed, and only those that happened.
- [ ] Open risks are listed with their owners.
- [ ] The summary was checked against the session log, not written from recall.
- [ ] No secret, credential, or personal data was recorded.
- [ ] The file is in `.devpeak/memory/sessions/` and findable by search.
