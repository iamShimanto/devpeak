<!--
When to use: when a site or app needs one top navigation bar specified — its links, active state, mobile behaviour, and what changes when the user signs in.
When not to use: for in-page section navigation (use anchor links in the page); for app-internal sidebar navigation (use the sidebar-layout template); for a footer link list (specify it with the page, not as a nav bar).
-->

# Navigation bar spec: <Nav name>

One navigation bar for <the site or app, e.g. the public marketing site>. It is on every page, so it must be short, fast, and identical everywhere.

## Links

- Primary links: `<the <e.g. 4–6> links, in order — e.g. Product, Pricing, Docs, Blog>`
- Link labels: `<short nouns, one or two words each; no sentence-length labels>`
- Logo: `<links to the home page; the logo is the home link, not a separate "Home" link>`
- Order rule: `<most-used first; the order never changes between pages>`

## Active state

- Current page: `<the link for the current page is marked active — bold, underline, or a pill — pick one>`
- Active detection: `<exact URL match | section match, e.g. /docs/* marks Docs active — state the rule>`
- Home: `<the logo shows active on the home page, or nothing shows active — pick one>`

## Actions

- Primary action: `<e.g. a "Sign up" button on the right>`
- Secondary action: `<e.g. a "Sign in" link next to it>`
- Search: `<none | a search icon opening the search bar — see the search-bar template>`

## Auth-dependent items

- Signed out: `<shows <Sign in> and <Sign up>; no account menu>`
- Signed in: `<shows the user's avatar/name menu with <Profile, Settings, Sign out>; Sign in / Sign up are hidden>`
- Role-dependent: `<e.g. an Admin link appears only for admins — state the rule, never show a link the user cannot open>`

## Mobile behaviour

- Breakpoint: `<below <e.g. 768px> the links collapse into a menu>`
- Menu trigger: `<a hamburger button labelled "Menu", with aria-expanded>`
- Menu panel: `<slides down / slides in from the side — pick one; closes on link click and on Escape>`
- Menu content: `<the same links in the same order, plus the sign in / sign up actions>`
- Sticky: `<the bar sticks to the top on scroll | scrolls away — pick one>`

## Accessibility

- Landmark: `<wrapped in <nav aria-label="Main">; only one main nav per page>`
- Keyboard: `<every link and button is Tab-reachable; the mobile menu traps nothing — it closes on Escape and returns focus to the trigger>`
- Contrast: `<link text meets 4.5:1 against the bar background>`
- Skip link: `<a "Skip to content" link is the first focusable element on the page>`

## Done means

- [ ] Links, order, and active rule are written down.
- [ ] Signed-in and signed-out states are both specified.
- [ ] Mobile menu behaviour is pinned down.
- [ ] Keyboard and screen-reader use have been walked through.
