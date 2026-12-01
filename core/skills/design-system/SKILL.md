---
name: design-system
description: Define the project's design system — tokens for colour, type, spacing, and radius, component rules, usage documentation, and versioning — the source of truth every page follows; use it when a project needs one shared visual language before its pages diverge.
invoked-by: model
cost: high
---

## Purpose

A product without a design system is a collection of pages that happen to share a name. One page's primary button is blue, another's is green; spacing is guessed per screen; a heading looks different on every route. Each page is built correctly on its own, and together they look like five products. This skill defines the design system: the tokens for colour, type, spacing, and radius, the rules for how components use them, the documentation that shows correct usage, and the versioning that lets the system change without breaking every page at once.

The system is the source of truth every page follows. Once it exists, a page does not invent a colour or a spacing value; it reads a token. A change to a token — a new brand colour, a larger base type size — lands everywhere at once, because every page reads the same value. That is the whole point: consistency is not enforced by memory, it is enforced by the fact that there is only one place the value lives.

The neighbours draw the boundary of this skill. component-library builds and maintains the shared library of components — the actual code, its versioning, its docs with usage examples, and its deprecation rule. design-system defines the tokens and the rules those components must follow; it does not build the components themselves. And theme-setup sets up the project's theme: the theme tokens alone, light theme as the base, every page reading the tokens. design-system is the whole system — tokens, component rules, documentation, and versioning — of which the theme is one part.

## Inputs

- The approved visual direction: brand colours, typefaces, and the look the product must have.
- The existing pages and components, so the system is drawn from what is already built, not invented beside it.
- The spec: which screens the product needs, and which patterns repeat across them.
- The project's stack and styling approach, so tokens are defined in the form the code can read.
- The accessibility bar the project has set, so tokens are checked for contrast from the start.
- The team that will use the system, and how changes to it are approved.

## Steps

1. Audit what exists: list every colour, type size, spacing value, and radius in use across the pages, and count how many near-duplicates each one has.
2. Define the colour tokens: the palette, the semantic roles such as primary, danger, and success, and the text and background pairs. Check every pair for contrast before it enters the system.
3. Define the type tokens: the scale of sizes, weights, and line heights, and which size is used for headings, body, and captions. Cap the weight at semibold, never heavier, unless the brand demands otherwise.
4. Define the spacing and radius tokens: a single spacing scale every layout uses, and the radii for cards, inputs, and buttons.
5. Define the motion tokens: durations and easing for transitions, and the rule for when motion is used at all.
6. Write the component rules: which components exist, what props they take, what states they have, and what a page must never build by hand instead of using a component.
7. Document the system with usage examples: correct and incorrect use side by side, so a new page author can copy the right pattern without guessing.
8. Set the versioning rule: a version number for the system, what counts as a breaking change, and how a breaking change is announced and migrated.
9. Apply the tokens to one real page first — the loans dashboard is a good proving ground — and fix what the tokens get wrong before rolling them out to the rest of the app.
10. Hand the system to code-review with the token list, the component rules, and the versioning rule. Do not build new pages on the system until the review verdict is in.

## Outputs

- A token set: colour, type, spacing, radius, and motion, defined in one place and read by the code.
- Component rules: which components exist, their props and states, and what pages must not hand-build.
- Usage documentation with correct and incorrect examples for every token group.
- A versioning rule for the system, with what counts as breaking and how it is migrated.
- One real page — the loans dashboard — rebuilt on the tokens as proof the system works.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Each page can pick its own colours, they are close enough | Close enough is how five products appear under one name; only shared tokens keep pages consistent |
| Tokens can be added later, once pages exist | Later means every page is rebuilt to adopt them, and the ones missed keep their own values |
| Documentation is extra, the tokens speak for themselves | Tokens without usage examples are guessed at, and guessed usage drifts the same way hand-picked colours did |
| Versioning is overkill for a small system | The first breaking change without a version rule breaks pages silently, and nobody knows which version they are on |
| Contrast can be checked later | A token that fails contrast poisons every page that reads it; checking it at definition is the only cheap moment |

## Red flags

- A page uses a colour, spacing, or type size that is not a token.
- Two near-duplicate tokens exist for the same job, and pages use both.
- A component is hand-built on a page where a system component fits.
- A token pair fails contrast, or was never measured.
- A token changes and pages break with no version note and no migration path.
- Usage documentation shows only the correct pattern, with no incorrect example to warn against.
- A new token is added without a rule for when it should and should not be used.

## Golden run

- **Input:** the loans app has three pages with three button colours, four spacing values, and two heading sizes; the approved visual direction is a deep navy and emerald palette.
- **Expected output:** a token set for colour, type, spacing, radius, and motion, component rules, usage documentation with examples, a versioning rule, and the loans dashboard rebuilt on the tokens.
- **Pass criteria:** the dashboard reads only tokens, every colour pair meets the contrast bar, no hand-built component duplicates a system one, and the versioning rule is written down.
- **Cost:** high — a full token set, rules, docs, versioning, and one page rebuilt as proof.
- **Context:** ~1888 tokens to load the full skill; ~64 tokens descriptions-first.

## Done means

- [ ] Colour, type, spacing, radius, and motion tokens are defined in one place.
- [ ] Every colour pair in the system meets the project's contrast bar.
- [ ] No page uses a colour, spacing, or type size that is not a token.
- [ ] Component rules state which components exist, their props and states, and what pages must not hand-build.
- [ ] Usage documentation shows correct and incorrect examples for every token group.
- [ ] A versioning rule is written, with what counts as breaking and how it is migrated.
- [ ] One real page was rebuilt on the tokens and proves the system works.
- [ ] Type weight never exceeds semibold unless the brand demands otherwise.
- [ ] The system was handed to code-review and no new page was built on it before the verdict.
- [ ] A change to a token lands on every page that reads it, with no page left behind.
