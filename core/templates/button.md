<!--
When to use: when the build-component skill builds a single button variant — one label, one purpose, one visual weight — and its states must be pinned down before code.
When not to use: for a link that navigates (use a link component instead); for a group of related actions (use a button group or a toolbar spec); for a form submit button whose behaviour belongs in the form spec.
-->

# Button spec: <Variant name>

One button variant — <e.g. primary / secondary / danger / ghost> — used for <the one action it performs, e.g. saving a record>. One button does one job; if the label changes meaning by context, it is two variants, not one.

## Identity

- Label: `<exact label text, e.g. Save changes>`
- Variant: `<primary | secondary | danger | ghost | icon-only>`
- Size: `<small | medium | large>` — height `<e.g. 40px>`, horizontal padding `<e.g. 16px>`
- Icon: `<none | leading icon name | trailing icon name>` — icon is decorative, the label carries the meaning

## States

- Default: `<background, text colour, border — from the design tokens, never a one-off hex>`
- Hover: `<what changes — background darkens, underline appears, and by how much>`
- Focus: `<visible focus ring — colour, width, offset; must be visible on every background it sits on>`
- Active / pressed: `<what changes while the pointer is down>`
- Disabled: `<opacity / colour, cursor: not-allowed; a disabled button never fires, and never shows a tooltip as a substitute for an enabled explanation>`
- Loading: `<spinner replaces the icon, label stays, button is disabled; maximum wait before the caller shows a timeout message: <e.g. 10s>>`

## Behaviour

- Click: `<exactly what happens — the one action, and what the caller does next>`
- Double-click: `<ignored — the action is idempotent, or the button disables itself after the first click>`
- Keyboard: `<Enter and Space both activate it; Tab reaches it in document order>`
- Type: `<button | submit>` — `submit` only inside a form, `button` everywhere else

## Accessibility

- Accessible name: `<the label itself; icon-only buttons get an aria-label, e.g. "Close dialog">`
- Contrast: `<label text meets 4.5:1 against the button background in every state>`
- Touch target: `<at least 44×44px on touch devices, even for the small size>`
- Screen reader: `<loading state announces "Loading" or "Saving"; disabled state is announced, not hidden>`

## Done means

- [ ] All six states render and are visually distinct.
- [ ] Keyboard-only use works, with a visible focus ring.
- [ ] The label is short, verb-first, and says what happens next.
- [ ] No second meaning has been smuggled into this variant.
