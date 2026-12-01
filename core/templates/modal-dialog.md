<!--
When to use: when a task needs a modal dialog that interrupts the page — a confirmation, a short form, or a detail view — and its focus and close behaviour must be specified first.
When not to use: for a toast or inline message (use the toast-notification or empty-state template); for a full page of content (use a page, not a dialog); for a menu (use the dropdown-menu template).
-->

# Modal dialog spec: <Dialog name>

One modal dialog for <its purpose, e.g. confirming deletion of a record>. It interrupts the page, so it must earn the interruption: short, one decision, easy to leave.

## Trigger

- Opens from: `<the element that opens it, e.g. the Delete button on the record row>`
- Opens when: `<the condition, e.g. only when the record exists and the user has delete permission>`
- Opening animation: `<none | fade + slight scale over <e.g. 150ms> — keep it fast and respect reduced motion>`

## Content

- Title: `<exact title text, e.g. Delete <record name>?>`
- Body: `<one or two sentences stating the consequence, e.g. what is deleted and whether it can be undone>`
- Primary action: `<label, e.g. Delete — the destructive action, styled danger>`
- Secondary action: `<label, e.g. Cancel — closes without doing anything>`
- Extra content: `<none | a short list, a form, or a warning — keep the body under <e.g. 5 lines>>`

## Focus behaviour

- On open: `<focus moves to the dialog itself, or to the first focusable element — state which>`
- Focus trap: `<Tab cycles inside the dialog; focus never escapes to the page behind it>`
- On close: `<focus returns to the element that opened the dialog>`

## Closing

- Escape key: `<closes the dialog — always, no exceptions>`
- Backdrop click: `<closes the dialog | does NOT close — pick one; destructive dialogs usually do not close on backdrop click>`
- Close button: `<an × button in the top corner, labelled "Close", always present>`
- After close: `<no state is kept | the form inside keeps its draft — state which>`

## Backdrop

- Appearance: `<dimmed overlay, e.g. black at 50% opacity over the page>`
- Page behind: `<not scrollable and not interactive while the dialog is open>`
- Stacking: `<only one modal open at a time; a second modal never opens on top of this one>`

## Accessibility

- Role: `<role="dialog" with aria-modal="true", labelled by the title>`
- Screen reader: `<the title is announced on open; the backdrop is hidden from assistive tech>`
- Reduced motion: `<the open/close animation is skipped when the user prefers reduced motion>`

## Done means

- [ ] Trigger, content, and both actions are written out.
- [ ] Focus trap, Escape, backdrop, and focus return are specified.
- [ ] The dialog is short enough to read in one glance.
- [ ] Keyboard-only and screen-reader use have been walked through.
