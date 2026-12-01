---
name: component-library
description: Build and maintain the shared component library — which components live in it, versioning, docs with usage examples, and a deprecation rule — so every page imports from it; use it when a project needs one shared source of components instead of copies per page.
invoked-by: model
cost: high
---

## Purpose

A component built for one page gets copied to the next page, then the next, and within a month the product has four buttons that look almost the same and behave slightly differently. A fix to one never reaches the others, and a new page author cannot tell which copy is the right one. This skill builds and maintains the shared component library: one place where the project's components live, with a clear rule for which components belong in it, versioning so a change does not break every page at once, documentation with usage examples, and a deprecation rule so old components leave cleanly instead of lingering forever.

The library is the only source of shared components. Every page imports from it; no page keeps a private copy of a component the library owns. That rule is what makes a fix land everywhere: change the button in the library, and every page that imports it gets the fix. Without the rule, the library is a suggestion, and suggestions are ignored the moment a deadline arrives.

The neighbours draw the boundary. design-system defines the tokens and the rules — colour, type, spacing, and how components must use them — and the library is built to follow those rules; it does not define them. build-component is the other edge: it builds one reusable component — clear props, one job, tests, and a usage note — and the library is where that component lives once it is built. build-component makes one piece; component-library owns the collection, its versioning, its docs, and its deprecation rule.

One library, grown one component at a time. A library declared complete on day one is a guess; a library that grows as pages need components is a record of what the product actually uses.

## Inputs

- The project's design system, so every component follows the tokens and rules.
- The existing pages and their components, so the library is drawn from what is already built.
- The spec: which components the product needs, and which patterns repeat across pages.
- The framework's conventions: where shared components live, and how pages import them.
- The versioning approach the project uses, or the decision to set one in this run.
- The review step that judges a component before it enters the library.

## Steps

1. Audit the pages: list every component in use, count how many near-copies each one has, and name the copy that should become the library's version.
2. Decide which components live in the library: a component belongs there when two or more pages use it, or when the spec says two pages will. A component used by one page stays on that page.
3. Set the library's home: one folder every page imports from, with one public entry point, so a page never imports a component by a deep private path.
4. Move the first components in, one at a time, starting with the most copied: button, input, card, table. Each move keeps the component's behaviour identical — a move is not a redesign.
5. Give each component clear props, one job, and every state it can be in: empty, loading, error, disabled. A component that only works with the exact content in the mock is not finished.
6. Write tests for each component: it renders, its states show, and it is usable by keyboard. A component enters the library with its tests, never without them.
7. Document each component with usage examples: the common case, the edge cases, and what not to do. A component without a usage example will be used wrong.
8. Set the versioning rule: a version number for the library, what counts as a breaking change, and how a breaking change is announced and migrated.
9. Set the deprecation rule: how an old component is marked, how long it stays, and what replaces it — so an old component leaves cleanly instead of lingering in half the pages.
10. Hand the library to code-review with the component list, the versioning rule, and the deprecation rule. Do not add the next component until the verdict is in.

## Outputs

- A shared library in one place, with a public entry point every page imports from.
- A component list: which components live in it, and the rule for what belongs there.
- Tests for every library component, covering its states and keyboard use.
- Documentation with usage examples for every component, including what not to do.
- A versioning rule and a deprecation rule, both written down.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Copying a component per page is faster | Faster once, then four copies to fix, and the fix never reaches all of them |
| A component can enter the library without tests | An untested shared component breaks every page that imports it, all at once |
| Documentation can be added later | Later means the component is used wrong in the meantime, and the wrong use becomes the pattern |
| Versioning is overkill for a small library | The first breaking change without a version rule breaks pages silently, and nobody knows which version they are on |
| Old components can stay, they do no harm | They do: a new page author picks the old one, and the product keeps two buttons forever |

## Red flags

- A page keeps a private copy of a component the library owns.
- A component is imported by a deep private path instead of the library's entry point.
- A component enters the library with no test, or with a state it cannot show.
- A component is used in only one place and was moved to the library anyway.
- A breaking change ships with no version note and no migration path.
- An old component lingers with no deprecation mark and no replacement named.
- Documentation shows only the happy path, with no edge case and no warning against misuse.

## Golden run

- **Input:** the loans app has three near-identical buttons, two tables, and a card copied per page; the design system defines the tokens they must follow.
- **Expected output:** a shared library with button, table, and card, tests and docs for each, a versioning rule, a deprecation rule, and every page importing from the library.
- **Pass criteria:** no page keeps a private copy, every component has tests and a usage example, and a breaking change has a written migration path.
- **Cost:** high — a library, its first components, tests, docs, versioning, and deprecation.
- **Context:** ~1876 tokens to load the full skill; ~65 tokens descriptions-first.

## Done means

- [ ] The library lives in one place, with one public entry point every page imports from.
- [ ] The component list is written, with the rule for what belongs in the library.
- [ ] No page keeps a private copy of a component the library owns.
- [ ] Every library component has clear props, one job, and every state it can be in.
- [ ] Every library component has tests covering its states and keyboard use.
- [ ] Every library component has documentation with usage examples, including what not to do.
- [ ] A versioning rule is written, with what counts as breaking and how it is migrated.
- [ ] A deprecation rule is written, with how an old component is marked and replaced.
- [ ] A move into the library kept the component's behaviour identical.
- [ ] The library was handed to code-review and the next component waited for the verdict.
