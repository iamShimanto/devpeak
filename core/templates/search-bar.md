<!--
When to use: when a page needs a search box over one dataset — records, docs, products — with suggestions and a no-results state specified before it is built.
When not to use: for filtering an already-visible list by a fixed set of values (use the filter-panel template); for site-wide search across many types (specify that as its own search experience); for a plain text input (use the input-field template).
-->

# Search bar spec: <Search name>

One search bar over <the dataset, e.g. all products>. It takes a query, shows matches, and says plainly when nothing matches.

## Input

- Placeholder: `<e.g. "Search <records>…" — says what is searchable>`
- Label: `<a visible label or an aria-label, e.g. "Search <records>">`
- Minimum query: `<e.g. 2 characters before searching starts>`
- Debounce: `<search runs <e.g. 300ms> after the user stops typing>`
- Clear: `<an × button appears when there is text; clicking it clears the query and restores the full list>`

## Suggestions

- Suggestions: `<shown | not shown — if shown, the top <e.g. 5> matches as the user types>`
- Suggestion content: `<e.g. the record title plus one identifying detail>`
- Keyboard: `<Down/Up moves through suggestions, Enter picks one, Escape closes the list>`
- Click: `<clicking a suggestion navigates to it / fills the query — pick one>`
- Highlighting: `<the matching part of each suggestion is bolded>`

## Submit behaviour

- Submit: `<Enter or the search button runs the search and shows the results view>`
- Results view: `<the same page filtered | a dedicated results page at <URL> — pick one>`
- Query in URL: `<the query is in the URL, e.g. ?q=<query>, so results can be shared and the back button works>`
- Loading: `<a spinner inside the bar while searching — see the loading-state template>`

## No-results state

- Message: `<exact text, e.g. 'No <records> found for "<query>".'>`
- Guidance: `<one line of help, e.g. "Check the spelling, or try a different term.">`
- Action: `<e.g. "Clear search" restores the full list>`
- Suggestions: `<none | "Popular searches: <a>, <b>, <c>" — only if the product has them>`

## Accessibility

- Combobox: `<role="combobox" with aria-expanded and aria-controls on the input; the list is role="listbox">`
- Announcement: `<the result count is announced, e.g. "<n> results for <query>">`
- Focus: `<focus stays in the input while suggestions are open>`
- Contrast: `<suggestion text meets 4.5:1>`

## Done means

- [ ] Placeholder, debounce, and minimum query are numbers and text, not vibes.
- [ ] Suggestions, submit, and URL behaviour are specified.
- [ ] No-results copy and its action are written out.
- [ ] Keyboard-only use walks the suggestions and submits.
