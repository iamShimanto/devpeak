<!--
When to use: when a page shows one repeatable item as a self-contained card — a product, an article, a project — and its slots, image, and actions must be consistent.
When not to use: for a dense list of records the user scans and sorts (use the data-table template); for a one-off hero section (design it in place); for a form (use the form template).
-->

# Card layout spec: <Card name>

One card presenting <the item, e.g. a single product>. Cards repeat across a grid, so every slot must behave the same way on every card — long titles, missing images, and missing actions included.

## Content slots

- Media: `<image or video at the top — see Image handling below>`
- Title: `<e.g. product name — one or two lines max, then ellipsis>`
- Subtitle: `<e.g. vendor name or category — one line, muted>`
- Body: `<e.g. short description, <n> lines max — what is cut, and what is never cut>`
- Meta: `<e.g. price and rating, on one line — the order is fixed: <price> then <rating>>`
- Badge: `<none | e.g. "New" or "Sale" — at most one badge, top-left over the media>`

## Image handling

- Aspect ratio: `<e.g. 4:3, fixed for every card>`
- Missing image: `<a placeholder block in the project's neutral colour — never a broken-image icon>`
- Loading: `<a skeleton block while the image loads; the card height never jumps>`
- Alt text: `<the item's title, or empty alt if the title is printed right below it>`
- Image component: `<the framework's built-in image component — never a raw <img>>`

## Actions

- Primary action: `<e.g. "View" — the whole card is clickable, or only the title link — pick one>`
- Secondary action: `<e.g. a "Save" icon button, top-right over the media>`
- Action rules: `<at most two actions per card; actions never overlap the media badge>`
- Disabled state: `<e.g. out-of-stock cards show the action disabled with the reason in text>`

## Responsive behaviour

- Grid: `<e.g. 1 column mobile, 2 tablet, 3 desktop, 4 wide>`
- Card width: `<fluid within the grid; the card never has a fixed pixel width>`
- Stacking: `<slots keep their order at every width; nothing reorders on mobile>`
- Touch: `<the whole card tap target is at least 44px tall where it is clickable>`

## States

- Loading: `<skeleton card matching the slots — see the loading-state template>`
- Empty content: `<a slot with no value is omitted, not shown as "—" or "N/A">`
- Error: `<a card that fails to load shows a retry inside the card, not a page error>`

## Accessibility

- Link: `<one link per card — the card is not a link wrapping a link>`
- Heading: `<the title is a heading at the right level for the page>`
- Focus: `<a visible focus ring around the whole card when it is the clickable element>`

## Done means

- [ ] Every slot is listed with its content and its limits.
- [ ] Long, short, and missing content all render gracefully.
- [ ] Image, loading, and error behaviour are specified.
- [ ] The grid holds at mobile, tablet, and desktop widths.
