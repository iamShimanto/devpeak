<!--
When to use: when one request body or query needs its fields checked field by field, with an exact error for each broken rule.
When not to use: for business rules like "this record is in the right state" — those belong in the service; for a whole endpoint's contract, use the api-endpoint template.
-->

# Request validator: <Endpoint> <Payload>

This spec defines one request validator for `<Endpoint>` — the fields, the rules, and the exact error for each broken rule.

## Scope

- Validates `<body | query | params>` of `<METHOD> <path>`; nothing else.
- It runs before the service and before any database call; a request that fails validation never reaches either.
- It checks shape and format only — never existence in the database, never permission, never state.
- The validator's output is a typed `<Payload>` object the service can trust without re-checking.

## Fields

- `<field>` (`<type>`, required) — `<meaning>`.
- `<field>` (`<type>`, optional, default `<default>`) — `<meaning>`.
- `<field>` (`<type>`, required when `<condition>`) — `<meaning>`.
- `<field>` (`<type>`, optional) — `<meaning>`.
- Every field the endpoint accepts is listed here; a field not listed is rejected as unknown, never ignored.

## Rules and errors

- `<field>` must be `<rule, e.g. a string of 3–80 characters>`; otherwise error `<CODE>` with message `"<message>"`.
- `<field>` must be `<rule, e.g. an integer between <min> and <max>>`; otherwise error `<CODE>` with message `"<message>"`.
- `<field>` must match `<rule, e.g. the format <pattern>>`; otherwise error `<CODE>` with message `"<message>"`.
- `<field>` must be one of `<allowed-values>`; otherwise error `<CODE>` with message `"<message>"`.
- When `<field>` is present, `<other-field>` must also be present; otherwise error `<CODE>` with message `"<message>"`.

## Error shape

- All failures return `400` in the API's error-response shape, with one `details` entry per broken field.
- Validation collects every broken field at once; it never stops at the first failure.
- Each `details` entry names the field, the rule's code, and a message a caller can act on.
- The validator never leaks internal detail: no database message, no stack trace, no rule implementation.

## Normalisation

- Before checking, the validator `<normalises, e.g. trims surrounding whitespace on strings, lower-cases <field>>`.
- Normalisation never changes meaning: it must not silently fix a value that should be rejected.
- Defaults are applied only to absent fields, never to fields explicitly sent as null — an explicit null is an error unless the field allows it.
- The validated output carries the normalised values, so the service sees exactly what was checked.

## Tests to write

- One test per rule above: a valid value passes, each broken value fails with the exact code and message.
- A request with every field broken at once returns all of them in `details`.
- An unknown field, a missing required field, and a null where a value is required.
