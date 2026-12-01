<!--
When to use: every time the build-form skill builds a form — copy this scaffold and replace <Form> with the real name.
When not to use: for a page (use the build-page skill instead); for a single-field action like a search box or a delete confirmation — a full form scaffold is heavier than the job needs.
-->

# Form scaffold: <Form>

This is a scaffold, not working code. Replace every `<Form>` placeholder with the form's real name, fill in each TODO, and delete the guidance notes as you go. The build-form skill walks through these parts in order.

> Note: if the project runs `.ts` directly under Node's type stripping, use only erasable TypeScript — no parameter properties, enums, or namespaces. Node rejects those at load time even though `tsc` accepts them.

## Layout

```
components/<Form>/
  <Form>.tsx        # the form — fields, labels, errors, submit state
  validation.ts     # client validation — mirrors the server's rules
  <Form>.test.tsx   # tests — each rule failing, server rejection, success
```

## Fields — <Form>.tsx

```tsx
// TODO: the fields of <Form>.
// - List every field with its label, input type, and whether it is required.
// - Every field gets a real label, tied to its input. Placeholder text is
//   not a label.
// - Add a short hint where the expected format is not obvious.
// - Reuse the project's shared input components. Build a new input only
//   when nothing existing fits, and build it with the build-component skill.
```

## Validation — validation.ts

```tsx
// TODO: the client validation rules for <Form>.
// - One rule per field, mirroring the server's rules exactly.
// - The server is the source of truth: when a server rule changes, the
//   client rule changes in the same change.
// - Each rule returns a plain-language error message for its field.
```

## Errors and submit — <Form>.tsx

```tsx
// TODO: the submit flow for <Form>.
// - Submit shows a busy state on the button and disables it against
//   double-submit.
// - Server errors appear next to the field they belong to, in plain
//   language, and are announced to assistive technology.
// - A form-level error with no field attached goes in a visible summary
//   at the top, with focus moved to it.
// - A failed submit keeps every field value. Never clear the form on error.
// - On success, show a clear confirmation and move focus somewhere sensible.
// - After a failed submit, focus lands on the first field with an error.
// - The whole form works by keyboard alone, in visual tab order.
```

## Test — <Form>.test.tsx

```tsx
// TODO: one test per case, plus:
// - one test for each client validation rule failing, with the error shown
//   next to its field,
// - one test where the server rejects the submission and every field value
//   survives,
// - one test for a successful submit showing the confirmation,
// - one test completing the form by keyboard alone.
```

## Done means

- [ ] The form covers exactly one submission from the spec.
- [ ] Every field has a real label; placeholder text is never the label.
- [ ] Client validation mirrors the server's rules, and the server remains the source of truth.
- [ ] Errors appear next to the field that caused them, in plain language.
- [ ] A failed submit keeps every field value; a successful submit shows a clear confirmation.
- [ ] The submit button shows a busy state and cannot be double-submitted.
- [ ] The whole form works by keyboard alone, with focus on the first error after a failed submit.
- [ ] Tests cover each validation rule, the server-rejection case with input preserved, and the success case.
- [ ] Lint and type checks pass, and the form has been handed to code-review.
