---
name: loading-states
description: Design and build loading states for one page or feature — skeletons that match the final layout, spinners only where a skeleton cannot fit, progressive loading, no layout shift when data lands; use it when a page or feature loads data the user must wait for.
invoked-by: model
cost: low
---

## Purpose

Waiting is part of every page that loads data, and the user judges the wait by what they see during it. A blank page feels broken, a spinning wheel feels slow, and a page that jumps when the data lands feels careless. This skill designs and builds loading states for one page or feature: skeletons that match the final layout, spinners only where a skeleton cannot fit, progressive loading, and no layout shift when the data lands.

A skeleton is a promise about the shape of what is coming. It shows the same rows, the same columns, the same headings — greyed out — so the user's eye is already where the content will be. When the data lands, it replaces the skeleton in place, and nothing moves. A generic spinner makes no such promise: the user waits, then the page rearranges itself around them.

The distinction from error-states matters: error-states designs what the page shows when loading fails — no connection, server error, empty data, permission denied. This skill designs what the page shows while loading is still in progress and may yet succeed. The two meet at the boundary: a loading state that never resolves becomes an error state, and the handover between them must be visible, not a spinner that spins forever. The distinction from build-page matters too: build-page builds the whole page — its route, data, forms, and states. This skill is one slice of it: the loading states alone, done properly, for one page or feature that already exists or is being built alongside.

## Inputs

- The page or feature, and the spec section describing what it shows while loading.
- The data it loads, and which parts arrive fast, slow, or independently.
- The project's design system: skeleton styles, spinner use, and motion conventions.
- The project's tests and code-review step, so the states are proven before they merge.

## Steps

1. Read the spec for the page. List every part that loads data, and how long each may take. If a part has no loading design in the spec, stop and raise it; do not invent one silently.
2. Draw a skeleton for each loading part that matches the final layout: the same number of rows, the same column widths, the same headings. Measure the skeleton against the loaded page — if the two do not line up, the skeleton is wrong.
3. Use a spinner only where a skeleton cannot fit: a small inline action, a button, a control whose result has no layout to preview. A spinner on a whole page is a skeleton that was never drawn.
4. Load progressively: show the parts that are ready, and keep skeletons only on the parts still loading. A fast header must not wait behind a slow list, and a slow list must not hold the whole page hostage.
5. Reserve the space the data will occupy. Set the skeleton's size to the loaded content's size, so the data replaces the skeleton in place and nothing below it moves when it lands.
6. Keep the page interactive where it can be: navigation, filters, and controls that do not need the loading data stay usable. A loading page is not a locked page.
7. Set a threshold for slow loads: below it the skeleton shows at once, above it the page says plainly that loading is taking a while and what the user can do. Never let a skeleton spin with no end in sight.
8. Wire the handover to the error state: when a load fails, the skeleton is replaced by the error state from error-states, not left spinning. Test the handover, not just the skeleton.
9. Write the tests: each skeleton matches its loaded layout, progressive parts appear as they load, no layout shift is measured when data lands, the slow-load message appears past its threshold, and a failed load hands over to the error state.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the change to code-review with the skeleton layouts attached. Do not merge, and do not add the next page's states, until the review verdict is in.

## Outputs

- A skeleton per loading part, matching the final layout row for row.
- Spinners used only where a skeleton cannot fit.
- Progressive loading: ready parts shown, loading parts skeletonised.
- Reserved space, so data landing causes no layout shift.
- A slow-load message past its threshold, and a clean handover to the error state on failure.
- Passing tests for skeleton match, progressive loading, no layout shift, and the error handover.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A spinner on the whole page is fine for now | A spinner makes no promise about what is coming, and the page then jumps when data lands |
| Skeletons are polish, the page works without them | The page works, but every load feels broken and slow, which is how users judge it |
| Everything can load at once, progressive is extra work | One slow part then holds the whole page hostage, including the parts that were ready |
| Layout shift is minor, users barely notice | A page that jumps as data lands makes users click the wrong row — it is a real error, not a cosmetic one |
| A skeleton can spin forever, the data will come | Data sometimes never comes, and a skeleton with no end is a failure the user cannot act on |

## Red flags

- A loading part has no skeleton and no spinner — the page goes blank while loading.
- A skeleton does not match the loaded layout, so the page shifts when data lands.
- A whole page shows one spinner instead of skeletons for its parts.
- A fast part waits behind a slow part instead of loading progressively.
- Content below a loading part jumps when the data arrives.
- A skeleton spins with no slow-load message and no handover to an error state.
- A loading state was added without a test proving it matches the loaded layout.

## Golden run

- **Input:** the loans list page loads the loan table, the filter bar, and the summary counts; the table is slow, the filters and counts are fast, and the spec wants a skeleton table matching the final columns.
- **Expected output:** a skeleton table matching the final columns and row count, fast filters and counts shown at once, the table skeleton replaced in place when data lands, a slow-load message past its threshold, and a handover to the error state if the table load fails.
- **Pass criteria:** every test passes, lint and type checks pass, the skeleton and the loaded table line up with no measured layout shift, filters stay usable while the table loads, and a failed table load shows the error state.
- **Cost:** low — one page's loading states, skeletons, and tests, one review handoff.
- **Context:** ~1934 tokens to load the full skill; ~64 tokens descriptions-first.

## Done means

- [ ] Every loading part has a skeleton or, where one cannot fit, a spinner.
- [ ] Each skeleton matches its loaded layout row for row and column for column.
- [ ] Ready parts show while slow parts load; no part holds the whole page hostage.
- [ ] Space is reserved, so data landing causes no layout shift.
- [ ] Controls that do not need the loading data stay usable during loading.
- [ ] A slow-load message appears past its threshold.
- [ ] A failed load hands over to the error state instead of spinning forever.
- [ ] Tests prove skeleton match, progressive loading, no layout shift, and the error handover, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The change has been handed to code-review with the skeleton layouts attached.
