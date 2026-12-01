<!--
When to use: when a button or link needs a small floating list of actions — sort options, row actions, account actions — with keyboard navigation and dismissal specified.
When not to use: for a select field in a form (use a native select or the input-field template); for navigation (use the navigation-bar template); for a modal dialog (use the modal-dialog template).
-->

# Dropdown menu spec: <Menu name>

One dropdown menu for <its purpose, e.g. the sort options on a list>. It opens from a trigger, offers a short list, and closes the moment the user has chosen — or changed their mind.

## Trigger

- Trigger: `<the element, e.g. a button labelled "Sort" with a chevron icon>`
- Trigger label: `<exact text, or an aria-label for an icon-only trigger, e.g. "More actions">`
- Trigger state: `<aria-expanded="true" while open, "false" while closed; aria-haspopup="menu">`

## Items

| Item | Action | Icon |
| ---- | ------ | ---- |
| `<e.g. Newest first>` | `<e.g. sorts the list newest first>` | `<none | icon name>` |
| `<e.g. Oldest first>` | `<e.g. sorts the list oldest first>` | `<none | icon name>` |
| `<e.g. Name A–Z>` | `<e.g. sorts alphabetically>` | `<none | icon name>` |

- Item rule: `<at most <e.g. 8> items; items are actions, not navigation — a link inside a menu is the exception, not the norm>`
- Separators: `<a divider groups related items, e.g. sort options above, view options below>`
- Destructive item: `<e.g. Delete — styled red, placed last, separated by a divider>`
- Disabled item: `<greyed, not selectable, with the reason in its label if it is not obvious>`

## Keyboard navigation

- Open: `<Enter, Space, or Down arrow on the trigger opens the menu and focuses the first item>`
- Move: `<Up/Down move between items; Home/End jump to first/last>`
- Select: `<Enter or Space runs the focused item>`
- Type-ahead: `<typing a letter jumps to the next item starting with it | not supported — pick one>`
- Close: `<Escape closes the menu and returns focus to the trigger>`

## Dismissal

- Closes on: `<item selected, Escape, click outside, or Tab moving away — all four>`
- Focus return: `<focus returns to the trigger on every close>`
- Reopen: `<reopening shows the same items; the previous selection is remembered where it matters, e.g. the current sort is checkmarked>`

## Placement

- Position: `<below the trigger, aligned to its <left | right> edge>`
- Overflow: `<if there is no room below, the menu opens above; it never overflows the viewport>`
- Width: `<at least the trigger's width, at most <e.g. 280px>; long labels wrap, never clip>`

## Accessibility

- Roles: `<role="menu" on the list, role="menuitem" on items — or a simpler listbox pattern if the items are options>`
- Screen reader: `<the open state and the item count are announced>`
- Contrast: `<item text meets 4.5:1; the hovered item is marked by more than colour alone>`

## Done means

- [ ] Trigger, items, and their actions are listed.
- [ ] Keyboard navigation and all four dismissal paths are specified.
- [ ] Placement and overflow rules are written down.
- [ ] The menu works with a keyboard and a screen reader.
