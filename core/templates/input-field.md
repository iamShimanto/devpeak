<!--
When to use: when a form needs one text-based input field specified — label, keyboard, validation, and error text — before the form-engineer builds it.
When not to use: for a select, checkbox, radio group, or date picker (each has its own template); for a file upload (use the file-input template); for a field that is really a search box (use the search-bar template).
-->

# Input field spec: <Field name>

One input field collecting <what it collects, e.g. the user's email address>. The field's job is to make the right value easy to type and the wrong value easy to spot.

## Identity

- Label: `<exact label text, e.g. Work email>`
- Name / id: `<field name used by the form, e.g. email>`
- Input type: `<text | email | tel | url | number | password | search>`
- Keyboard: `<the virtual keyboard this type summons on mobile, e.g. email keyboard with @ and .com>`
- Autocomplete: `<the autocomplete attribute, e.g. email — or "off" with a reason>`
- Placeholder: `<short example of the expected value, e.g. you@company.com — never a substitute for the label>`

## Value rules

- Required: `<yes | no — and what "required" means for an empty submit>`
- Format: `<the pattern it must match, e.g. a valid email address>`
- Length: `<minimum <n> characters, maximum <n> characters>`
- Allowed characters: `<e.g. letters, digits, hyphens only — state it, don't imply it>`
- Default value: `<none | a pre-filled value and where it came from>`

## Validation

- Validate on: `<blur | on change after first blur | on submit only — pick one and keep it consistent across the form>`
- Error message: `<exact text shown, e.g. "Enter a valid email address." — says what is wrong and how to fix it>`
- Success signal: `<none | a check mark after a valid value — only if the form uses success signals everywhere>`
- Server errors: `<how a server-side rejection is shown — same error slot, same wording style>`

## States

- Default: `<border, background, text colour from the tokens>`
- Focus: `<visible focus ring; label stays visible, never floats away>`
- Disabled: `<greyed, not editable, value still submitted if the form needs it>`
- Read-only: `<value shown but not editable — used when the value comes from elsewhere>`
- Error: `<red border plus the error message below the field; colour alone never carries the error>`

## Accessibility

- Label: `<a real <label> linked by for/id — never placeholder-only>`
- Error announcement: `<error text linked with aria-describedby; announced when it appears>`
- Required: `<aria-required="true" and a visible * or "(required)" in the label>`
- Hint text: `<any hint sits in a <p> linked with aria-describedby, not in the placeholder>`

## Done means

- [ ] Label, placeholder, and error text are written, not invented in code.
- [ ] Validation timing and messages are pinned down.
- [ ] Keyboard, autocomplete, and screen-reader behaviour are specified.
- [ ] Empty, invalid, and valid values all render correctly.
