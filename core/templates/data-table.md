<!--
When to use: when a page must show a list of records the user scans, sorts, and acts on — one table, one dataset, with its columns and row actions pinned down first.
When not to use: for a list of cards with rich media (use the card-layout template); for fewer than five rows that never grow (a simple list is enough); for a form (use the form template).
-->

# Data table spec: <Table name>

One table showing <the records, e.g. all orders for this store>. The user scans it to find one record and act on it — every column must earn its place.

## Columns

| Column | Content | Sortable | Width |
| ------ | ------- | -------- | ----- |
| `<e.g. Order>` | `<e.g. order number, linked to the detail page>` | `<yes | no>` | `<e.g. 120px>` |
| `<e.g. Customer>` | `<e.g. name and email, stacked>` | `<yes | no>` | `<e.g. flexible>` |
| `<e.g. Total>` | `<e.g. amount, right-aligned, currency formatted>` | `<yes | no>` | `<e.g. 100px>` |
| `<e.g. Status>` | `<e.g. status badge — one of <list the values>>` | `<yes | no>` | `<e.g. 110px>` |
| `<e.g. Date>` | `<e.g. created date, relative or absolute — pick one>` | `<yes | no>` | `<e.g. 130px>` |

- Column rule: `<no more than <e.g. 6> columns; a column that is never scanned gets dropped, not hidden>`
- Wrapping: `<long values truncate with an ellipsis and a title tooltip; numbers never wrap>`

## Sorting

- Default sort: `<e.g. newest first by created date>`
- Sort control: `<click the column header; an arrow shows direction; click again reverses>`
- Sort state: `<reflected in the URL query, e.g. ?sort=date&dir=desc, so a sorted view can be shared>`

## Row actions

- Primary action: `<e.g. clicking the row opens the detail page>`
- Row menu: `<e.g. Edit, Duplicate, Delete — in a menu button at the end of the row>`
- Bulk actions: `<none | a checkbox column with a bulk bar offering <actions> — only if the spec needs bulk work>`
- Dangerous actions: `<confirmed in a modal dialog before they run>`

## States

- Loading: `<skeleton rows matching the column layout — see the loading-state template>`
- Empty: `<the empty-state message and action — see the empty-state template>`
- Error: `<a retry button and the error text; the table header stays visible>`
- No results after filtering: `<"No <records> match these filters." plus a Clear filters action>`

## Pagination

- Page size: `<e.g. 25 rows per page>`
- Controls: `<prev/next plus page numbers — see the pagination-controls template>`
- Total: `<"Showing <n>–<m> of <total> <records>" is always visible>`

## Accessibility

- Markup: `<a real <table> with <th scope="col"> headers — never divs pretending to be a table>`
- Sort announcement: `<aria-sort on the sorted header>`
- Row actions: `<keyboard-reachable; the row menu button has an accessible name>`

## Done means

- [ ] Every column is listed with content, sortability, and width.
- [ ] Sorting, row actions, and pagination are specified.
- [ ] Loading, empty, error, and no-results states are covered.
- [ ] The table reads correctly with a screen reader.
