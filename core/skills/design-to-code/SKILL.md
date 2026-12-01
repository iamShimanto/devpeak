---
name: design-to-code
description: Translate one approved design into working code — map every screen element to existing components, flag what has no component, match spacing, type, and colour exactly; use it when an approved design is ready to be built.
invoked-by: model
cost: medium
---

## Purpose

An approved design is a promise about what the user will see, and the build is where that promise is usually broken a little at a time: a spacing value guessed instead of measured, a heading one size off, a button rebuilt by hand because the library one was almost right. None of these is a bug on its own, and together they are a page that does not match the design it was approved against. This skill translates one approved design into working code, element by element, so the built page matches the design exactly — and so everything that cannot be matched is flagged instead of silently improvised.

The work is a mapping, not a fresh design. Every screen element is matched to an existing component from the library or the design system; what has no component is listed as a gap and handed to review, not invented on the spot. Spacing, type, and colour are read from the design's tokens, never guessed from a screenshot. When the design and the system disagree — the design uses a spacing the tokens do not have — the disagreement is written down and decided, not resolved quietly by the builder.

The neighbours set the edges. build-page builds one page from the spec — App Router, Server Components first, loading and error states — and it is the skill that does the building once the mapping is settled. design-to-code is the translation step before it: it decides what each designed element becomes in code. build-component is the other edge: when the mapping finds an element with no component, that component is built by build-component, one component per run, and design-to-code waits for it rather than building a one-off in the page.

One design, one screen at a time. A design with several screens is translated screen by screen, each handed to review, so a mismatch on one screen does not hide behind the others.

## Inputs

- The approved design: Figma or its equivalent, with tokens, spacing, type, and colour readable — not a flat image.
- The project's component library and design system, so each element can be mapped to something that exists.
- The spec for the screen: what it shows, what the user can do, and the data behind it.
- The data the screen needs, and which module provides it.
- The framework's built-ins: App Router, Server Components, the image and link components.
- The review step that will judge the built screen against the design.

## Steps

1. Read the whole screen in the design first: every section, every element, every state — empty, loading, error — before writing any code.
2. Map every element to an existing component: name the component, its props, and its variant for each element. Write the mapping down as a list.
3. Flag what has no component: each unmapped element goes on a gap list with what it needs, and the list goes to review. Do not build a one-off copy in the page.
4. Read spacing, type, and colour from the design's tokens, and check each one exists in the project's design system. A token the design uses that the system lacks is a gap, not a value to hard-code.
5. Scaffold the page from the project's page structure — route folder, page file, loading and error states — with Server Components first and client components only where interactivity requires them.
6. Build the layout with the mapped components, in the order they appear in the design. Add no new component in this step; a gap found while building goes back on the gap list.
7. Use the framework's built-in image component for every image and the built-in link component for every in-app link, with meaningful alternative text on every image.
8. Match the design exactly: check spacing, type sizes, colours, and alignment against the design, element by element, at the project's breakpoints. Fix what differs; do not leave a near match.
9. Run the project's lint and type checks, then compare the rendered page with the design side by side and record the remaining diff list — what still differs, and why.
10. Hand the page and the diff list to code-review, with the mapping and the gap list attached. Do not start the next screen until the verdict is in.

## Outputs

- A mapping of every screen element to an existing component, with props and variants.
- A gap list: elements with no component, and tokens the design uses that the system lacks.
- One built page matching the design, with loading and error states.
- A diff list from the side-by-side comparison: what still differs, and why.
- Passing lint and type checks, and a handoff to code-review.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A spacing value can be eyeballed from the design | Eyeballed spacing drifts a little on every screen, and the drift is what makes the page look wrong |
| A missing component can be built inline in the page | An inline copy is a second component with no tests and no owner; the next page copies it again |
| The design is a guide, close is good enough | Close is how an approved design becomes a page nobody approved; the diff list exists to catch exactly that |
| Comparing side by side takes too long | The comparison is the only check that finds the one-size-off heading; skipping it ships the difference |
| A token the system lacks can be hard-coded just this once | Once is how a second colour system starts, and every page after it reads the hard-coded value instead of the token |

## Red flags

- An element was built by hand where a library component fits.
- A spacing, type, or colour value was guessed or hard-coded instead of read from a token.
- A gap was filled silently instead of being listed and handed to review.
- The page has no loading or error state, or they were never seen working.
- Images or in-app links use raw tags instead of the built-in components.
- The rendered page was never compared side by side with the design.
- A diff is known and left in the page with no note saying why.

## Golden run

- **Input:** an approved Figma design for the loans dashboard — header, filter bar, loans table, status badges, and a details dialog — plus the component library and design tokens.
- **Expected output:** a full element-to-component mapping, a gap list, one built dashboard page matching the design, a diff list from the side-by-side check, and a review handoff.
- **Pass criteria:** every element maps to a component or is on the gap list, spacing, type, and colour match the design, and the diff list is empty or explained.
- **Cost:** medium — one screen, its mapping, its build, and its comparison.
- **Context:** ~1925 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Every screen element is mapped to an existing component, with props and variants.
- [ ] Every unmapped element is on the gap list, and the list went to review.
- [ ] Spacing, type, and colour were read from tokens, never guessed or hard-coded.
- [ ] The page is built with Server Components first and client components only where needed.
- [ ] Images and links use the framework's built-in components, with meaningful alternative text.
- [ ] Loading and error states exist and have been seen working.
- [ ] The rendered page was compared side by side with the design at every breakpoint.
- [ ] The diff list is empty, or every remaining diff is explained.
- [ ] Lint and type checks pass on the new files.
- [ ] The page, mapping, gap list, and diff list were handed to code-review before the next screen.
