---
name: project-brief
description: Turn a goal into a one-page project brief — ask one round of questions first, then write design/project-brief.md; use it after start or whenever a goal needs pinning down before any spec work.
invoked-by: both
cost: low
---

## Purpose

A brief is the contract between the idea and the build. It is one page, written in plain language, and it answers five questions: what are we building, for whom, with what stack, what does the first version include, and what does it deliberately leave out. Everything downstream — the spec, the modules, the pages — is checked against this page. If the brief is vague, the build will be vague too, so this skill spends its effort up front, in questions, rather than in rework later.

A brief also protects the user from their own second thoughts. Mid-build, every project grows a list of "wouldn't it be nice if" ideas. A written brief with an out-of-scope section turns that conversation from an argument into a check: is this in the brief, or is it a next version? The skill is worth the ten minutes it takes precisely because it saves that argument.

Keep the brief honest about what is unknown. An assumed answer marked as assumed is useful; a guess presented as a decision is a trap the build will walk into.

One round of questions is the limit. If five questions do not pin the goal down, the problem is not the questions — it is that the goal is really two goals, or a goal plus a solution the user has already fallen in love with. Split it or challenge it, but do not ask a second round of the same questions and hope for a different answer.

## Inputs

- The user's goal, in their own words — from the start skill, or given directly.
- Any stack preference. Default: Next.js + Node.
- Any known constraints: deadline, budget, existing systems, team size.
- Any earlier drafts or notes the user already has, so the brief builds on them instead of starting over.
- How much time the user has for the first milestone, if they know — a weekend project and a quarter-long project get briefs of very different ambition, and the brief should say which one this is.
- The brief template from core/templates/brief.md.

## Steps

1. Read the goal as given. If it came from the start skill, re-read the brief draft rather than asking the user to repeat themselves.
2. Ask one round of questions — no more than five — each with a usual answer so the user can just say "you pick". Cover: who the first user is, what success looks like, the stack, the deadline or budget if any, and the first milestone.
3. Offer a usual answer for every question. Examples: first user "the person who asked for it", success "one real user completes the core task end to end", stack "Next.js + Node", first milestone "one working feature, tested, reviewed".
4. If the user says "you pick" to a question, record the usual answer and mark it as assumed, so it can be corrected later without an argument about who decided it.
5. Draft the brief from the brief template: goal in the user's words, stack, first milestone, constraints, out of scope. Keep it to one page — if a section needs more than a short paragraph, the scope is too big and the milestone needs cutting.
   Cutting scope is not failure; it is the brief doing its job. The cut items go in the out-of-scope section, where they wait for the next version instead of quietly inflating this one.
6. Name what is out of scope explicitly. A brief without an out-of-scope section is not finished; every project has something it is not doing yet.
   The usual cuts — accounts, payments, admin tooling, notifications — are good candidates, but only list the ones this project is actually deferring.
7. Check the brief against the goal one more time: does the first milestone actually deliver the outcome the user named, or did the scope quietly shrink to something easier? If it shrank, say so and let the user decide.
8. Show the brief to the user and ask for approval. One correction round is normal; two means the goal itself is still unclear, and the right move is to narrow the goal, not to polish the wording.
9. Save the approved brief as `design/project-brief.md` in the user's project, and point to the spec-writer skill as the next step.

## Outputs

- An approved one-page brief at `design/project-brief.md`.
- A list of any answers that were assumed rather than given, so the user can correct them.
- A handoff to spec-writer, with the first milestone named.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The brief can be two pages — more detail is better." | A two-page brief is a spec in disguise; the one-page limit is what forces scope to be cut, not hidden. |
| "I'll skip the out-of-scope section; nothing is out of scope yet." | Every project defers something; a missing out-of-scope section means the cuts were never decided, only postponed. |
| "I'll ask a second round — five questions wasn't enough." | A second round of the same questions means the goal is really two goals; split the goal instead of re-asking. |
| "The usual answers are fine, no need to mark them assumed." | An unmarked default becomes a decision the user never made and will argue about mid-build. |

## Red flags

- The brief runs past one page.
- The out-of-scope section is empty.
- A second round of questions is asked instead of narrowing the goal.
- The first milestone does not deliver the success outcome the user named.
- The brief goes to spec-writer without the user's approval.

## Golden run

- **Input:** goal "a booking page for my salon" from start, stack default, first user "my regular clients", success "a client books a slot without calling me".
- **Expected output:** an approved `design/project-brief.md`, one page, with the goal in the user's words, first milestone "one service, one bookable slot, tested", out-of-scope listing accounts and payments, and assumed answers marked.
- **Pass criteria:** the brief is one page, names the goal, the first milestone, the out-of-scope items, and the assumed answers, and the user approves in at most one correction round.
- **Cost:** low — one question round and one page.
- **Context:** ~1758 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] The goal appears in the user's own words, not rewritten into jargon.
- [ ] The stack, first milestone, constraints, and out-of-scope items are all filled in.
- [ ] Every question asked had a usual answer, and every assumed answer is marked as assumed.
- [ ] The brief fits on one page; a section that overflows means the scope needs cutting.
- [ ] The first milestone genuinely delivers the success outcome the user named.
- [ ] No second round of questions was needed; if one was, the goal was narrowed instead.
- [ ] The out-of-scope section is non-empty.
- [ ] The user has approved the brief, and it is saved at `design/project-brief.md`.
- [ ] Cut items are recorded in the out-of-scope section, not lost.
- [ ] The next step — spec-writer — has been named to the user.
