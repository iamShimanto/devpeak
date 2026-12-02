---
name: form
description: "Build one accessible form: labels, field errors, client and server validation, submit states, no lost input; use it when the spec calls for a form on a page."
cost: low
model_tier: default
group: build
---

## Purpose

Build one accessible form: labels, field errors, client and server validation, submit states, no lost input; use it when the spec calls for a form on a page.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:form-engineer | Builds the form: labels, errors, both validation layers. |
| 2 | skill:build-form | Runs the form flow from the form template. |

## Inputs

- The form's fields and validation rules.
- The form template from core/templates/form.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: form built — every field labelled, errors shown, a failed submit keeps its input.
```

## Done means

- [ ] Every field has a real label; placeholder text is never the label.
- [ ] Client and server validation agree.
- [ ] A failed submit keeps its input and the form works by keyboard.
