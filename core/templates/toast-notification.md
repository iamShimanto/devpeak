<!--
When to use: when an action finishes and the user needs a short, non-blocking confirmation — saved, deleted, failed — specified as one toast, not a page.
When not to use: for an error that blocks the user's next step (show it inline, in the form or page); for a message the user must read before continuing (use a modal dialog); for a permanent status (put it in the page, not a toast).
-->

# Toast notification spec: <Toast name>

One toast for <the event, e.g. confirming a record was saved>. It appears, says its piece, and leaves — the user never has to manage it.

## Types

- Success: `<e.g. green accent, check icon — "Changes saved.">`
- Error: `<e.g. red accent, alert icon — "Could not save. <Retry>">`
- Info: `<e.g. neutral accent, info icon — "New version available.">`
- Warning: `<e.g. amber accent, warning icon — only if this toast needs a warning type>`
- Type rule: `<each type has one colour and one icon, used consistently everywhere; type is never carried by colour alone>`

## Content

- Message: `<exact text, e.g. "<Record name> saved.">`
- Action: `<none | one inline action, e.g. "Undo" or "Retry" — at most one>`
- Length: `<one line, under <e.g. 80> characters; long messages go in the page, not a toast>`
- Title: `<none — toasts have a message, not a title, unless the product uses titles everywhere>`

## Duration and dismissal

- Auto-dismiss: `<success <e.g. 4s>, info <e.g. 5s>, error <stays until dismissed | e.g. 8s>>`
- Dismiss control: `<an × button, labelled "Dismiss", on every toast>`
- Pause on hover: `<the timer pauses while the pointer is over the toast | the timer keeps running — pick one>`
- Undo window: `<if the toast offers Undo, the action is reversible for the toast's lifetime, then it is final>`

## Stacking

- Position: `<e.g. bottom-right on desktop, bottom-centre on mobile>`
- Multiple toasts: `<stack newest on top, at most <e.g. 3> visible; older ones are dismissed or queued>`
- Overflow: `<beyond <e.g. 3>, new toasts replace the oldest — no toast is ever lost silently if it carries an error>`
- No overlap: `<toasts never cover the primary action button or the navigation>`

## Accessibility

- Announcement: `<toasts live in an aria-live="polite" region; errors use role="alert">`
- Focus: `<toasts never steal focus; the dismiss button is reachable by keyboard>`
- Motion: `<the slide-in animation is skipped when the user prefers reduced motion>`
- Contrast: `<message text meets 4.5:1 against the toast background>`

## Done means

- [ ] Type, message, and action are written out.
- [ ] Duration and dismissal rules are pinned down.
- [ ] Stacking and position are specified.
- [ ] Screen-reader announcement and keyboard dismissal work.
