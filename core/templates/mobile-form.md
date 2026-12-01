<!--
When to use: for one mobile form — copy it, list the fields with their rules and keyboards, and test every rule.
When not to use: for a read-only screen; a screen that collects nothing needs no form.
-->

# Form — <name>

## Fields

| Field | Rule | Keyboard | Error message |
| --- | --- | --- | --- |
| <field> | <the rule it must pass> | <number / email / phone / text> | <the fix, not just the failure> |

## Behaviour

- Validation: <as the user types, under the field>
- Submit: <what happens, and what happens when it fails>
- Draft: <persisted when the form is long — yes / no, and where>

## Failure

- On failed submit: <the values stay, the failed field is named, retry is one tap>

## Test

- [ ] Every rule, every keyboard, and a failed submit.
