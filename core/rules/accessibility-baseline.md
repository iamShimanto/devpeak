# Accessibility baseline

Accessibility is not a feature to add at the end. It is how the site is built: if a person cannot use it with a keyboard, a screen reader, or low vision, the site is broken for them.

## Semantic HTML

- Use semantic HTML: headings for headings, buttons for actions, links for navigation, lists for lists. Do not build a button out of a div.
- Why: a screen reader understands a real button and announces it. A div with a click handler is silent, and the person using the reader never knows it is there.
- Headings follow a real order — one top-level heading, then subheadings in order. Skipped levels confuse the outline a screen reader builds.

## Labels and keyboard access

- Every input has a label, visible or programmatically attached, that says what the input is for. Placeholder text is not a label.
- Why: a placeholder disappears the moment the person starts typing, and a screen reader may never read it at all. The label is what makes the field usable.
- Everything clickable is reachable and usable by keyboard alone: tab to it, activate it, see where the focus is.
- Why: a large number of users navigate without a mouse. A feature that needs a mouse is a feature they cannot use.

## Contrast and afterthoughts

- Text meets contrast requirements against its background, in both light and dark themes. Decorative text is the only exception.
- Why: low contrast is invisible to the person who designed it and unreadable to the person with low vision. The ratio is the check, not the designer's eyes.
- Accessibility is checked during the build, not after it. Test with a keyboard and a screen reader before calling the work done, not in a final sweep that nobody has time for.
- Why: accessibility added as an afterthought is always partial. A fix found early costs minutes; the same fix found late costs a rebuild.
