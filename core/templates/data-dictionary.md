<!--
When to use: when one domain needs a data dictionary — every field, what it means, where it comes from, and who owns it.
When not to use: do not use it as a dump of every table in the database, and never let it go stale — a dictionary nobody updates is worse than none.
-->

# Data dictionary: <Domain name>

This dictionary defines every field in the <domain> domain: what it means, where it comes from, and who owns it.

## Domain

- Domain: <e.g. billing> — the tables: `<table>`, `<table>`, `<table>`.
- Owner: <name or role> — the person who approves changes to this dictionary.
- Last updated: <date> — update it in the same change that changes a field.

## How to read this

- **Source** is where the value comes from: user input, another system, or computed.
- **Owner** is who decides what the field means — not who wrote the code.
- A field not listed here does not exist yet, or was removed — check the schema design doc for the change.

## Fields

### `<table>`

| Field | Type | Meaning | Source | Owner |
| ----- | ---- | ------- | ------ | ----- |
| `id` | <e.g. uuid> | <The unique id of the row> | <generated> | <owner> |
| `<field>` | <type> | <What it means, in plain language> | <e.g. user input on the signup form> | <owner> |
| `<field>` | <type> | <What it means, including the unit or format> | <e.g. computed from `<field>` + `<field>`> | <owner> |
| `created_at` | <timestamp> | <When the row was created, UTC> | <generated> | <owner> |
| `updated_at` | <timestamp> | <When the row was last changed, UTC> | <generated> | <owner> |

### `<table>`

| Field | Type | Meaning | Source | Owner |
| ----- | ---- | ------- | ------ | ----- |
| `id` | <e.g. uuid> | <The unique id of the row> | <generated> | <owner> |
| `<field>` | <type> | <What it means> | <source> | <owner> |

## Enums and codes

- `<field>` values: `<value>` — <meaning>; `<value>` — <meaning>.
- `<field>` values: `<value>` — <meaning>; `<value>` — <meaning>.
- A code that no longer occurs is kept listed with "(retired)" — old rows still carry it.

## Derived fields

- `<field>` = <the formula, e.g. `total = subtotal + tax - discount`>.
- `<field>` = <the formula, and when it is recalculated>.

## Sensitive fields

- <Field>: <why it is sensitive, and who may read it — e.g. only the owner and support>.
- <Field>: <never exported, never logged>.
- Masking rule: <e.g. shown as `•••• <last 4>` outside the owner's own view>.
