---
name: sprint-retro
description: Look back at the end of a sprint — what worked, what did not, and one or two concrete improvements with owners; use it at the end of every sprint, and never as a status meeting.
invoked-by: both
cost: low
---

## Purpose

A team that never looks back repeats the same sprint forever: the same blocker, the same late discovery, the same overloaded plan, sprint after sprint, because nobody stopped to name it. The retrospective is the stop: at the end of the sprint, the team says what worked, what did not, and picks one or two concrete improvements — each with an owner and a date — that change the next sprint. It is not a status meeting and it is not a blame session; it is the mechanism by which the team gets better instead of just busier.

The neighbours draw the boundary of this skill. sprint-status reports where the work stands while the sprint is happening; sprint-retro judges how the sprint went after it ends, and changes the process. sprint-plan fills the next sprint; the retro's improvements are inputs to that plan, not a second plan. And risk-register records what may go wrong; the retro records what did go wrong in the process, so the register and the next plan can use it. When the question is where the work stands right now, use sprint-status instead.

## Inputs

- The sprint plan and what actually happened against it.
- The sprint-status reports from the sprint, with their blockers.
- The risk-register, with what fired and what did not.
- The team, in the room — a retro without the team is a report, not a retro.

## Steps

1. Gather the facts first: what was planned, what shipped, what slipped, and the blockers that fired.
2. Ask what worked, and name it specifically — "the task list was clear" is a fact, "good sprint" is not.
3. Ask what did not work, and name it specifically — the late discovery, the overloaded plan, the blocker with no owner.
4. Pick one or two improvements, no more: each one concrete, each with an owner and a date.
5. Write the improvements down where the next sprint-plan will see them — a retro whose output nobody reads changes nothing.
6. Check the last retro's improvements: done, or carried? A carried improvement is either still the right fix or it was never going to happen — say which.
7. End with the decision: what the next sprint does differently, in one sentence.

## Outputs

- What worked and what did not, named specifically.
- One or two improvements, each with an owner and a date.
- The check on the last retro's improvements: done or carried, with the reason.
- The one-sentence change for the next sprint.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The sprint went fine, a retro is overhead | A fine sprint still has one thing worth repeating on purpose — unnamed, it happens by luck next time |
| Improvements can be remembered without writing them down | Remembered improvements are forgotten by the next sprint; written ones with owners are done |
| More than two improvements is more ambitious | Five improvements are a list nobody owns; one or two with owners are changes that happen |
| Blame makes retros honest | Blame makes retros silent — the truth about what did not work only comes out when it is safe to say it |

## Red flags

- The retro lists feelings instead of facts.
- More than two improvements were picked, and none has an owner.
- The last retro's improvements were never checked.
- The retro's output is filed where the next sprint-plan never sees it.
- The same failure appears in three retros with no improvement ever tried.
- The retro became a status meeting, reporting the sprint instead of judging it.

## Golden run

- **Input:** the statements sprint ended: data shipped, rendering slipped by two days when the PDF library choice came late, one task waited on a decision with no owner.
- **Expected output:** what worked and what did not, one or two improvements with owners and dates, and the one-sentence change for the next sprint.
- **Pass criteria:** facts are specific, at most two improvements with owners and dates, the last retro's improvements are checked, and the next sprint's change is one sentence.
- **Cost:** low — one meeting and a written record, no code.
- **Context:** ~1215 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] What worked and what did not are named specifically, not as feelings.
- [ ] At most two improvements were picked.
- [ ] Every improvement has an owner and a date.
- [ ] The improvements are written where the next sprint-plan will see them.
- [ ] The last retro's improvements were checked: done or carried, with the reason.
- [ ] The next sprint's change is stated in one sentence.
- [ ] The same failure is not appearing for the third time with nothing tried.
- [ ] The retro judged the sprint; it did not report it.
