<!--
When to use: when a page lets the user change their own settings — profile, notifications, preferences — with sections, save behaviour, and dirty-state handling specified.
When not to use: for a one-off create/edit form for a record (use the form template); for an admin editing another user's settings (that is an admin form, not a settings form); for a wizard with ordered steps (specify the wizard flow).
-->

# Settings form spec: <Form name>

One settings form for <the area, e.g. the user's account settings>. Settings persist — the user must always know what changed, whether it saved, and how to undo it.

## Sections

| Section | Fields | Notes |
| ------- | ------ | ----- |
| `<e.g. Profile>` | `<e.g. display name, bio, avatar>` | `<e.g. avatar uses the file-input template>` |
| `<e.g. Notifications>` | `<e.g. email digest, push alerts>` | `<e.g. toggles, each with a one-line description>` |
| `<e.g. Preferences>` | `<e.g. language, timezone, theme>` | `<e.g. selects with fixed option lists>` |

- Section rule: `<at most <e.g. 4> sections; a section is one topic, not one field>`
- Section navigation: `<sections stack on one page | each section is a tab — pick one; see the tabs-panel template if tabs>`

## Save behaviour

- Save model: `<one Save button for the whole form | per-section Save buttons | auto-save on change — pick one>`
- Save button: `<label "Save changes", placed <e.g. at the bottom of the form and sticky on long pages>>`
- Validation: `<invalid fields block the save and are listed at the top, with links to each field>`
- Server errors: `<a failed save shows the error at the top and keeps every edit in place>`
- Optimistic: `<no — the form waits for the server's answer before showing success>`

## Dirty-state handling

- Dirty: `<any change marks the form dirty; the Save button becomes enabled>`
- Leaving dirty: `<navigating away with unsaved changes shows a confirmation: "You have unsaved changes. Leave without saving?">`
- Discard: `<a "Discard changes" action restores the last saved values>`

## Success feedback

- Success message: `<exact text, e.g. "Settings saved." — shown as a toast, see the toast-notification template>`
- Inline signal: `<none | a "Saved <time>" note next to the Save button — pick one>`
- Failed field: `<a field the server rejected is marked with its error, like any other field error>`
- No silent saves: `<every save ends in visible feedback — success or failure, never nothing>`

## Field rules

- Labels: `<every field has a real label — see the input-field template>`
- Toggles: `<a toggle shows its on/off state in text as well as colour>`
- Sensitive fields: `<e.g. email change requires confirmation — state the flow, don't hide it>`
- Read-only values: `<e.g. the account creation date is shown, not editable>`

## Accessibility

- Landmark: `<the form is a <form> with a heading naming it>`
- Error summary: `<a failed save focuses an error summary at the top listing each bad field>`
- Keyboard: `<every control is Tab-reachable; Save is reachable without scrolling the whole form>`

## Done means

- [ ] Sections and their fields are listed.
- [ ] Save model, dirty handling, and discard are specified.
- [ ] Success and failure feedback are written out.
- [ ] No edit is ever lost silently.
