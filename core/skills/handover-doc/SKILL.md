---
name: handover-doc
description: Write the handover document for a project — what it is, where things live, what is fragile, and what is unfinished — so a new maintainer can take over in one read; use it when ownership changes or a project pauses.
invoked-by: both
cost: medium
---

## Purpose

A handover document is what stands between a project and the person
who just left it. It says what the project is, where everything
lives, what is fragile, what is unfinished, and who to ask — in one
read, so the new maintainer does not spend a week reconstructing
what the last one knew. A project without a handover is a project
that restarts from zero every time someone leaves.

This skill writes the handover from the repo and from Peak Memory,
using the handover template (`core/templates/handover.md`). It is
not session-handover: that skill writes the note for the next
session; this one writes the document for the next maintainer.

## Inputs

- The project as it is: layout, stack, setup, deploy, and the
  fragile parts.
- Peak Memory: session summaries, project facts, open risks.
- The handover template (`core/templates/handover.md`).
- The unfinished work: what is half done, and exactly where it
  stopped.

## Steps

1. Read the repo and the memory: layout, stack, setup, deploy,
   tests, and the open risks from the session summaries.
2. List what is done, what is half done (with the exact file and
   line where it stopped), and what has not started.
3. Name the fragile parts honestly: the flaky test, the manual
   step, the dependency nobody understands.
4. Write the handover from the template: goal, state, next steps,
   waiting decisions, open risks, and the memory to read.
5. Check the handover by following it: can a new maintainer set
   the project up and run the next step from this document alone?

## Outputs

- The handover document, true against the repo and the memory.
- A list of anything the handover could not answer, handed to the
  outgoing maintainer before they go.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The code speaks for itself." | Code says what it does. It does not say what is fragile, unfinished, or waiting on whom. |
| "I will be available to answer questions." | Availability ends. The document does not. |
| "The next person can read the memory." | Memory is raw notes. The handover is the one read that turns them into a plan. |
| "Nothing is unfinished." | Something always is — and the half-done thing without a pointer is the thing that gets rebuilt. |

## Red flags

- A handover that lists only what is done, never what is half done.
- A next step that cannot be started from the document alone.
- A fragile part described as fine.
- A waiting decision with no named decider.

## Golden run

- **Input:** the loans service, mid-feature: search is done, the
  approve flow is half done at `routes/loans.js:84`, and the deploy
  needs a manual env step nobody wrote down.
- **Expected output:** the handover names the half-done approve
  flow with its file and line, the manual env step, and the next
  step to finish it.
- **Pass criteria:** a new maintainer can set up and continue from
  the document alone; nothing half done is missing from it.
- **Cost:** medium — one repo read, one memory read, one document.
- **Context:** ~907 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] Done, half done (with file and line), and not started are all listed.
- [ ] The fragile parts are named honestly.
- [ ] Every waiting decision has a named decider.
- [ ] A new maintainer can continue from the document alone.
