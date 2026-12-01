---
name: session-handover
description: Write the handover for the next session — goal, state, next steps, open risks — so work picks up in one read instead of starting over; use it when a session ends with work unfinished, or before a long pause.
invoked-by: both
cost: low
---

## Purpose

A session that ends mid-work and leaves no handover leaves the next
session to excavate: re-read the code, re-ask the questions, re-find the
place where the work stopped. This skill writes the pick-up note: what the
goal is, where the work stands, what happens next, and what is still open
— in one read, from the handover template.

A handover is not a session summary. The summary is the record of what
happened; the handover is the instruction for what happens next. The two
are written together at the end of a session, and the handover points at
the summary instead of repeating it.

## Inputs

- The session summary (or the session log, if the summary is not written
  yet): goal, decisions, files changed, tests, open risks.
- The next steps, in order, with the first one named precisely enough to
  start on.
- The handover template (`core/templates/handover.md`).

## Steps

1. Confirm the goal and whether it was reached — the next session needs to
   know whether it is continuing or starting over.
2. State where the work stands: what is done, what is half done (and
   exactly where it stopped — file and line where it matters), and what is
   not started.
3. List the next steps in order. The first step names its input and its
   expected output; "continue the feature" is not a step.
4. List open risks with owners, and decisions that are still waiting on a
   named decider. A handover that hides a waiting decision strands the
   next session.
5. Write the handover with `scripts/peak_memory.py session --handover` or
   from the template, into `.devpeak/memory/sessions/` beside the session
   summary, or as the final section of the summary when the session is
   short. Either way, it is one place, not two.
6. Point the next session at the memory it needs: the facts and instincts
   that govern the unfinished work, found with memory-search — not a
   retelling of them, a pointer to them.
7. Read the handover back and check it: could a stranger pick this up
   without asking a question? If not, the handover is not finished.

## Outputs

- A handover note in `.devpeak/memory/sessions/`, from the handover
  template, pointing at the session summary.
- The first next step, named precisely enough to start on.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The summary covers it." | The summary records what happened; it does not say what happens next. A next session reading only the summary still has to decide where to start. |
| "I'll remember where I stopped." | The next session is not you — it has no memory of where you stopped, only of the files. The handover is how it finds the place. |
| "The next step is obvious." | Obvious to the person who stopped is not obvious to the person who picks up. A step that needs "and" twice is two steps. |
| "I'll write it when I come back." | Coming back without a handover means re-finding the place first — the work restarts instead of continuing. |

## Red flags

- A handover with no first step, or a first step too vague to start on.
- Half-done work described without saying where it stopped.
- A waiting decision with no named decider.
- An open risk with no owner.
- The handover repeats the summary instead of pointing at it.
- A secret, credential, or personal detail in the handover.

## Golden run

- **Input:** a session ends with a loans feature half built: the list page
  done, the create form half written (validation missing), tests not run,
  one decision waiting on the user (overdue sort order).
- **Expected output:** a handover naming the goal, the state (list done,
  form half done at `src/loans/form.ts`, validation missing), the first
  step ("finish form validation per the spec, then run the tests"), and the
  waiting decision with its decider.
- **Pass criteria:** a stranger could pick up the work without asking a
  question, the stopping point is precise, and the waiting decision names
  its decider.
- **Cost:** low — one page, written from the log.
- **Context:** ~1215 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The goal and whether it was reached are stated.
- [ ] Done, half done (with the exact stopping point), and not started are listed.
- [ ] The next steps are in order, and the first one is precise enough to start on.
- [ ] Waiting decisions name their deciders; open risks name their owners.
- [ ] The handover points at the session summary instead of repeating it.
- [ ] The memory the next session needs is pointed at, not retold.
- [ ] No secret, credential, or personal data was recorded.
