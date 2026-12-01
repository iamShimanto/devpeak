---
name: mobile-forms
description: Build a form the phone way — validation as the user types, the right keyboard, and errors that say how to fix them; use it when a screen collects input.
invoked-by: both
cost: medium
---

## Purpose

A form on a phone is typed with a thumb, on a small keyboard, often standing up. Mobile-forms builds the form for that reality: the right keyboard for each field, validation as the user types, and an error that says how to fix the field — not that the field is wrong.

A form that waits until submit to say what is wrong wastes the user's time twice: once typing, once fixing. A form that validates as the user types catches the mistake while the field is still in front of them.

## Inputs

- The fields the form collects, and the rules each one must pass.
- Which fields are required, and what happens when one is empty.
- The keyboard each field needs — number, email, phone, plain text.
- What the form does on submit, and what it does when submit fails.

## Steps

1. List the fields from the mobile-form template, with the rule and the keyboard for each one.
2. Validate as the user types: the rule runs on change, the error appears under the field, and the error names the fix.
3. Order the fields for a thumb: the most important first, the keyboard switching to match each field, the submit button reachable without scrolling back.
4. Handle submit failure as a state, not a crash: the values stay, the failed field is named, and the user can retry without retyping.
5. Persist a draft where the form is long — a draft lost to a phone call is a form the user will not fill in twice.
6. Test the form with the mobile-testing skill: every rule, every keyboard, and a failed submit.

## Outputs

- A form with per-field validation, keyboards, and fixable errors.
- A submit path that keeps the user's values on failure.
- A draft for long forms, and tests covering the rules.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Validation on submit is enough." | Validation on submit tells the user after they have finished that they started wrong; per-field validation tells them while the field is still in front of them. |
| "The default keyboard is fine for every field." | The default keyboard for a phone number is a punishment; the keyboard matches the field, and the user notices when it does not. |
| "A failed submit can just clear the form." | A cleared form is a user who will not fill it in again; the values stay, the failure is named, and retry is one tap. |

## Red flags

- Validation only on submit, or no validation at all.
- The wrong keyboard for a field, or the same keyboard for all of them.
- An error that says a field is wrong without saying how to fix it.
- A failed submit that clears what the user typed.
- A long form with no draft.

## Golden run

- **Input:** A loan application form: name, phone, amount, and income, with rules for each and a submit that can fail.
- **Expected output:** A form with per-field validation and matching keyboards, errors that name the fix, values kept on a failed submit, and a draft that survives a restart.
- **Pass criteria:** Every rule is tested, every keyboard matches its field, and a failed submit keeps the values and names the field.
- **Cost:** medium — form, validation, keyboards, draft, and tests for four fields.
- **Context:** ~948 tokens to load the full skill; ~38 tokens descriptions-first.

## Done means

- [ ] Every field has a rule, a keyboard, and an error that names the fix.
- [ ] Validation runs as the user types, not only on submit.
- [ ] A failed submit keeps the values and names the failed field.
- [ ] Long forms persist a draft.
- [ ] Tests cover every rule and a failed submit, and they pass.
- [ ] The form came from the mobile-form template.
