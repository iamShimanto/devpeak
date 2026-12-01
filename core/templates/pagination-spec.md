<!--
When to use: when one list endpoint must page through results that can grow, shrink, or be reordered between calls.
When not to use: for a search endpoint's ranking rules — use the search-endpoint template; for a list that always fits on one page, skip pagination entirely.
-->

# Pagination spec: <Resource> list

This spec fixes how one list endpoint paginates `<Resource>` — cursor versus offset, page size limits, and total counts.

## Choice: cursor or offset

- This endpoint uses `<cursor-based | offset-based>` pagination, because `<reason, e.g. rows are inserted often and offset would skip or repeat items>`.
- Cursor-based: the client sends `cursor=<opaque-cursor>`; offset-based: the client sends `page=<n>&page_size=<n>`.
- The cursor is opaque — the client must never parse it, build one by hand, or store it as a stable bookmark.
- If this choice ever changes, it is a breaking change under the api-versioning template, not a silent swap.

## Page size

- Default page size: `<default>`; maximum: `<maximum>`; minimum: `1`.
- A requested size above the maximum is clamped to the maximum and the response says so in `<clamped-field>`.
- A size of `0`, a negative size, or a non-number returns `400` naming the parameter.
- The maximum exists to bound database and response cost, not to inconvenience the client — pick it from the measured row cost.

## Response shape

- Success returns `200` with `<envelope>`: `items`, plus pagination fields.
- Cursor-based fields: `next_cursor` (null when there is no next page) and `<has-more-field>`.
- Offset-based fields: `page`, `page_size`, `total_pages`, and `total_items`.
- The same page parameters on the same unchanged data must return the same items in the same order.

## Total counts

- This endpoint `<does | does not>` return a total count, because `<reason, e.g. counting <table> on every call is too slow at <volume>>`.
- When a total is returned, it counts items matching the current filters, not the whole table.
- When no total is returned, the client learns there is more only from `next_cursor` / `has_more`.
- Never estimate a total and present it as exact; an estimate must be labelled as one.

## Edge cases

- A cursor for a deleted item still works — pagination resumes after the cursor's position, it does not error.
- An invalid or expired cursor returns `400`, not an empty page that looks like the end of the list.
- A page beyond the last page returns `200` with an empty items array (offset-based) or `next_cursor: null`.
- New items inserted while paging may appear on a later page; the spec states this openly instead of promising a frozen snapshot.

## Tests to write

- First page, middle page, last page, empty list, clamped page size, invalid cursor, and page beyond the end.
- Insert a row mid-walk and confirm no item is returned twice and no item is silently skipped (cursor-based).
- Test that the total, when returned, matches the filtered count exactly.
