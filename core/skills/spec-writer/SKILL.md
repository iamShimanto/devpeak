---
name: spec-writer
description: Turn an approved brief into a buildable spec — data model, API contract, tasks, risks, and a done-checklist; use it after the brief is approved and before any building starts.
invoked-by: both
cost: medium
---

## Purpose

A brief says what to build. A spec says how, in enough detail that a developer can build one module at a time without guessing. The spec names the data, the API surface, the tasks in build order, the risks worth watching, and the checklist that decides when the work is done. The technical-director owns the spec: they write it, they defend its decisions, and they update it when reality disagrees with it. No building starts before the spec is approved — that rule is what keeps a week of work from drifting off the brief.

A good spec is boring in the right way. It does not sell the idea or explore alternatives at length; it records decisions so the builder does not have to re-make them under time pressure. If a decision is genuinely open, the spec says so, names the owner, and gives it a date — it never hides an open question inside confident wording.

The spec covers one milestone only. Designing the whole product up front feels thorough and produces a document nobody reads twice; designing the milestone in front of you produces a document the builder actually follows.

Write the spec for the builder who will read it, not for the user who approved it. That means concrete names — the actual entity names, the actual routes, the actual status codes — wherever a vague word would force the builder to guess. A spec that says "handle errors appropriately" has not specified anything; a spec that lists the errors has.

## Inputs

- An approved project brief at `design/project-brief.md`.
- The spec template from core/templates/spec.md.
- Any existing constraints from the brief: stack, deadline, integrations, out-of-scope items.
- The existing codebase, when the milestone extends a project that already exists — the spec should follow its conventions, not describe a different system.
- Questions for the user only where a decision genuinely blocks the design; everything else gets a stated default.

## Steps

1. Re-read the approved brief. If anything in it is unclear, ask the user now — do not carry an ambiguity into the spec and hope the builder resolves it.
2. Draft the data model first: the entities, their fields, and how they relate. Keep it to what the first milestone needs; note anything deferred, do not design it.
   Name the type of every field and which fields are required. A field whose type is "to be decided" is an open question, not a design.
3. Draft the API contract: each endpoint or action, its inputs, its outputs, and its error cases. Use the stack's conventions — Next.js API routes over a Node service layer — and name the shape of every response.
   Every action gets its errors listed. An API without documented error cases is one where the builder invents them inconsistently.
4. Break the build into tasks in dependency order, one module or one page per task. Each task should be small enough to build, test, and review in a single sitting.
   If a task needs two sittings, split it; if two tasks cannot be told apart, merge them.
5. List the risks honestly: the integration most likely to fail, the decision most likely to be wrong, the part with the least information. For each risk, write one mitigation — a spike, a fallback, or a question for the user.
6. Write the done-checklist: the concrete checks that decide when the milestone is finished. Include the tests that must pass and the review that must be green.
7. Show the spec to the user and check it with the technical-director's eye: does every task trace back to the brief, and is anything in the brief missing from the spec? Fix gaps before asking for approval.
8. Record any open questions with an owner and a date. An open question without an owner is a delay nobody is tracking.
9. Save the approved spec, and hand off to crud-module or build-page for the first task — in the order the spec lists.

## Outputs

- An approved spec, saved alongside the brief (for example `design/spec.md` or one spec per milestone under `design/specs/`).
- A task list in build order, each task sized for one module or one page.
- A risk list with one mitigation per risk, and a done-checklist for the milestone.
- A list of open questions, each with an owner and a date.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The builder can work out the details." | Every detail left to the builder is a decision made under time pressure, inconsistently across modules. |
| "I'll design the whole product, not just the milestone." | A whole-product spec is a document nobody reads twice; the milestone spec is the one the builder follows. |
| "Error cases are obvious, I'll leave them out." | An undocumented error case gets invented differently by every module that hits it. |
| "Open questions can stay open — we'll find out later." | An open question without an owner and a date is a delay nobody is tracking. |

## Red flags

- A task is written so vaguely the builder must guess ("handle errors appropriately").
- Tasks are sized for more than one sitting, or two tasks cannot be told apart.
- A risk has no mitigation; an open question has no owner or date.
- The spec covers work beyond the first milestone.
- Building starts before the user approves the spec.

## Golden run

- **Input:** an approved brief for the book-lending app, milestone "record a loan and see overdue books".
- **Expected output:** `design/spec.md` with entities Loan and Book (fields typed, required fields marked), an API contract with inputs, outputs, and errors per action, tasks in dependency order one module each, risks with mitigations, a done-checklist, and open questions with owner and date.
- **Pass criteria:** every task traces back to the brief, and a developer can build the first task without asking a question.
- **Cost:** medium — one full design pass over the milestone.
- **Context:** ~1716 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The spec covers the whole first milestone and nothing beyond it.
- [ ] The data model names every entity, field, and relationship the milestone needs.
- [ ] Every API action has its inputs, outputs, and error cases written down.
- [ ] Tasks are ordered by dependency and sized for one module or page each.
- [ ] Every risk has a mitigation, and every open question has an owner and a date.
- [ ] Every task traces back to something in the brief; nothing in the brief is missing from the spec.
- [ ] No task or decision is written vaguely enough that the builder must guess.
- [ ] Deferred work is listed as deferred, not silently dropped.
- [ ] The user has approved the spec, and no building started before that approval.
