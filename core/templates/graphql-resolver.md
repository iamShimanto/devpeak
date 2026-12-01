<!--
When to use: when one field on a GraphQL type needs its own resolver — its arguments, its data sources, and its error shape pinned down.
When not to use: for a plain field that maps straight to a stored column — no resolver spec needed; for a REST endpoint, use the api-endpoint template.
-->

# GraphQL resolver: <Type>.<field>

This spec defines one GraphQL resolver, `<Type>.<field>` — the field, its arguments, its data sources, and its error shape.

## Field

- Schema: `<Type>.<field>(<arguments>): <ReturnType>`; the field is `<nullable | non-null>` because `<reason>`.
- It returns `<what, e.g. one <Resource> / a list of <Resource> / a computed <value>>`.
- The field is available to `<who, e.g. any signed-in user / only <role>>`; other callers get the field as null or an error per the error section.
- A field that needs a new type must define that type in `<schema-location>`; inline anonymous shapes are not used.

## Arguments

- `<arg>` (`<type>`, required) — `<meaning and validation>`.
- `<arg>` (`<type>`, optional, default `<default>`) — `<meaning and validation>`.
- `<arg>` (`<type>`, optional) — `<meaning and validation>`.
- An unknown argument is rejected by the GraphQL layer before the resolver runs; the resolver never sees it.
- Argument validation errors follow the error shape below, with one entry per bad argument.

## Data sources

- The resolver reads from `<source, e.g. <Service>.<method> / <Repository>.<method>>`; it never queries the database directly.
- For a list field, the resolver batches with `<mechanism, e.g. a DataLoader keyed by <field>>` so N parents do not cause N queries.
- List arguments for paging follow the pagination-spec template: `<cursor-or-offset>`, default `<n>`, maximum `<m>`.
- The resolver's own cost is bounded: it loads at most `<n>` rows and never walks an unbounded relation.

## Authorisation and visibility

- Before loading, check `<rule, e.g. the caller may see this <parent> and this field>`; a caller who may not see it gets `<null | an error>` — pick one and state it.
- Fields the caller may not see are never used to filter or sort in a way that leaks their values.
- The resolver returns only the fields the caller's role may read; hidden fields are omitted, never nulled with a hint they exist.

## Error shape

- Expected failures (not found, not allowed, bad argument) are returned as GraphQL errors with `extensions.code` set to `<CODE>` and a safe message.
- A not-found parent returns `<null for the field | an error>`; the choice matches the field's nullability in the schema section.
- Unexpected failures return `extensions.code: INTERNAL_ERROR` with a generic message; the detail goes to the logs with `<log-fields>`.
- Partial results: when one item in a list fails, the resolver `<fails the whole field | returns null for that item with an error entry>` — pick one.

## Tests to write

- Happy path, each argument's validation failure, the unauthorised caller, and the not-found parent.
- A query for N parents that proves the batching: the data source is called once (or once per batch), not N times.
- A list field at the page-size maximum, and a request that exceeds it.
