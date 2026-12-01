---
name: form-validation
description: Define and wire client-side validation for one form — rules per field, validate-as-you-type vs on-submit, error messages next to the field, server errors mapped back to fields, never losing input; use it when a form must catch bad input before submit.
invoked-by: model
cost: low
---

## Purpose

A form that accepts anything and fails on the server wastes the user's time twice: once typing, once retyping after a round trip. Client-side validation catches bad input where the user can still fix it, next to the field that is wrong. This skill defines and wires validation for one form: a rule for every field, when each rule runs, an error message the user can act on, and a path for server errors back to their field — without ever losing what the user typed.

Validation here is a user-experience job, not a security job. These rules make the form fast and forgiving; they never replace the server's own checks, because anything the browser sends can be forged. A form whose client rules and server rules disagree is worse than one with no client rules: it teaches the user a rule the server then rejects.

The distinction from build-form matters: build-form builds the form itself — its fields, labels, layout, and submit states. This skill starts once the form exists and decides what counts as valid input in it; a beautifully built form can still accept a loan amount of zero. The distinction from input-validation-audit matters too: input-validation-audit is a security audit of inputs at every boundary — injection, traversal, oversized input, wrong types — across the whole service. This skill is the client UX of validation for one form: when a rule runs, what the message says, and how the user recovers. The audit asks whether a hostile input can break the system; this skill asks whether an honest mistake can be fixed in seconds.

## Inputs

- The form itself, built by build-form, with every field labelled and named.
- The spec's rule for every field: required or optional, type, range, length, format, and cross-field rules.
- The server's validation rules and error shape, so client rules match them and server errors map back to fields.
- The project's form conventions: how errors are announced, styled, and linked to their fields.
- The project's tests and code-review step, so the rules are proven before they merge.

## Steps

1. Read the spec for the form. List every field and write its rule in plain words: required or optional, type, range, length, format, and any rule depending on another field, such as a payment that cannot exceed the loan balance.
2. Compare each rule with the server's rule for the same field. Where they differ, stop and raise it; the two must agree on what is valid and on the boundary values.
3. Decide when each rule runs. Validate as the user types only for rules a partial value can already fail without nagging. Validate the whole form on submit, and re-validate a field once corrected.
4. Write one error message per rule, next to the field it belongs to, in words that say how to fix it: "Enter an amount between 100 and 50,000", never "Invalid input" or a bare error code.
5. Wire each message to its field with the platform's association mechanism, so a screen reader announces the error when the field receives focus, and move focus to the first error after a failed submit.
6. Keep the user's input through every failure. A failed validation, submit, or server error must never clear a field.
7. Map server errors back to fields. Match each error to its field by name and show it like a client error. One with no matching field goes to a single form-level message, never dropped.
8. Decide the submit state: disable the submit control while a submit is in flight, show a busy state, and ignore a second submit — a double submit creating two loans is a validation failure.
9. Write the tests: each rule accepts a valid value and rejects an invalid one, boundary values behave as the spec says, a dependent rule fails when its partner field changes, a server error lands on the right field, and input survives a failed submit.
10. Run the tests, then the project's lint and type checks. Hand the change to code-review with the rule list attached. Do not merge, and do not add the next form's rules, until the review verdict is in.

## Outputs

- A rule list for every field, matching the server's rules.
- Validation runs as the user types where safe and on submit always.
- Error messages next to their fields, associated for assistive tech, focus moved to the first error.
- Server errors mapped back to their fields, or to one form-level message.
- Input preserved through every failure, and a submit state that blocks double submits.
- Passing tests for every rule, boundary, dependent rule, and server-error mapping.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The server validates, so the client does not need to | The user then waits a round trip to learn a mistake they could have fixed in place |
| Validate everything as the user types, it is more helpful | A half-typed value fails most rules, so the form nags the user for typing |
| "Invalid input" is enough, the user knows what they typed | The user knows what they typed, not which rule it broke or how to fix it |
| A failed submit can clear the form, the user can retype | Retyping a long form after one mistake is how users abandon the form entirely |
| Server errors can go in one banner, mapping them is extra work | A banner tells the user something failed and leaves them hunting for which field |

## Red flags

- A field has no rule, or its rule exists only in code with no written list.
- A client rule disagrees with the server's rule for the same field.
- An error message names no fix, or appears nowhere near its field.
- A failed submit clears one or more fields.
- A server error shows in a banner with no field named, or is dropped.
- The submit control stays live during a submit, so a double click creates two records.
- A rule was added without a test proving its boundary values.

## Golden run

- **Input:** the loan application form — borrower name required, loan amount required between 100 and 50,000, term required between 6 and 60 months, email required in email format, first payment date after approval; server errors keyed by field name.
- **Expected output:** a rule list for the five fields matching the server, as-you-type checks for format and range, full validation on submit, fixable messages next to each field, focus on the first error, server errors mapped to fields, input preserved on failure, and a blocked double submit.
- **Pass criteria:** every test passes, lint and type checks pass, amounts 0 and 50,001 fail naming the range, a bad email fails as typed, a server error for the amount lands on that field, and a failed submit keeps every typed value.
- **Cost:** low — one form's rules, messages, and tests, one review handoff.
- **Context:** ~1995 tokens to load the full skill; ~62 tokens descriptions-first.

## Done means

- [ ] Every field in the one form has a written rule, including dependent rules.
- [ ] Client rules agree with the server's rules, including boundary values.
- [ ] Validation runs as the user types only where safe, and on submit always.
- [ ] Every error message says how to fix the problem and sits next to its field.
- [ ] Errors are associated with their fields for assistive technology, and focus moves to the first error.
- [ ] Input survives every failure: failed validation, failed submit, server error.
- [ ] Server errors map back to their fields, or to one form-level message, and none are dropped.
- [ ] The submit control blocks a double submit while one is in flight.
- [ ] Tests cover every rule, boundary, dependent rule, and server-error mapping, and all pass.
- [ ] Lint and type checks pass on the new files, and the change has been handed to code-review.
