<!--
When to use: when users must find items by free text, filters, or both, on one list that is too large to browse page by page.
When not to use: for a plain list with no text query — use the pagination-spec and filter-spec templates instead; for a single-item lookup by id, use the crud-endpoint template.
-->

# Search endpoint: <Resource> search

This spec defines one search endpoint for `<Resource>` — its query syntax, filters, ranking, pagination, and what an empty result looks like.

## Endpoint and query syntax

- Method and path: `GET /api/<resources>/search?q=<query>`.
- `q` is free text matched against `<searchable-fields>`; it is optional when filters alone narrow the list.
- An empty or whitespace-only `q` with no filters returns `<empty-query-behaviour, e.g. the newest items>`, never an error.
- Query terms are combined with `<AND-or-OR>`; quoted phrases match exactly, e.g. `"<example-phrase>"`.
- Special characters in `q` are treated as literal text, never as query operators the caller can inject.

## Filters

- Supported filters: `<filter-name>=<value>` for each of `<filter-fields>`.
- A filter value outside its allowed set returns `400` naming the filter and the allowed values.
- Filters combine with `AND`; the text query narrows within the filtered set, not the other way round.
- Filters that match nothing are valid — they produce an empty result, not an error.

## Ranking

- Results are ranked by `<ranking-rule, e.g. text relevance, then <secondary-key> descending>`.
- Relevance means `<what-counts, e.g. matches in <title-field> outrank matches in <body-field>>`.
- The ranking must be stable: the same query and data return the same order on every call.
- Never rank by a field the caller cannot see; hidden fields must not leak through ordering.

## Pagination

- Pagination follows the pagination-spec template: `<cursor-or-offset>`, default page size `<n>`, maximum `<m>`.
- The response includes `<total-or-next-cursor>` so the caller knows whether more results exist.
- A page size above the maximum is clamped to the maximum, not rejected; a negative page is a `400`.

## Response shape and empty results

- Success returns `200` with `<response-envelope>`: items, `<pagination-fields>`, and `<echoed-query-and-filters>`.
- Each item returns `<item-fields>` only — never the full stored record if it holds fields the search must not expose.
- Zero matches return `200` with an empty items array and `<total>=0`, never `404`.
- Include `<suggestion-field>` only when the search can offer a genuine correction, e.g. `<example>`; otherwise omit it.

## Performance and tests

- Target: p95 under `<ms>` for `<typical-query>` against `<data-volume>`; add the index named in the repository spec.
- Tests: exact match, partial match, phrase match, each filter alone and combined, empty result, and oversized page size.
- Test that a query with only special characters returns a valid empty or unfiltered result, not a `500`.
