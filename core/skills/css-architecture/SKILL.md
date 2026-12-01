---
name: css-architecture
description: Decide how one project's CSS is organised — the naming convention, the layers, the Tailwind-versus-modules decision, where global styles live, and what is never inlined; use it when a project needs its CSS organised before the styles grow.
invoked-by: model
cost: medium
---

## Purpose

CSS does not fail all at once. It fails one override at a time, until nobody can change a colour without breaking a page they never touched, and every new style is written with `!important` because nothing else wins. This skill decides how one project's CSS is organised in a single run: the naming convention, the layers, the decision between Tailwind and CSS modules, where global styles live, and what is never inlined. It is the organisation, not the tokens.

The distinction matters: design-system owns the tokens — the colours, spacing, and type scale — and theme-setup owns the theme values those tokens carry. This skill is css-architecture, and it decides where the rules that use those tokens live, how they are named, and how they override each other. Tokens say what a colour is; this skill says where the rule that applies it belongs, and what beats what when two rules disagree.

The neighbour theme-setup is the closest confusion: it defines the token values, including the light and dark sets. This skill does not set a single token value. It decides the file layout, the naming, the cascade layers, and the framework choice, so that when theme-setup changes a value, the change lands in exactly one place and every component picks it up. If a run is arguing about a hex value, it belongs to theme-setup; if it is arguing about where a rule lives, it belongs here.

Organisation decided late is organisation imposed on a mess. Decide it before the second page, and the tenth page costs no more than the first.

## Inputs

- The approved spec and the project's stack, including whether Tailwind is already in use.
- The project's design-system and theme-setup, so the organisation serves the tokens that exist.
- The existing styles, if any: what is global, what is per-component, and what is inlined.
- The team's conventions, if any, and the framework's built-in styling options.
- The project's lint and type checks, so the organisation can be enforced rather than hoped for.

## Steps

1. Read the existing styles and the spec. Note what is global, what is per-component, what is inlined, and where the same rule is written twice. The audit is the decision's evidence.
2. Decide the framework: Tailwind, CSS modules, or a stated mix, with the reason written down. Do not leave the choice implicit, because an implicit choice is made twice, differently, by the next two developers.
3. Define the layers and their order: global base, tokens, utilities, components, and overrides, using cascade layers where the framework supports them. A layer order written down is a specificity fight that never happens.
4. Define the naming convention: how a class is named, what a component class may and may not do, and how a variant is named. One convention, used everywhere, so a reader can tell where a class lives from its name.
5. Decide where global styles live: exactly one global stylesheet for base, resets, and tokens, and nothing else global. A second global file is a second source of truth.
6. Decide what lives in a component: the styles that belong to one component live with that component, in a module or in its Tailwind classes, and nowhere else. A component's style copied into a page is a component that cannot be reused.
7. Decide what is never inlined: no inline styles for layout, colour, or spacing, except the narrow cases the team names in writing, such as a dynamic value only the runtime knows. An inline style is a rule nobody can find, override, or reuse.
8. Move the existing styles into the new organisation: globals to the global file, component styles to their components, duplicates merged into one rule. Do not leave a parallel old structure beside the new one.
9. Enforce it: add the lint rules or the review checklist that reject a new global file, a new inline style, and a class outside the convention. An organisation without enforcement lasts until the next deadline.
10. Run the project's lint and type checks, verify the app renders unchanged, and hand the decision to code-review with the layer order, the naming convention, and the framework choice written down.

## Outputs

- A written CSS organisation: framework choice, layers and their order, and naming convention.
- One global stylesheet for base, resets, and tokens, and nothing else global.
- Component styles living with their components, with duplicates merged.
- A stated rule for what is never inlined, with its named exceptions.
- Lint or review enforcement for the organisation.
- Passing checks, an unchanged render, and a handoff to code-review.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The framework choice can stay implicit, the team knows | An implicit choice is made twice, differently, by the next two developers, and the codebase ends up with both |
| One more global file is harmless | A second global file is a second source of truth, and the next developer cannot tell which one wins |
| Inline styles are faster for one-off fixes | An inline style is a rule nobody can find, override, or reuse, and the one-off becomes the pattern |
| Layers are overkill, specificity sorts itself out | Specificity sorts itself out by rewarding the most specific rule, which is how `!important` becomes the convention |
| Enforcement can wait until the styles settle | Styles never settle, and an organisation without enforcement lasts until the next deadline |

## Red flags

- Two global stylesheets, or a global rule that belongs to one component.
- The same rule written twice, in two places, with different values.
- An inline style setting layout, colour, or spacing with no written exception.
- A class name that gives no clue where the rule lives or what it does.
- A specificity fight settled with `!important` instead of a layer.
- Tailwind classes and CSS modules used interchangeably with no stated rule.
- A new style that follows none of the conventions and was merged anyway.

## Golden run

- **Input:** the loans app has three global stylesheets, duplicated button rules, and inline colours on the dashboard; the spec asks for one organisation before the next page is built.
- **Expected output:** a written framework choice, layer order, and naming convention, one global stylesheet, component styles moved to their components, inline styles removed, and lint enforcement.
- **Pass criteria:** the app renders unchanged, no duplicate rule remains, no inline layout or colour style remains, and a new style following the convention passes lint.
- **Cost:** medium — one project's styles reorganised, plus a written decision and enforcement.
- **Context:** ~1928 tokens to load the full skill; ~59 tokens descriptions-first.

## Done means

- [ ] The framework choice is written down, with its reason.
- [ ] The layers and their order are written down and used.
- [ ] The naming convention is written down and followed by every new class.
- [ ] Exactly one global stylesheet holds base, resets, and tokens.
- [ ] Component styles live with their components, with duplicates merged.
- [ ] No inline style sets layout, colour, or spacing outside the named exceptions.
- [ ] No rule is duplicated in two places with different values.
- [ ] Lint or review enforcement rejects a new global file and a stray inline style.
- [ ] The app renders unchanged after the move.
- [ ] Lint and type checks pass, and the decision is handed to code-review.
