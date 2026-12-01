---
name: client-routing
description: Define one web app's client routing — route map, guards, redirects, 404 handling, scroll restoration, loading boundaries per route; use it when the spec calls for the routes of a web app.
invoked-by: model
cost: medium
---

## Purpose

Routing is the map of the app: which address shows which screen, who may enter it, and where a wrong address lands. Get it wrong and the user bookmarks a page that breaks, shares a link that lands nowhere, or walks into a screen they were never meant to see. This skill defines one web app's client routing in a single run: the route map, guards, redirects, 404 handling, scroll restoration, and a loading boundary per route.

A route is a promise the app makes to the outside world. A link in an email, a bookmark, a search result all point at an address, and the app must honour it: render the right screen, redirect cleanly, or say plainly the page does not exist. Changing a route breaks every link that points at it.

The distinction from deep-links matters: deep-links wires links that open a screen inside a native app from outside it — a link in a message that opens the app to one loan. This skill is web routing only: addresses in the browser, the App Router's file-based routes, and the browser's back and forward buttons. The idea is shared; the platforms, fallbacks, and failure modes differ. The distinction from navigation matters too: navigation is the UI the user clicks — the sidebar, the top bar, the breadcrumbs. This skill is the route map underneath it: which routes exist, who may use them, and what happens at each one. Navigation points at routes; it does not define them. A sidebar linking to a route with no guard, loading state, or 404 is a map to a broken road.

## Inputs

- The approved spec, with the screens the app needs and who may use each one.
- The project's auth and authorisation, so guards reuse the existing checks.
- The existing route structure and layout conventions, so new routes fit the App Router layout.
- The list of old addresses that must redirect, and where each one goes.
- The project's tests and code-review step, so the routes are proven before they merge.

## Steps

1. Read the spec for the app's screens. List every route with its address, its screen, and who may use it. If a screen's audience is vague, stop and raise it; do not guess who a protected screen is for.
2. Draw the route map in one place: the full list of routes, grouped by section, with the guard each one carries. A route with no guard listed is unguarded — decide explicitly whether it is public.
3. Build the routes with App Router conventions: a route folder per address, shared layouts where screens share chrome, and dynamic segments only where the address names a record, such as a loan id.
4. Add a guard to every protected route, reusing the project's existing auth and permission checks. A guard runs before the screen renders, and a user who fails it is redirected to sign-in or denied, never shown a half-rendered screen.
5. Define the redirects: each old or renamed address maps to exactly one new address, with the right redirect status, and no redirect points at another redirect. A chain of redirects is a bug.
6. Build the 404 handling: an unknown address renders the app's not-found screen, with a way back to a real page and the not-found status. A missing loan inside a valid route renders the same screen, not an empty page.
7. Add a loading boundary per route, so a slow route shows its loading state instead of freezing the old screen or flashing a blank page.
8. Set scroll restoration: navigating to a new route starts at the top, and going back returns to the previous scroll position. Check it by hand on a long list page, such as the loans list, where a wrong position is obvious.
9. Write the tests: every route renders for an allowed user, every protected route redirects or denies an unauthorised user, every redirect lands in one hop, unknown addresses render the not-found screen, and the loading boundary shows while a route loads.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the change to code-review with the route map attached. Do not merge or add the next route until the verdict is in.

## Outputs

- A route map for the whole app, with each route's guard stated.
- App Router routes, with shared layouts and dynamic segments only where an address names a record.
- Guards on every protected route, reusing the existing auth and permission checks.
- One-hop redirects for every old address, and a not-found screen for unknown addresses and missing records.
- A loading boundary per route, and scroll restoration that starts new routes at the top.
- Passing tests for allowed and denied access, redirects, not-found handling, and loading states.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Guards can be added later, the routes work now | An unguarded route is open to everyone until the guard lands |
| A redirect chain is fine, the browser follows it | Each hop costs time and a chain breaks when any link in it changes |
| A missing record can render an empty page | An empty page tells the user nothing; a not-found screen tells them the record is gone and where to go |
| One loading state for the whole app is enough | A global spinner hides which route is loading |
| Scroll position does not matter, users can scroll back | On a long list, landing mid-page looks like the wrong page loaded |

## Red flags

- A protected route has no guard, or its guard runs after the screen renders.
- A route is missing from the map, or the map and the code disagree.
- A redirect points at another redirect, or at an address that does not exist.
- An unknown address renders a blank page, a crash, or the home page with a success status.
- A route has no loading boundary, so navigation freezes or flashes blank.
- Going back lands at the top of a long list instead of the previous position.
- A route was added without a test proving who may and may not enter it.

## Golden run

- **Input:** the loans app needs the dashboard, the loans list, one loan at /loans/[id], a new loan form, and an admin section; admin is admin-only, one loan is borrower-or-staff, and old /my-loans must redirect to /loans.
- **Expected output:** a route map with guards, App Router routes with layouts and a dynamic loan segment, guards reusing the existing checks, a one-hop redirect from /my-loans to /loans, a not-found screen for unknown addresses and missing loans, a loading boundary per route, and scroll restoration verified on the loans list.
- **Pass criteria:** every test passes, lint and type checks pass, a signed-out user hitting /admin is redirected to sign-in, a borrower opening another borrower's loan is denied, /my-loans lands on /loans in one hop, and an unknown address renders not-found.
- **Cost:** medium — one app's route map, guards, redirects, and boundaries, one review handoff.
- **Context:** ~1991 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Every route in the spec exists in the route map, with its guard stated.
- [ ] Routes follow App Router conventions, with shared layouts and dynamic segments only where an address names a record.
- [ ] Every protected route is guarded before its screen renders, reusing the existing checks.
- [ ] Every old address redirects to its new address in exactly one hop.
- [ ] Unknown addresses and missing records render the not-found screen with the right status.
- [ ] Every route has its own loading boundary, seen working.
- [ ] New routes start at the top; going back restores the previous scroll position.
- [ ] Tests cover allowed and denied access, redirects, not-found, and loading states, and all pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The change has been handed to code-review with the route map attached.
