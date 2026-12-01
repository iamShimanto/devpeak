<!--
When to use: when a page stacks several collapsible sections — FAQs, settings groups, help topics — and the open/close rules and keyboard behaviour must be specified.
When not to use: for tabs that switch views without stacking (use the tabs-panel template); for a single collapsible section (specify it inline); for navigation (use the navigation-bar or sidebar-layout template).
-->

# Accordion spec: <Accordion name>

One accordion for <the content, e.g. the help centre's FAQ list>. Sections stack and expand in place — the user opens what they need and the rest stays out of the way.

## Sections

| Section | Heading | Content |
| ------- | ------- | ------- |
| `<e.g. 1>` | `<e.g. "How do I reset my password?">` | `<e.g. the steps, in order>` |
| `<e.g. 2>` | `<e.g. "Where is my invoice?">` | `<e.g. where to find it, with a link>` |
| `<e.g. 3>` | `<e.g. "How do I cancel?">` | `<e.g. the cancellation steps and what happens next>` |

- Section rule: `<at most <e.g. 8> sections; headings are questions or short noun phrases, never sentences>`
- Content length: `<each section's content is short — under <e.g. 150> words; long content becomes a page, not a section>`

## Open / close rules

- Mode: `<single-open — opening one closes the others | multi-open — sections open independently — pick one>`
- Default state: `<all closed | the first section open — pick one>`
- Toggle: `<clicking an open section's heading closes it>`
- Animation: `<height transition over <e.g. 200ms>; skipped when the user prefers reduced motion>`
- URL: `<an open section is reflected in the URL hash, e.g. #<section-id>, so it can be shared | no URL state — pick one>`

## Keyboard / ARIA behaviour

- Trigger: `<each heading is a <button> with aria-expanded and aria-controls>`
- Keyboard: `<Enter and Space toggle the focused section; Tab moves between headings>`
- Arrow keys: `<Up/Down move between headings | not supported — pick one and say so>`
- Panel: `<the panel is a region labelled by its heading; a closed panel is hidden from assistive tech>`
- Focus: `<toggling never moves focus; focus stays on the heading button>`

## Content rules

- Links inside: `<links inside a section open normally; opening a link never closes the section>`
- Forms inside: `<no form fields inside a section — a section that needs input becomes a page>`
- Nested accordions: `<never — one level only>`

## Accessibility

- Heading level: `<the accordion headings are at the right level for the page — usually <h2> or <h3>>`
- Contrast: `<heading text meets 4.5:1; the expand icon is decorative>`
- Screen reader: `<the expanded state is announced via aria-expanded>`

## Done means

- [ ] Sections, headings, and content are listed.
- [ ] Single-open vs multi-open and the default state are specified.
- [ ] Keyboard and ARIA behaviour follow the accordion pattern.
- [ ] No section is long enough to deserve its own page.
