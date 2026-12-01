<!--
When to use: when one list endpoint must let callers narrow results and choose their order, with a fixed set of allowed fields.
When not to use: for free-text search — use the search-endpoint template; for a list with no filtering at all, use the pagination-spec template alone.
-->

# Filter and sort spec: <Resource> list

This spec defines how one list endpoint filters and sorts `<Resource>` — the filter fields, the operators, and the sort keys allowed.

## Filter fields

- Allowed filters: `<field>` (`<type>`, `<meaning>`), one line per field, no others.
- An unknown filter parameter returns `400` naming the parameter and listing the allowed ones.
- A filter parameter sent twice is a `400`; the endpoint never silently picks one value.
- Filters apply before pagination, so a page always holds filtered results, never unfiltered ones.

## Operators

- Equality is the default: `<field>=<value>` means exactly equal.
- Extra operators, if any: `<field>__<operator>=<value>` for `<operators, e.g. gt, lt, gte, lte, in, contains>`.
- `in` takes a comma-separated list capped at `<n>` values; more than `<n>` returns `400`.
- An operator that does not exist for a field returns `400` naming the field and its allowed operators.
- String matching is `<case-sensitive | case-insensitive>`; document the choice, because callers will depend on it.

## Value rules

- Each filter value is validated like any other input: wrong type or out-of-range value returns `400`.
- Date filters accept `<format, e.g. ISO 8601 date>` only; a date range needs both ends or neither, per `<rule>`.
- A filter on a field the caller may not see returns `400`, never a filtered leak of hidden data.
- Empty-string filter values are treated as `<absent | a literal empty match>` — pick one and state it here.

## Sort keys

- Allowed sort keys: `<key>` (default direction `<asc|desc>`), one line per key.
- Sort parameter format: `sort=<key>` or `sort=-<key>` for descending; the default sort is `<default-sort>`.
- An unknown sort key returns `400` naming the key and the allowed keys.
- Sorting is stable: ties break on `<tiebreaker, e.g. id ascending>`, so paging never reorders equal rows.

## Combined behaviour

- Multiple filters combine with `AND`; there is no `OR` across filters unless this spec adds one explicitly.
- Sort applies after filtering and before pagination; the same filters and sort always return the same order.
- The response echoes the applied filters and sort in `<echo-field>` so the caller can see what was actually used.
- Adding a new filter or sort key later is backwards-compatible; removing one is a breaking change.

## Tests to write

- Each filter alone, two filters combined, each operator, an unknown filter, and an unknown sort key.
- Ascending and descending on each key, ties across pages, and a filter value of the wrong type.
- Test that filtering on a hidden field does not leak which rows match it.
