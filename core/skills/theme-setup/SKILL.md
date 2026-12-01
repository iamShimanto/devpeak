---
name: theme-setup
description: Set up the project's theme — design tokens for colour, type, and spacing, with the light theme as the base — so every page reads the tokens and nothing hard-codes a colour; use it when a project starts and needs one theme before its first pages are built.
invoked-by: model
cost: medium
---

## Purpose

Every page in a product should look like it belongs to the same product, and the cheapest way to guarantee that is to decide the theme once, at the start, and make every page read it. This skill sets up the project's theme: design tokens for colour, type, and spacing, with the light theme as the base, wired so every page reads the tokens and nothing hard-codes a colour. A colour change after this run is a token change in one place, not a hunt through every page.

The theme is the project's visual foundation, not a coat of paint added at the end. If the first pages are built before the theme exists, each one invents its own colours and spacing, and the theme then has to fight every page it meets. Done first, the theme is what the first page is built on, and every page after it inherits the same look for free.

The neighbours mark what this skill is and is not. dark-mode is the light and dark switch: it adds the dark theme, the toggle, and the persistence, on top of the theme this skill sets up. theme-setup defines the tokens and the light base; it does not add the switch. design-system is the whole system — tokens, component rules, documentation, and versioning — of which the theme is one part; theme-setup sets up the theme alone and leaves the component rules and versioning to design-system. mobile-theming is the same job on the other platform: it builds the app's theme once — tokens for colour, type, and spacing, with dark mode — inside a native app. theme-setup is the web theme; mobile-theming is the native one, and neither proves anything about the other.

One theme, one run, then the pages follow. A theme revisited every week is not a theme; it is a preference, and pages built under it will never agree.

## Inputs

- The approved visual direction: brand colours, typefaces, and the look the product must have.
- The design tokens the project will use, or the decision to define them in this run.
- The project's stack and styling approach, so tokens are defined in the form the code can read.
- The accessibility bar the project has set, so every colour pair is checked for contrast from the start.
- The existing pages, if any, so the theme is fitted to what is already built rather than imposed beside it.
- The review step that will judge the theme before pages are built on it.

## Steps

1. Define the colour tokens: the palette and the semantic roles — background, surface, text, primary, danger, success — each as a token, never as a raw value in a page.
2. Define the type tokens: the scale of sizes, weights, and line heights, with the weight capped at semibold unless the brand demands otherwise.
3. Define the spacing tokens: a single scale every layout uses, so spacing is chosen, not guessed.
4. Set the light theme as the base: every token has its light value, and the light theme is the default every page renders in.
5. Wire the tokens into the project: one definition the code reads, applied at the root so every page inherits it, with no page importing a colour on its own.
6. Check every colour pair for contrast — text on background, text on surface, primary on background — and fix any pair that fails before it reaches a page.
7. Apply the theme to one real page — the loans dashboard is a good proving ground — and read the result: does it look like the approved direction, and does anything still carry a hard-coded colour?
8. Remove every hard-coded colour from that page, replacing each with the token it should have been. A value left hard-coded is a page the theme does not own.
9. Check the page at the project's breakpoints and in a real render: spacing holds, type scales cleanly, and the theme survives a reload.
10. Run the project's lint and type checks, and hand the theme to code-review with the token list and the contrast results. Do not build new pages on the theme until the verdict is in.

## Outputs

- A token set for colour, type, and spacing, defined in one place and read by the code.
- A light theme as the base, wired at the root so every page inherits it.
- Contrast results for every colour pair in the theme.
- One real page — the loans dashboard — themed through tokens, with no hard-coded colour left.
- A handoff to code-review with the token list and the contrast results.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Pages can pick colours now, the theme can come later | Later means every page is rebuilt to adopt it, and the ones missed keep their own colours |
| One hard-coded colour is harmless | One is how a second colour system starts; the next page copies the hard-coded value, not the token |
| Contrast can be checked once pages exist | A token that fails contrast poisons every page that reads it; checking at definition is the only cheap moment |
| The light theme is the default, so it needs no definition | A default nobody wrote down is guessed at differently on every page, which is how themes drift |
| Spacing can be guessed per page | Guessed spacing is how two pages with the same layout end up with different gaps |

## Red flags

- A page uses a colour, type size, or spacing value that is not a token.
- A token has no light value, or the light theme is not the default.
- A colour pair in the theme fails contrast, or was never measured.
- Tokens are defined in two places and pages read both.
- A hard-coded colour survives on a page the theme supposedly owns.
- The theme is not applied at the root, so a page can render without it.
- A new token is added with no rule for when it should and should not be used.

## Golden run

- **Input:** the loans app starting out — no theme yet — with an approved deep navy and emerald direction and the loans dashboard as the proving page.
- **Expected output:** colour, type, and spacing tokens, a light theme as the base wired at the root, contrast results, and the loans dashboard themed with no hard-coded colour.
- **Pass criteria:** every colour on the dashboard comes from a token, every pair meets the contrast bar, the light theme is the default, and lint and type checks pass.
- **Cost:** medium — a token set, root wiring, contrast checks, and one page as proof.
- **Context:** ~1823 tokens to load the full skill; ~63 tokens descriptions-first.

## Done means

- [ ] Colour, type, and spacing tokens are defined in one place and read by the code.
- [ ] The light theme is the base and the default every page renders in.
- [ ] Tokens are wired at the root, so every page inherits them.
- [ ] Every colour pair in the theme meets the project's contrast bar.
- [ ] No page uses a colour, type size, or spacing value that is not a token.
- [ ] One real page was themed through tokens and proves the theme works.
- [ ] No hard-coded colour remains on the themed page.
- [ ] The page holds at every breakpoint and survives a reload.
- [ ] Lint and type checks pass on the new files.
- [ ] The theme was handed to code-review and no new page was built on it before the verdict.
