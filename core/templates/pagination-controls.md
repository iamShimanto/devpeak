<!--
When to use: when a paginated list needs its page controls specified — buttons, prev/next, page size, and URL state — before the list is built.
When not to use: for infinite scroll (specify the scroll trigger and the "load more" fallback instead); for a list under one page (no pagination exists); for a carousel (specify its own prev/next behaviour).
-->

# Pagination controls spec: <List name>

One set of pagination controls for <the list, e.g. the orders table>. Pagination splits a long list into pages the user can move through and share.

## Page buttons

- Buttons shown: `<e.g. first page, last page, current ±2, with "…" for the gap>`
- Current page: `<marked with aria-current="page" and a distinct style — bold plus a filled background>`
- Ellipsis: `<"…" is text, not a button; it never jumps anywhere>`
- Total pages: `<shown as "Page <n> of <total>" next to the buttons>`

## Prev / next

- Previous: `<labelled "Previous", disabled on page 1>`
- Next: `<labelled "Next", disabled on the last page>`
- Disabled state: `<greyed and not focusable — a disabled prev/next is never a link to page 1>`
- Keyboard: `<both are real buttons, Tab-reachable in order>`

## Page-size picker

- Sizes offered: `<e.g. 10, 25, 50, 100 — default <25>>`
- Control: `<a select labelled "Rows per page">`
- On change: `<returns to page 1 with the new size; the size is remembered for the session>`
- Size limits: `<never below <e.g. 10> or above <e.g. 100> — the API refuses larger pages>`

## URL state

- Page in URL: `<e.g. ?page=<n>&pageSize=<n> — so a page can be shared and the back button works>`
- Invalid page: `<a page number past the last page redirects to the last page; page 0 redirects to page 1>`
- Filters and sort: `<page params combine with the filter and sort params — changing a filter resets to page 1>`

## Behaviour

- On page change: `<the list reloads; the view scrolls to the top of the list>`
- Loading: `<the controls stay visible but disabled while the new page loads>`
- Total count: `<"Showing <n>–<m> of <total> <records>" is always visible next to the controls>`
- Single page: `<when there is one page, the controls are hidden entirely>`

## Accessibility

- Landmark: `<wrapped in <nav aria-label="Pagination">>`
- Labels: `<each page button has an accessible name, e.g. "Go to page 3">`
- Announcement: `<the new page's first row is announced, or focus moves to the list heading>`

## Done means

- [ ] Page-button window, prev/next, and page-size options are specified.
- [ ] URL params and invalid-page handling are written down.
- [ ] Single-page and loading behaviour are covered.
- [ ] Keyboard and screen-reader use have been walked through.
