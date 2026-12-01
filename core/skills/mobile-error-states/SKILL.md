---
name: mobile-error-states
description: Design every way the app can fail on the screen — no connection, server error, empty data, crash — with a retry the user can reach; use it when a screen gains a failure mode.
invoked-by: both
cost: medium
---

## Purpose

An app fails more often than it succeeds in the user's memory: the one time it showed a blank screen is the time they remember. Mobile-error-states designs every failure a screen can meet — no connection, a server error, empty data, a crash — with a message that says what happened and a retry the user can reach.

The retry is the feature. An error with no retry is a dead end; an error with a retry is a pause. And a crash is reported, not hidden — a crash the team never sees is a crash that happens again.

## Inputs

- The failure modes each screen can meet: no connection, server error, empty data, timeout.
- The message for each one: what happened, and what the user can do.
- The retry rule: when a retry is offered, and how many times.
- The crash reporting the project uses, if any.

## Steps

1. List the failure modes for each screen from the mobile-error-states template, and name the message and the retry for each one.
2. Write the messages in plain words: what happened, and what the user can do next — never a code, never a stack trace.
3. Wire the retry to the mobile-api-client skill: one tap, the same call again, and the loading state while it runs.
4. Design the empty state as a beginning, not a failure: what the screen is for, and the first action the user can take.
5. Wire crash reporting so a crash reaches the team with the screen and the steps that led to it — and tell the user it was reported.
6. Test every failure mode with the mobile-testing skill: offline, server error, empty, and timeout, each with its retry.

## Outputs

- An error design for every failure mode, with a message and a retry.
- An empty state that shows the first action.
- Crash reporting wired, with the user told it was reported.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "A blank screen is fine, the user can retry by reopening." | A blank screen is the app giving up; the user retries by reopening once, and then they stop opening at all. |
| "The error message can show the code, it is honest." | A code is honest to a developer and meaningless to a user; the message says what happened and what to do next. |
| "Crash reporting can wait until the app is big." | A crash the team never sees is a crash that happens again; reporting is wired from the first release. |

## Red flags

- A failure mode with no designed state — a blank screen.
- An error with no retry, or a retry the user cannot reach.
- A message that shows a code or a stack trace.
- An empty state that shows nothing and offers nothing.
- A crash that is never reported.

## Golden run

- **Input:** A loans list screen that can meet no connection, a server error, and an empty list.
- **Expected output:** Three designed states with plain messages and retries, an empty state with the first action, and crash reporting wired.
- **Pass criteria:** Every failure mode shows its state, every retry works, and the crash reaches the team.
- **Cost:** medium — error designs, messages, retries, and tests for four failure modes.
- **Context:** ~945 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] Every failure mode has a designed state with a plain message and a retry.
- [ ] The retry runs the same call again, with a loading state.
- [ ] The empty state shows the first action.
- [ ] Crash reporting is wired and the user is told it was reported.
- [ ] Tests cover offline, server error, empty, and timeout, and they pass.
- [ ] The design came from the mobile-error-states template.
