<!--
When to use: when a form needs the user to pick a date — a booking date, a due date, a range — with format, limits, and validation errors specified.
When not to use: for typing a date as plain text with no calendar (use the input-field template); for a time-only picker (specify it separately); for a date that is displayed, never chosen (no picker exists).
-->

# Date picker spec: <Field name>

One date picker for <the field, e.g. the booking start date>. The user picks a date from a calendar or types it — both paths must end at the same valid value.

## Format

- Display format: `<e.g. DD MMM YYYY — "12 Mar 2027">`
- Input format: `<the format typed dates must match, e.g. DD/MM/YYYY>`
- Stored value: `<ISO date, e.g. 2027-03-12 — the stored value never depends on display locale>`
- Locale: `<e.g. en-GB — month names, first day of week, and week start follow this locale>`
- Time: `<date only — no time is collected | time is collected separately in <field> — pick one>`

## Range support

- Range: `<single date | a date range with a start and an end — pick one>`
- Range input: `<two fields, start and end | one field with two dates — pick one if a range>`
- Range rules: `<end must be on or after start; selecting a start after the current end clears the end>`
- Range display: `<e.g. "12 Mar – 18 Mar 2027">`

## Min / max dates

- Minimum: `<e.g. today — past dates are disabled in the calendar>`
- Maximum: `<e.g. 12 months from today>`
- Disabled dates: `<e.g. weekends, public holidays — list them, with the reason>`
- Disabled appearance: `<greyed and not selectable; the reason is in the error text if the user types a disabled date>`

## Calendar behaviour

- Opens: `<on focus or on clicking the calendar icon — pick one>`
- Navigation: `<month prev/next buttons plus a month/year selector for jumping far>`
- Today: `<a "Today" button jumps to the current month and selects today>`
- Closes: `<on date selection, on Escape, or on click outside>`
- Keyboard: `<arrow keys move between days; Enter selects; Page Up/Down changes month>`

## Validation errors

- Empty (if required): `<exact text, e.g. "Choose a date.">`
- Bad format: `<exact text, e.g. "Use the format DD/MM/YYYY.">`
- Out of range: `<exact text, e.g. "Choose a date between <min> and <max>.">`
- End before start: `<exact text, e.g. "The end date must be after the start date.">`
- Error display: `<below the field, linked with aria-describedby — see the input-field template>`

## Accessibility

- Label: `<a real <label> linked to the input>`
- Calendar: `<role="dialog" with aria-modal="false" when open; days are buttons with aria-labels like "12 March 2027">`
- Announcement: `<the selected date is announced when it changes>`

## Done means

- [ ] Display, input, and stored formats are written down.
- [ ] Range, min/max, and disabled dates are specified.
- [ ] Every validation error has exact text.
- [ ] The calendar works by keyboard as well as by pointer.
