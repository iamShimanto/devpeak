<!--
When to use: when one page needs visual regression tests — the screens, the widths, and how much difference is allowed.
When not to use: do not use it for pages that change every deploy by design, and never approve a diff by eye without checking what actually changed.
-->

# Visual regression plan: <Page name>

This plan defines the visual regression tests for `<page>`: the screens captured, the widths tested, and the diff tolerance.

## Page

- Page: <e.g. `/<route>`> — <one line on what it shows>.
- Why this page: <e.g. the highest-traffic page / the page most often broken by CSS changes>.
- Baseline: <the approved screenshots, stored at `<path>`> — updated only by an explicit approval.

## Screens

| Screen | State | Notes |
| ------ | ----- | ----- |
| <e.g. full page> | <e.g. signed in, 5 items loaded> | <the default state> |
| <e.g. empty state> | <e.g. signed in, 0 items> | <must not render as a broken page> |
| <e.g. error state> | <e.g. the list fails to load> | <the error message must be visible> |
| <e.g. mobile menu open> | <e.g. menu expanded> | <only at mobile widths> |

- Dynamic content is frozen: <e.g. dates, avatars, and counts are mocked to fixed values, so a diff means a real change>.
- Animations are: <disabled / settled before capture — a mid-animation frame is not a diff>.

## Widths

| Width | Device | Why |
| ----- | ------ | --- |
| 390px | <mobile> | <the smallest supported width> |
| 768px | <tablet> | <the breakpoint where the layout changes> |
| 1280px | <desktop> | <the most common width> |
| 1920px | <wide desktop> | <the layout must not stretch or break> |

## Diff tolerance

- Tolerance: <e.g. 0.1% of pixels, or a threshold of <n> in the diff tool>.
- Ignored regions: <e.g. the live clock, the ad slot — masked, never compared>.
- A diff above tolerance: <fails the test — a human reviews the two images before approving>.
- Approving a diff means: <the new screenshot becomes the baseline, and the change is named in the commit>.

## Tooling

- Tool: <e.g. Playwright screenshots / Percy / Chromatic> — config at `<path>`.
- Runs: <e.g. on every PR that touches the page, its components, or the design tokens>.
- Screenshots are stored: <where, and for how long>.

## Pass bar

- All screens at all widths match the baseline within tolerance, or every diff is reviewed and approved by <role>.
- Owner: <name>, review date: <date>.
