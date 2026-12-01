<!--
When to use: when one page shows several related views behind tabs — details, activity, settings — and lazy loading, keyboard use, and the URL contract must be pinned down.
When not to use: for an accordion of stacked sections (use the accordion template); for navigation between pages (use the navigation-bar or sidebar-layout template); for two views that are really one form split in two (keep it one form).
-->

# Tabs panel spec: <Panel name>

One tab set for <the page, e.g. the record detail page>. Tabs switch views without leaving the page — each tab is one view, and the user always knows which one they are on.

## Tabs

| Tab | Content | Default |
| --- | -------- | ------- |
| `<e.g. Details>` | `<e.g. the record's fields>` | `<yes — the first tab>` |
| `<e.g. Activity>` | `<e.g. the change history>` | `<no>` |
| `<e.g. Settings>` | `<e.g. the record's settings>` | `<no>` |

- Tab rule: `<at most <e.g. 5> tabs; a tab that is rarely opened becomes a link, not a tab>`
- Tab labels: `<short nouns, one or two words; no tab label wraps to two lines>`
- Badges: `<none | a count badge on one tab, e.g. unread activity — at most one badge>`

## Lazy loading

- Loading rule: `<each tab loads its content when first selected, not on page load>`
- Loading state: `<a skeleton inside the tab panel — see the loading-state template>`
- Caching: `<once loaded, a tab's content is kept; switching back does not refetch>`
- Refresh: `<switching tabs never refetches; a manual refresh control lives inside the tab if the data goes stale>`

## Keyboard navigation

- Arrow keys: `<Left/Right move between tabs; Home/End jump to first/last — per the tablist pattern>`
- Activation: `<arrowing moves focus and selects the tab | arrowing moves focus only, Enter/Space selects — pick one>`
- Tab key: `<Tab moves from the active tab into the panel content, not to the next tab>`

## URL / hash contract

- URL: `<the active tab is in the URL, e.g. ?tab=<activity> or #<activity> — pick one>`
- Deep link: `<opening the URL with a tab param selects that tab>`
- Invalid tab: `<an unknown tab param falls back to the default tab>`
- Back button: `<switching tabs adds a history entry | replaces the current entry — pick one>`

## Accessibility

- Roles: `<role="tablist" on the tabs, role="tab" with aria-selected, role="tabpanel" with aria-labelledby>`
- Inactive panels: `<hidden with the hidden attribute — never display:none via CSS alone>`
- Focus: `<the active tab is the only tab in the Tab order (roving tabindex)>`
- Contrast: `<tab text meets 4.5:1; the active tab is marked by more than colour alone>`

## Done means

- [ ] Tabs, content, and the default tab are listed.
- [ ] Lazy loading and caching rules are written down.
- [ ] Keyboard pattern and URL contract are specified.
- [ ] The tab set works with a keyboard and a screen reader.
