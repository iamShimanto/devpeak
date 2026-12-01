---
name: keyboard-navigation
description: Implement keyboard support for one page or feature — tab order, roving tabindex where it fits, shortcuts with visible hints, focus visible and never lost, and escape closing overlays; use it when a page or feature must be fully usable without a mouse.
invoked-by: model
cost: medium
---

## Purpose

A page that needs a mouse is a page that excludes people. Some cannot use a mouse at all; others use a keyboard because it is faster, because their trackpad is broken, or because they are testing the app the way a careful user would. This skill implements keyboard support for one page or feature in a single run: a tab order that follows the visual order, roving tabindex where a widget needs it, shortcuts with visible hints, focus that is always visible and never lost, and escape closing every overlay it opens.

The distinction matters: a11y-check audits accessibility — it runs the checks, finds the failures, and reports them. This skill is keyboard-navigation, and it implements the keyboard support that a11y-check will later audit. The audit finds the missing focus state; this skill is the run that puts it there. Do not confuse the two: running the audit does not fix the page, and fixing the page does not replace the audit.

The neighbour mobile-accessibility covers the same promise on native apps, where the keyboard is replaced by switch control, voice control, and the platform's own focus system. This skill is for the web page: tab, arrow keys, enter, space, and escape, in the browser. The two share the rule that every action must be reachable without a pointer, but they do not share the keys, so do not copy a mobile pattern onto a web page.

A page is keyboard-usable when a stranger can tab through it, do everything the mouse can do, and always see where they are. If focus ever disappears, the page has failed.

## Inputs

- The page or feature to make keyboard-usable, and the spec for what it must do.
- The project's existing components, so keyboard behaviour is added to them, not around them.
- The framework's conventions for focus, overlays, and client components.
- The project's accessibility bar, including the focus-visible style.
- The list of shortcuts the spec asks for, if any, and their visible hints.

## Steps

1. Read the spec and walk the page with the keyboard yourself, before changing anything. Note every control the mouse reaches that the keyboard cannot, and every place focus disappears.
2. Fix the tab order first: it must follow the visual order, top to bottom, left to right, with no tab stops on things that do nothing and no interactive element skipped. A tab order that jumps around the page is a map drawn wrong.
3. Make focus visible everywhere: every focusable element shows a clear focus style, in light and dark modes, that passes the project's contrast bar. Never remove the focus outline without replacing it with something clearer.
4. Never lose focus: after an action that removes the focused element — closing a dialog, deleting a row, submitting a form — move focus to a sensible place and say where it went in the handoff. Focus falling to the top of the page is focus lost.
5. Add roving tabindex where a widget needs it: lists, grids, menus, and tab panels where arrow keys move within the widget and tab moves out of it. Do not put every item in the tab order when one tab stop and arrow keys are the right shape.
6. Make every overlay closable with escape, and return focus to the element that opened it. A dialog that cannot be escaped is a trap, and a dialog that returns focus nowhere is a door that closes behind the user.
7. Add shortcuts only where the spec asks for them, with visible hints next to the action, and never a shortcut that fires while the user is typing in a field. A hidden shortcut is a feature nobody finds; a shortcut that fires in a text field is a bug.
8. Check the native controls first: buttons, links, inputs, and selects already carry keyboard behaviour, so use them instead of rebuilding a button from a div. A div with a click handler is a keyboard failure waiting to be found.
9. Test the whole page again by keyboard alone: tab through it, open and escape every overlay, use every shortcut, and complete the page's main action without touching the mouse. Fix what fails; do not hand a page to review with a known keyboard gap.
10. Run the project's lint and type checks, record the keyboard walk in the handoff, and hand the page to code-review. Do not start the next page until the verdict is in.

## Outputs

- A page or feature fully usable by keyboard alone.
- A tab order that follows the visual order, with focus visible everywhere.
- Roving tabindex on the widgets that need it, and escape closing every overlay.
- Shortcuts with visible hints, where the spec asked for them.
- Focus that is never lost after an action removes the focused element.
- Passing checks, a recorded keyboard walk, and a handoff to code-review.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The audit will catch keyboard problems later | The audit finds failures; it does not fix them, and a page handed over with known gaps wastes the audit |
| Focus outlines look ugly, they can be removed | A removed outline with no replacement leaves the user unable to see where they are, which is the page failing |
| A div with a click handler is the same as a button | A div carries no keyboard behaviour, no role, and no name, so the keyboard user cannot reach it at all |
| Escape closing overlays is a nice-to-have | A dialog that cannot be escaped is a trap, and the user has no way out except reloading the page |
| Shortcuts do not need visible hints, power users know them | A hidden shortcut is a feature nobody finds, and a shortcut that fires while typing is a bug |

## Red flags

- Tab order jumps around the page instead of following the visual order.
- Focus is invisible on some controls, or the outline was removed with no replacement.
- Focus falls to the top of the page after a dialog closes or a row is deleted.
- An overlay cannot be closed with escape, or does not return focus to its opener.
- Every item in a list is a tab stop instead of one stop with arrow keys.
- A shortcut fires while the user is typing in a field.
- An interactive element is a div with a click handler instead of a native control.

## Golden run

- **Input:** the loans list page has a filter menu, a table with row actions, and a confirm dialog for approving a loan; the filter menu is unreachable by keyboard and escape does not close the dialog.
- **Expected output:** a tab order following the visual order, a roving-tabindex filter menu, an escape-closable dialog that returns focus, visible focus everywhere, and a recorded keyboard walk.
- **Pass criteria:** the whole page works by keyboard alone, focus is visible and never lost, escape closes the dialog and returns focus, and the approve action completes without a mouse.
- **Cost:** medium — one page's keyboard pass plus a full keyboard walk and one review handoff.
- **Context:** ~1996 tokens to load the full skill; ~62 tokens descriptions-first.

## Done means

- [ ] Every action the mouse can do, the keyboard can do too.
- [ ] Tab order follows the visual order, with no dead tab stops and no skipped controls.
- [ ] Focus is visible on every focusable element, in light and dark modes.
- [ ] Focus is never lost; after any action that removes the focused element, focus lands somewhere sensible.
- [ ] Roving tabindex is used on the widgets that need it, and not elsewhere.
- [ ] Every overlay closes with escape and returns focus to its opener.
- [ ] Shortcuts have visible hints, only exist where the spec asked, and never fire while typing.
- [ ] Native controls are used instead of divs with click handlers.
- [ ] The whole page was tested by keyboard alone, including its main action.
- [ ] Lint and type checks pass, and the keyboard walk is handed to code-review.
