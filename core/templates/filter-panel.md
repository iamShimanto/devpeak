<!--
When to use: when a list page needs the user to narrow results by several criteria at once — status, category, date — with the combination rules and clear-all specified.
When not to use: for a single free-text query (use the search-bar template); for one sort order (that belongs in the data-table spec); for filters that are really navigation (use the navigation-bar or sidebar-layout template).
-->

# Filter panel spec: <Panel name>

One filter panel for <the list, e.g. the orders list>. Filters narrow the same list the user is looking at — they never navigate away.

## Filters offered

| Filter | Control | Options |
| ------ | ------- | ------- |
| `<e.g. Status>` | `<checkbox group | radio group | select>` | `<e.g. Pending, Paid, Shipped, Cancelled>` |
| `<e.g. Category>` | `<checkbox group | select>` | `<e.g. the <n> categories, in <order>>` |
| `<e.g. Date range>` | `<date range picker>` | `<e.g. Last 7 days, Last 30 days, Custom>` |
| `<e.g. Price>` | `<min/max inputs>` | `<e.g. any amount from <min> to <max>>` |

- Filter rule: `<at most <e.g. 5> filters; a filter nobody uses is removed, not hidden>`
- Defaults: `<no filters applied on first load | <these> filters pre-applied — pick one and say why>`

## How filters combine

- Within one filter: `<OR — checking two statuses shows records matching either>`
- Across filters: `<AND — status AND category must both match>`
- Search interaction: `<filters apply on top of the search query; clearing the search keeps the filters>`
- Invalid combinations: `<a combination with zero possible results is allowed — the no-results state explains it>`

## Applying and clearing

- Apply: `<immediately on change | only after an "Apply filters" button — pick one>`
- Clear one: `<each active filter shows as a removable chip above the list>`
- Clear all: `<a "Clear all" button, visible whenever any filter is active>`
- After clearing: `<the full list returns, with the same sort and page size>`

## Result count

- Count display: `<"<n> <records>" updates live as filters change, above the list>`
- Zero results: `<"No <records> match these filters." plus the Clear all action — see the empty-state template>`
- Count timing: `<the count updates with the results, never before them>`

## URL state

- Filters in URL: `<each active filter is a query param, e.g. ?status=paid&category=<x>, so a filtered view can be shared>`
- Back button: `<changing filters adds a history entry | replaces the current entry — pick one>`

## Layout and accessibility

- Placement: `<left sidebar on desktop, collapsible drawer on mobile>`
- Fieldset: `<each filter is a <fieldset> with a <legend> naming it>`
- Keyboard: `<every control is Tab-reachable; chips are removable by keyboard>`
- Announcement: `<the result count is announced when it changes>`

## Done means

- [ ] Every filter, its control, and its options are listed.
- [ ] OR-within / AND-across combination rules are written down.
- [ ] Apply, clear-one, and clear-all behaviour is specified.
- [ ] Result count and URL state are pinned down.
