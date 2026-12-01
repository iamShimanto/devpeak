<!--
When to use: when an app's authenticated area needs a sidebar layout — sections, collapse, and the contract between sidebar and content area — specified before the layout is built.
When not to use: for a public site's top navigation (use the navigation-bar template); for a single page with no sections (a plain page layout is enough); for a mobile bottom-tab layout (specify that separately).
-->

# Sidebar layout spec: <Layout name>

One sidebar layout for <the app area, e.g. the admin dashboard>. The sidebar is the map of the app; the content area is where the work happens. Neither may surprise the other.

## Sidebar sections

- Section 1: `<e.g. Main — Dashboard, <Items>, <Reports>>`
- Section 2: `<e.g. Manage — Settings, <Users>, <Billing>>`
- Section 3: `<e.g. Help — Docs, Support>`
- Section rule: `<at most <e.g. 3> sections; a section with one item is merged into another>`
- Section headings: `<short nouns, one word where possible; headings are not links>`

## Sidebar items

- Item: `<icon + label, e.g. a chart icon with "Dashboard">`
- Active item: `<the current page's item is highlighted — background tint plus bold label>`
- Badges: `<none | a count badge, e.g. unread items — at most one badge per item>`
- Hidden items: `<items the user cannot open are hidden, never shown disabled>`

## Collapse behaviour

- Collapsible: `<yes | no — if yes, a collapse button at the bottom of the sidebar>`
- Collapsed state: `<icons only, labels hidden, tooltips on hover; width <e.g. 64px>>`
- Expanded state: `<icons + labels; width <e.g. 240px>>`
- Persistence: `<the collapsed state is remembered per user across visits | resets on every load — pick one>`
- Mobile: `<below <e.g. 768px> the sidebar becomes an overlay drawer opened by a menu button; it closes on navigation and on Escape>`

## Content area contract

- Width: `<content max-width <e.g. 1200px>, centred, with <e.g. 24px> padding>`
- Header: `<every content page has a page title and, where needed, a primary action on the right>`
- Scrolling: `<the sidebar stays fixed; only the content area scrolls>`
- Loading: `<navigating between sections shows a loading state in the content area only — the sidebar never reloads>`

## Accessibility

- Landmark: `<sidebar is <nav aria-label="<e.g. Main menu>">; content is <main>>`
- Collapse button: `<labelled "Collapse sidebar" / "Expand sidebar", with aria-expanded>`
- Keyboard: `<sidebar links are Tab-reachable in order; the drawer traps nothing>`

## Done means

- [ ] Sections, items, and active rule are listed.
- [ ] Collapse and mobile drawer behaviour are specified.
- [ ] The content area contract is written down.
- [ ] The layout holds at mobile, tablet, and desktop widths.
