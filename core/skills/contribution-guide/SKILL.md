---
name: contribution-guide
description: Write the contribution guide for a project — setup, branch rules, tests, review, and conduct — so a stranger can land a first change; use it when a project opens to contributors.
invoked-by: model
cost: low
---

## Purpose

A contribution guide is the door into a project. A stranger
reading it should be able to set the project up, make a change,
test it, and send it for review — without asking anyone a question
first. Every question the guide leaves unanswered is a contributor
lost, or a maintainer interrupted.

This skill writes the guide using the contribution-guide-doc
template (`core/templates/contribution-guide-doc.md`), and proves
it by following it as a stranger would.

## Inputs

- The project: setup, branch rules, test commands, review
  process, and the code of conduct.
- The contribution-guide-doc template
  (`core/templates/contribution-guide-doc.md`).
- A clean checkout to follow the guide from.

## Steps

1. Write the setup exactly as a stranger must do it — install,
   env, migrations — and run it from a clean checkout.
2. Write the branch rules: what to branch from, how to name it,
   and what a change must contain.
3. Write the test rules: what must be green, what must be covered,
   and the command that proves it.
4. Write the review rules: who reviews, what they check, and what
   happens after approval.
5. Follow the whole guide as a stranger: make a small change, test
   it, and send it. Every place the stranger stops is a missing
   step.

## Outputs

- The contribution guide, proved by a stranger's first change.
- The list of steps fixed during the proof run.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Contributors can ask in chat." | Asking is friction, and friction is a lost contributor. The guide answers first. |
| "The README covers it." | The README tells a user how to run the project. The guide tells a contributor how to change it. |
| "Our process is obvious." | Obvious to the team is not obvious to the stranger, and the stranger is the reader. |
| "Nobody contributes anyway." | Nobody contributes because the door is closed. The guide is the door. |

## Red flags

- A setup step in the guide that was never run from clean.
- A branch or test rule the team itself does not follow.
- A review step with no named reviewer or bar.
- A guide never followed by a stranger.

## Golden run

- **Input:** the loans service opens to contributors; the guide
  must cover setup, branches, tests, and review.
- **Expected output:** the guide's setup runs from a clean
  checkout, and a stranger's first change — a typo fix with a
  test — lands through the stated review.
- **Pass criteria:** setup proved from clean; every rule stated
  is a rule the team follows; the stranger's change landed.
- **Cost:** low — one guide, one stranger's first change.
- **Context:** ~792 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Setup was proved from a clean checkout.
- [ ] Branch, test, and review rules are stated and followed.
- [ ] The code of conduct is linked.
- [ ] A stranger landed a first change using only the guide.
