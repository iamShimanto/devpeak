---
name: toast-notifications
description: Build the in-app toast/feedback system — success, error, and info toasts, auto-dismiss with a manual close, stacked toasts, and screen-reader announcements, never blocking the page; use it when the app needs to tell the user what just happened.
invoked-by: model
cost: low
---

## Purpose

Every action a user takes ends with a question: did it work? A toast answers it in the corner, in plain words, and then gets out of the way. Without one, the user clicks save twice, refreshes to check, or walks away unsure — and the app has taught them not to trust it. This skill builds the in-app toast and feedback system for one project in a single run: success, error, and info toasts, auto-dismiss with a manual close, stacked toasts that do not cover each other, screen-reader announcements, and a system that never blocks the page.

The distinction matters: mobile-notifications covers the notifications that live inside a native app — local reminders, badges, grouping, and quiet hours. This skill is toast-notifications, and it is the web app's in-app feedback: a short message that appears after an action, inside the running page, and disappears on its own. A toast is not a push notification, it does not wake the user, and it does not survive the page closing.

The neighbour modal-dialog is the other half of the confusion: a modal is feedback that demands an answer, and it blocks the page until the user responds. A toast is feedback that demands nothing. It informs and leaves. If the user must choose before anything continues, that is a modal, and this skill must not build it as a toast. If the user only needs to know the loan was saved, that is a toast, and a modal would be the wrong tool.

A toast that blocks, traps focus, or never dismisses is a modal wearing a toast's clothes. The test is simple: the user can ignore it completely, and the page still works.

## Inputs

- The approved spec, with the actions that need feedback and the messages each one shows.
- The project's design-system or theme-setup, so toasts look like the app, not like a plugin.
- The project's existing components, so the toast reuses them instead of inventing new ones.
- The accessibility bar: screen-reader announcements, contrast, and keyboard behaviour.
- The framework's conventions for client components and state, so the toast store lives in the right place.

## Steps

1. Read the spec for the feedback: which actions toast, what each message says, and which are success, error, or info. A message that says "done" without saying what was done is not feedback.
2. Define the toast types and their look: success, error, and info, each with its own colour, icon, and tone, all drawn from the project's tokens. One type, one look, everywhere.
3. Build one toast store and one toast container: a small client-side store that any component can call, and a single container that renders the stack. No page renders its own toasts.
4. Give every toast auto-dismiss and a manual close: a sensible timer, usually a few seconds, and a visible close button that works by keyboard. A toast with no close traps the user in front of it.
5. Stack toasts so they never cover each other or the page's controls: newest on top or at the end, a limit on how many show at once, and older ones dismissed when the limit is hit.
6. Announce each toast to screen readers with a live region, polite for success and info, assertive for errors, so the message is heard without moving focus. Never move focus to a toast.
7. Make error toasts say what failed and what to do next, and keep them visible longer than a success. An error that vanishes in three seconds is an error the user never read.
8. Make toasts never block the page: they must not trap focus, must not cover the primary action for long, and must not require a click to continue. The user can ignore a toast completely.
9. Write the tests: each type renders, auto-dismiss fires, the manual close works, the stack limit holds, and the live region announces the message. Cover the error toast's longer duration.
10. Run the project's lint and type checks, verify by hand that a toast appears after a real action and disappears on its own, and hand the system to code-review with the message list.

## Outputs

- One toast store and one container, used by the whole app.
- Success, error, and info toasts, each with its own look and tone.
- Auto-dismiss with a manual close on every toast.
- Stacked toasts with a limit, never covering each other or the page's controls.
- Screen-reader announcements through a live region, without moving focus.
- Passing tests and checks, and a handoff to code-review.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A toast can be a small modal, it is only feedback | A modal blocks and demands an answer; a toast that blocks is a modal wearing a toast's clothes |
| Auto-dismiss is enough, no close button needed | A user who reads slowly, or who wants the message gone now, has no way to dismiss it |
| Screen-reader users can see the toast like everyone else | A toast that is not announced is invisible to a screen reader, and the user never learns the action worked |
| Error toasts can dismiss as fast as success toasts | An error that vanishes in three seconds is an error the user never read, and they will repeat the failed action |
| Each page can render its own toasts, it is only a few lines | Two toast systems stack on top of each other, with different looks and different timers, and the user gets both |

## Red flags

- A toast traps focus, blocks the page, or requires a click to continue.
- A toast has no manual close, or the close cannot be reached by keyboard.
- Toasts stack without a limit and cover the page's controls.
- A toast is not announced to screen readers, or focus is moved to it.
- An error toast says only "error" with no next step, or vanishes as fast as a success.
- Two toast systems exist in the same app, with different looks.
- A message says "done" without saying what was done.

## Golden run

- **Input:** the loans dashboard spec asks for toasts after saving a loan, approving a loan, and a failed save: success, success, and error, each naming the loan.
- **Expected output:** one toast store and container, three toast types, auto-dismiss with a manual close, a stack limit, live-region announcements, and tests for each behaviour.
- **Pass criteria:** each toast appears after its action, dismisses on its own, closes manually by keyboard, announces to a screen reader without moving focus, and the error stays longer and names the next step.
- **Cost:** low — one shared system, no new pages, one manual check after a real action.
- **Context:** ~1905 tokens to load the full skill; ~61 tokens descriptions-first.

## Done means

- [ ] One toast store and one container serve the whole app.
- [ ] Success, error, and info toasts each have their own look and tone.
- [ ] Every toast auto-dismisses and has a manual close reachable by keyboard.
- [ ] Toasts stack with a limit and never cover each other or the page's controls.
- [ ] Toasts are announced through a live region, polite for success and info, assertive for errors.
- [ ] Focus is never moved to a toast and never trapped by one.
- [ ] Error toasts name what failed and what to do next, and stay visible longer.
- [ ] Toasts never block the page; the user can ignore them completely.
- [ ] Tests cover each type, auto-dismiss, manual close, the stack limit, and announcements, and pass.
- [ ] Lint and type checks pass, and the system is handed to code-review with the message list.
