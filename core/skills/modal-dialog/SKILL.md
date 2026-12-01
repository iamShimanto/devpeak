---
name: modal-dialog
description: Build one modal or dialog flow — focus trap, escape to close, return focus on close, backdrop behaviour, confirm vs cancel, accessible labelling; use it when the spec calls for one dialog that does one job.
invoked-by: model
cost: low
---

## Purpose

A dialog interrupts the user on purpose: it asks for a decision, a confirmation, or a small piece of input, and nothing else matters until it is answered. That interruption earns its keep only when it is done properly — focus moves inside it, escape closes it, focus returns to where it came from, and the choice it offers is clear. This skill builds one modal or dialog flow in a single run: focus trap, escape to close, return focus on close, backdrop behaviour, confirm versus cancel, and accessible labelling. One dialog, one job.

A dialog that traps nothing is a leak: a keyboard user tabs out of it into the page behind, which they cannot see, and has no way back. A dialog that never returns focus strands the user at the top of the page when it closes. A dialog with no label is announced as nothing at all. These are not polish items; they are the difference between a dialog that works and one that locks people out.

The distinction from build-component matters: build-component builds one reusable component — clear props, one job, tests, and a usage note. A dialog is one such component, but with behaviour no ordinary component carries: the trap, the escape, the focus return, and the backdrop. This skill builds that one case end to end. The distinction from toast-notifications matters too: toast-notifications is feedback that appears and goes away on its own — a saved loan, a failed upload — never asking the user for anything. A modal is the opposite: it stops the user and waits for an answer. The two must never be confused: a confirmation that belongs in a dialog must not be downgraded to a toast the user can miss, and a status that belongs in a toast must not be promoted to a dialog that blocks the page.

## Inputs

- The approved spec, with the dialog's one job, its trigger, and its confirm and cancel outcomes.
- The page or feature that opens it, and the control that focus must return to.
- The project's design system: dialog styles, backdrop, and button conventions.
- The project's tests and code-review step, so the dialog is proven before it merges.

## Steps

1. Read the spec for the dialog. Write down its one job, what opens it, what confirm does, and what cancel does. If the dialog tries to do two jobs, stop and raise it; split it or narrow it.
2. Build the dialog with the platform's dialog element or the project's dialog primitive, with a label naming its job and a description of what it asks. A dialog with no accessible name is announced as nothing.
3. Move focus inside the dialog when it opens, to the first control or the dialog itself, and trap it there: tab cycles through the dialog's controls and never reaches the page behind.
4. Wire escape to close, and make closing by escape behave exactly like cancel: no action is taken, no data is saved, and the user can tell nothing happened.
5. Return focus on close to the control that opened the dialog, whatever closed it — confirm, cancel, escape, or the backdrop. A user who opened a dialog from a loan row must land back on that row.
6. Decide the backdrop behaviour and write it down: clicking the backdrop closes the dialog like cancel, or does nothing for a dialog whose answer cannot be skipped. Never let the backdrop close a dialog that must be answered.
7. Make confirm and cancel unmistakable: confirm names the action it takes — "Approve loan", not "OK" — cancel is always present and always safe, and confirm is disabled while its action is in flight.
8. Keep the page behind inert while the dialog is open: it cannot be scrolled, clicked, or tabbed into. A dialog over a live page is two pages at once, and the user cannot tell which one is real.
9. Write the tests: focus moves in on open and is trapped, escape closes like cancel, focus returns to the opener on every close path, the backdrop behaves as specified, confirm does its one action and cancel does nothing, and the page behind is inert while open.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the change to code-review with the dialog's job and close paths attached. Do not merge, and do not add the next dialog, until the review verdict is in.

## Outputs

- One dialog, doing one job, with an accessible label and description.
- Focus moved inside on open, trapped while open, and returned to the opener on close.
- Escape closing like cancel, and backdrop behaviour as specified.
- Confirm naming its action, cancel always present and safe, confirm disabled in flight.
- The page behind inert while the dialog is open.
- Passing tests for focus trap, escape, focus return, backdrop, confirm, and cancel.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The focus trap can come later, the dialog renders fine | A keyboard user tabs out into the page behind, which they cannot see, and has no way back |
| Escape closing is a nice extra, the close button is enough | Keyboard and screen-reader users expect escape; without it the dialog is a cage with one small door |
| Focus can stay where it lands after close | The user is stranded at the top of the page and must find their place again |
| "OK" is fine for confirm, the user knows the context | The user opened the dialog, looked away, and came back — the button must name the action |
| The backdrop can always close the dialog, it is standard | A dialog whose answer cannot be skipped must not be dismissible by an accidental click |

## Red flags

- Focus is not trapped, or the dialog has no accessible name.
- Escape does not close the dialog, or closes it like confirm instead of cancel.
- Focus does not return to the opener on close.
- The backdrop closes a dialog whose answer cannot be skipped.
- Confirm is labelled "OK", or cancel is missing.
- The page behind can be scrolled, clicked, or tabbed into while the dialog is open.
- A dialog was added without a test proving the focus trap and the return.

## Golden run

- **Input:** the loans list needs a confirm dialog for approving a loan: it opens from the Approve button on a loan row, confirm approves that loan, cancel does nothing, and the dialog must be escapable with focus returning to the row.
- **Expected output:** a labelled dialog naming the loan, focus trapped inside on open, escape closing like cancel, focus returning to the Approve button on every close path, backdrop closing like cancel, a confirm button reading "Approve loan", and the page behind inert while open.
- **Pass criteria:** every test passes, lint and type checks pass, the focus trap holds under tab, escape leaves the loan unapproved, focus returns to the Approve button after confirm and after cancel, and the page behind cannot be tabbed into while open.
- **Cost:** low — one dialog flow and its tests, one review handoff.
- **Context:** ~1993 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The dialog does exactly one job, as the spec says.
- [ ] It has an accessible label naming its job and a description of what it asks.
- [ ] Focus moves inside on open and is trapped until the dialog closes.
- [ ] Escape closes the dialog and behaves exactly like cancel.
- [ ] Focus returns to the opening control on every close path.
- [ ] Backdrop behaviour matches the spec: closes like cancel, or does nothing.
- [ ] Confirm names its action, cancel is present and safe, and confirm is disabled in flight.
- [ ] The page behind is inert while the dialog is open.
- [ ] Tests cover focus trap, escape, focus return, backdrop, confirm, and cancel, and all tests pass.
- [ ] Lint and type checks pass on the new files, and the change has been handed to code-review.
