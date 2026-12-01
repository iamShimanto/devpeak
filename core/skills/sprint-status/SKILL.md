---
name: sprint-status
description: Report where the sprint stands — done, in flight, blocked, and next — with every claim citing the task or milestone it comes from; use it when someone asks for a status update, and on a schedule during the sprint.
invoked-by: both
cost: low
---

## Purpose

A status update that says "going well" says nothing — it cannot be checked, argued with, or acted on. A real status is four lists, each cited: what is done, what is in flight, what is blocked and by whom, and what is next — one task, not a direction. The citations are the point: every claim names the task or milestone it comes from, so a reader can verify it instead of trusting it. And the register is reviewed with it: risks that fired become blockers, risks that passed retire.

The neighbours draw the boundary of this skill. sprint-retro looks back at the end of the sprint and improves the process; sprint-status reports where the work stands while it is happening. risk-register tracks what may go wrong later; when a risk's trigger fires, it leaves the register and becomes a blocker here — it is not listed twice. And sprint-plan is the promise made at the start of the sprint; sprint-status measures the work against that promise, it does not re-plan it. When the question is what to change about how the team works, use sprint-retro instead.

## Inputs

- The sprint plan, with its tasks and its done line.
- The task list, with each task's real state.
- The risk-register, to review with the status.
- Who is asking, and what decision the status must support.

## Steps

1. Read the sprint plan and the task list — never report from memory.
2. List what is done, each item citing the task it comes from and the evidence it is done.
3. List what is in flight, each with its owner and what remains.
4. List what is blocked, each with its blocker and the person who can unblock it.
5. Name the next step as one task, not a direction.
6. Review the risk-register: retire what passed, promote what grew, move fired risks into the blocked list.
7. Say whether the sprint is still on its done line — yes, no, or at risk — with the reason in one line.

## Outputs

- Done, in flight, blocked, next — each claim cited.
- The blocker owners, named by person.
- The risk-register review: retired, promoted, moved.
- The verdict on the done line: on track, at risk, or off.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Going well" is enough for a status | It cannot be checked, so it cannot be trusted — and when it turns out wrong, nobody knows when it turned |
| Blockers do not need an owner, someone will pick them up | A blocker without an owner waits; the person who can unblock it does not know they are needed |
| The next step can be a direction, the team knows what it means | A direction means five different tasks to five people; one named task means one task |
| The risk review can wait for the retro | Risks that fired and were not moved stay in the register, and the status reports a project with no blockers while it is blocked |

## Red flags

- A claim cites no task or milestone.
- A done item has no evidence it is done.
- A blocked item names no blocker and no owner.
- The next step is a direction, not one task.
- The done line is not judged — no verdict on track, at risk, or off.
- The risk-register was not reviewed with the status.

## Golden run

- **Input:** mid-sprint for monthly statements: statement data done, rendering in flight, delivery blocked on the PDF library decision, and the risk-register open.
- **Expected output:** done, in flight, blocked, and next, each cited; the blocker with its owner; the register reviewed; a verdict on the done line.
- **Pass criteria:** every claim cites its task, the blocked item names its blocker and owner, the next step is one task, and the done line has a verdict.
- **Cost:** low — a cited status report, no code.
- **Context:** ~1120 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] Every claim cites the task or milestone it comes from.
- [ ] Done items carry their evidence, not only their name.
- [ ] Blocked work names its blocker and who can unblock it.
- [ ] The next step is one task, not a direction.
- [ ] The done line has a verdict: on track, at risk, or off.
- [ ] The risk-register was reviewed: retired, promoted, moved.
- [ ] No fired risk is still listed only as a risk.
- [ ] The status was written from the task list, not from memory.
