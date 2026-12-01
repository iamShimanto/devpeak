---
name: nextjs-app-router
description: Build one App Router route or page group the right way — route, layout, loading and error states, Server Component data fetching, metadata, and the caching and revalidation choice, with a test; use it when the spec calls for a new route or a group of related pages in Next.js.
invoked-by: model
cost: medium
---

## Purpose

A route is more than a page file. It is a folder with a layout, a loading state, an error state, a metadata decision, and a caching decision — and if any of those is missing, the route is half built. This skill builds exactly one route or one page group per run: the route folder, its page, its states, its metadata, and its caching choice, with a test that proves the route behaves. If the spec lists three routes, run it three times.

Where this skill overlaps with the build-page skill, it does not repeat it: build-page owns the page itself — its components, its forms, its accessibility walk — and this skill owns the route around the page. Use build-page for the page content, and this skill for the route structure, the metadata, and the caching and revalidation decision. One run may call on both, but each owns its own part.

## Inputs

- The approved spec section for this route or page group: its purpose, the data it shows, and the actions it offers.
- The data the route needs, and which module or service provides it.
- The project's existing routes, layouts, and conventions, so the new route fits the structure instead of inventing its own.
- The project's caching decisions so far, so this route's choice stays consistent with the rest of the app.
- The build-page skill, for the page content inside the route.

## Steps

1. Read the spec section for the route. Note what it shows, what the user can do on it, what data it needs, and what happens when the data fails to load. If the route's purpose or its data source is unclear, stop and raise it — do not invent a route shape.
2. Decide the route structure: the folder, whether it belongs in a route group, which layout it shares, and whether it needs its own layout. Put shared UI in the shared layout, not copied into every page in the group.
3. Decide the caching and revalidation choice for the route, in writing, before building: static, dynamic, or revalidated — and why, and what revalidates it. Record the decision in the route's notes so a later reader can tell why it is the way it is.
4. Scaffold the route: the route folder, the page file, a loading state, and an error state. Do not skip the loading and error files to save time — a route without them shows a blank screen exactly when the user most needs information.
5. Fetch the data in a Server Component through the service layer, never by querying the database from the page and never by calling the project's own API route from its own page. Fetch independent data in parallel, and put a suspense boundary around the slow parts so the page streams instead of waiting for everything.
6. Set the metadata for the route with the Metadata API: title, description, and anything the route needs for sharing. Every route gets its own metadata; a route that inherits the site default by accident is unfinished.
7. Build the page content with the build-page skill: components, forms, and the accessibility walk. This skill does not repeat that work — it checks that the page the build-page run produced fits the route structure and states decided above.
8. Write the test for the route, following the nextjs-testing skill: the success case, the empty case, the loading and error states seen working, and the metadata and caching behaviour where it can be asserted. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Check the route renders, its loading state shows, and its error state shows when the data fails.
10. Hand the route to code-review with the spec section, the caching decision, and the test results attached. Do not merge, and do not start the next route, until the review verdict is in.

## Outputs

- One complete route or page group: route folder, layout, page, loading state, and error state.
- A written caching and revalidation decision for the route, with the reason and what revalidates it.
- Metadata for the route through the Metadata API.
- A test covering the route's states, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The loading and error files can be added later | Later rarely comes, and a route without them shows a blank screen when the data is slow or fails |
| The caching choice is obvious, it does not need writing down | The next person cannot tell whether the route is static by design or by accident, and changes it wrong |
| The page can fetch from its own API route, it is simpler | The page calls the service directly and skips a needless round trip; the API route exists for outside callers, not for the page |
| One layout per page is fine, copying is faster | Copied layouts drift apart, and a fix in one page never reaches the others |

## Red flags

- The route has no loading or error state file, or they were never seen working.
- The caching choice is not written down anywhere.
- The page fetches data by querying the database, or by calling its own API route instead of the service layer.
- A route group exists but its shared layout is empty while each page repeats the same markup.
- Metadata is missing, or every route shows the site default title.
- Independent data is fetched one after another instead of in parallel.

## Golden run

- **Brief/input:** the spec asks for a route group for the account area — a shared layout with navigation, a dashboard page showing the user's recent activity, and a settings page — with the dashboard data revalidated when the user saves a change.
- **Expected output shape:** a route group with a shared layout, two pages, a loading state and an error state per route, Metadata API metadata on each page, a written caching decision (dashboard dynamic with revalidation on save, settings static where it can be), data fetched in Server Components through the service layer, and a test covering the success, empty, loading, and error states.
- **Pass criteria:** the route renders, loading and error states have been seen working, the caching decision is written down with its reason, metadata is set per route, and all tests, lint, and type checks pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1966 tokens to load the full skill; ~69 tokens descriptions-first.

## Done means

- [ ] The route or page group matches the spec: the right pages, the right data, the right actions.
- [ ] The route folder, layout, loading state, and error state all exist and have been seen working.
- [ ] The caching and revalidation choice is written down with the reason and what revalidates it.
- [ ] Metadata is set for every route through the Metadata API.
- [ ] Data is fetched in Server Components through the service layer, in parallel where it is independent.
- [ ] The page content follows the build-page skill, including its accessibility checks.
- [ ] The route's test covers the success, empty, loading, and error states, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The route has been handed to code-review and not merged before its verdict.
