<!--
When to use: when one page needs accessibility tests — keyboard, screen reader, contrast, and the bar it must clear.
When not to use: do not use it as a one-off manual check with no repeatable tests, and never ship a page that fails the keyboard checks.
-->

# Accessibility test plan: <Page name>

This plan defines the accessibility tests for `<page>`: keyboard, screen reader, contrast, and the bar the page must clear.

## Page

- Page: <e.g. `/<route>`> — <one line on what it does>.
- Standard: <e.g. WCAG 2.2 AA> — the bar is the standard, not a looser local target.
- Tooling: <e.g. axe-core in the test suite, plus manual checks with <screen reader>>.
- Runs: <e.g. on every PR that touches the page, and in the release checklist>.

## Keyboard

- Tab order follows: <the visual order — no jumps, no traps>.
- Every interactive element is reachable: <links, buttons, inputs, menus, dialogs>.
- Focus is visible: <a visible focus ring on every focusable element>.
- Escape closes: <dialogs, menus, and popovers — and focus returns to the element that opened them>.
- No keyboard traps: <the user can tab in and out of every component>.
- Test: <e.g. tab through the page from the top and record each stop>.

## Screen reader

- Screen reader tested: <e.g. NVDA / VoiceOver> — version: <n>.
- Landmarks: <header, nav, main, footer — each present and named once>.
- Headings: <a single h1, then h2/h3 in order — no skipped levels>.
- Images: <every image has alt text, or `alt=""` when decorative>.
- Forms: <every input has a label, and errors are announced, not just coloured>.
- Live regions: <status updates, e.g. "saved" or "3 results", are announced via `<aria-live>`.
- Test: <e.g. complete the page's main task using only the screen reader>.

## Contrast and visibility

- Text contrast: <at least 4.5:1 for normal text, 3:1 for large text>.
- Non-text contrast: <at least 3:1 for icons, borders, and focus indicators>.
- Colour is never the only signal: <errors, status, and required fields also use text or an icon>.
- Text survives: <200% zoom, and text spacing changes — no clipped or overlapping text>.
- Reduced motion: <animations are disabled or reduced when the user asks for it>.

## Automated checks

- Checks run: <e.g. axe-core on the page in CI> — zero <critical / serious> violations allowed.
- Known violations: <list any, with the fix and the date — or "none">.
- Automated checks do not replace the manual keyboard and screen-reader tests above.

## Pass bar

- All keyboard checks pass, all screen-reader checks pass, zero automated violations, contrast verified at <the widths the page supports>.
- Verdict: <pass / fail> — owner: <name>, review date: <date>.
