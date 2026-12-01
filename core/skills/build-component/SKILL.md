---
name: build-component
description: Build one reusable React/Next.js component — clear props, one job, tests, and a usage note; use it when a page or the component plan calls for a new shared piece.
invoked-by: model
cost: low
---

## Purpose

A component is the smallest unit the product is built from, so a sloppy one gets copied everywhere and a solid one quietly saves every page that uses it. This skill builds one component per run: a clear set of props, one job, every state it can be in, a test that proves it, and a short note showing how a page uses it. The component must work the first time it is dropped into a page — at every screen width, with a keyboard, and with content that is longer, shorter, or missing than the designer expected.

One component per run, like one module per run. A component that tries to be two things ends up doing neither well, and the review cannot tell which behaviour it is checking. If the plan describes two components, run this skill twice.

A component that only works with the exact content in the mock is not finished. Real data is messy: labels wrap, lists are empty, images fail, and names are longer than anyone planned for. This skill treats those cases as part of the component, not as edge cases to discover in production.

## Inputs

- The component brief: what it shows or does, its props, and where it will be used.
- The project's existing components and styling conventions, so the new piece looks like it belongs.
- The data or content the component receives, including what it looks like when it is missing or unusually long.
- The component template from core/templates/component.md, as the scaffold for the new files.

## Steps

1. Read the brief and write down the component's one job in a sentence. If you cannot, the brief is for two components — split it before you start.
2. List the props: what the component receives, which are required, and what sensible defaults the optional ones have. Props are the whole interface — no hidden behaviour, no global state the caller cannot see.
3. Decide which states the component has: the normal state, loading, empty, error, and disabled, where each applies. Sketch what each one looks like before writing code.
4. Scaffold from the component template: the component file, its test file, and a usage note. Use the framework's built-in image component for any image and the built-in link component for any navigation.
5. Build the component as a Server Component by default. Reach for a client component only if it genuinely needs interactivity, browser APIs, or local state — and say why in the usage note.
6. Style it with the project's existing system. Do not invent a new colour, spacing, or font size inside the component; if the design needs one, that is a decision for the frontend lead.
7. Handle the awkward content: long text that wraps or truncates gracefully, empty lists, missing images with meaningful alternative text (empty alternative text for decorative images), and every interactive element reachable by keyboard with visible focus.
8. Write the test with the component, not after it: render with typical props, with empty or missing content, and with each state the component has. If the test is hard to write, the props are probably wrong.
9. Render the component at mobile, tablet, and desktop widths and use it by keyboard alone. Fix what breaks; do not hand a component to review with a known broken width or an unreachable control.
10. Run the project's lint and type checks on the new files, fix what they flag, and hand the component to code-review with the usage note and a list of what you checked. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.

## Outputs

- One complete component: the component file, its test, and a usage note.
- Props documented by the code itself — clear names, required versus optional, and defaults that make sense.
- Passing lint and type checks on the new files.
- A handoff to code-review, with the widths and keyboard path checked.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| It is only used on one page, so it does not need props. | A component with no props is a copy of the page's data baked in — the next page that needs it will copy the whole file instead of reusing it. |
| I will add the empty and error states later. | Later never comes, and the first empty list in production renders a broken layout instead of a message. |
| The test can wait until the component settles. | If the test is hard to write now, the props are wrong now. Waiting hides the design flaw until it is expensive to fix. |
| Styling it inline is faster than using the system. | One inline value becomes ten divergent values across the product, and the design system stops meaning anything. |
| Keyboard use is an edge case. | Keyboard users are not an edge case — and a component nobody can tab to is a component that fails its own users. |

## Red flags

- The component takes more than a handful of props, or one prop called `data` that hides everything inside it.
- The component reads global state or fetches its own data instead of receiving props.
- There is a comment explaining what the component does, because the code cannot say it alone.
- The empty, loading, or error state was never rendered — only written.
- A new colour, spacing, or font size appears that exists nowhere else in the project.
- The test only renders the happy path with perfect mock data.
- The component was only ever checked at desktop width.

## Golden run

- **Brief:** a `StatusBadge` component for a list page, taking a status of `active`, `paused`, or `archived`, rendering a labelled badge with a distinct colour per status, and handling an unknown status by rendering a neutral badge instead of crashing.
- **Expected output shape:** one component file, one test file covering all three statuses plus the unknown-status case, and a usage note with an import example and the prop list.
- **Pass criteria:** all four tests pass; the badge renders at 360px, 768px, and 1280px without overflow; the badge text is readable by a screen reader; lint and type checks pass.
- **Cost:** low — one small component, one run.
- **Context:** ~1845 tokens to load the full skill; ~40 tokens descriptions-first.

## Done means

- [ ] The component does exactly one job, stated in one sentence.
- [ ] Props are clear, minimal, and documented by the code — no hidden behaviour.
- [ ] Loading, empty, error, and disabled states exist where they apply, and have been seen working.
- [ ] The component renders at mobile, tablet, and desktop widths without overflow or clipping.
- [ ] Every interactive element is keyboard-reachable with visible focus.
- [ ] Images use the framework's built-in image component with meaningful alternative text.
- [ ] Long, short, and missing content all render gracefully.
- [ ] Tests cover the typical case, the empty or missing case, and every state.
- [ ] Lint and type checks pass, and the component has been handed to code-review with its usage note.
- [ ] No new style value was invented inside the component.
