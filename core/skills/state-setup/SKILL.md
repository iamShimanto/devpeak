---
name: state-setup
description: Set up state for one feature — server state versus client state, caching, and no duplicated server data in local state; use it when a feature needs data fetched, cached, or shared across components.
invoked-by: model
cost: low
---

## Purpose

Most frontend bugs that look like rendering bugs are state bugs: data copied from the server into local state, then going stale; the same data fetched twice by two components that disagree; a form field and a list showing two different versions of the same record. This skill sets up state for one feature by drawing one clear line: server state is fetched and cached, client state is only what the user is doing right now, and the two never duplicate each other.

One feature per run. State that sprawls across features becomes a shared store nobody understands, and a change in one corner breaks another. If two features need state, run this skill twice and keep each feature's state in its own place.

The rule that decides almost everything: if the data came from the server, it stays server state. Copying it into local state creates a second source of truth, and the two will disagree the moment anything changes.

## Inputs

- The feature's spec section: what data it shows, what the user can change, and what needs to stay in sync.
- The API contract or service that provides the data, and how fresh it needs to be.
- The project's existing state setup: how it fetches and caches server state, and where client state currently lives.
- The components that read or change this data, so the state lives where they can reach it without prop-drilling through unrelated layers.

## Steps

1. Read the spec section and list every piece of data the feature touches. Mark each one: does it come from the server, or does it only exist because the user is doing something right now?
2. Put server data in the project's server-state mechanism — fetched and cached, with a defined freshness rule. Never copy fetched data into local state "so the component can edit it"; the component edits a draft, and the server data stays untouched until the save succeeds.
3. Put genuine client state — an open dialog, a selected tab, a draft form value, a filter the user just picked — in local state, as close to the component that owns it as possible. Do not lift it higher than the components that need it.
4. Decide the cache rule for each server query: how long the data is fresh, when it is refetched, and what happens when the user returns to the screen. Write the rule down; "fetch on mount" is not a rule.
5. Decide how a change reaches the server and back: the mutation, the optimistic update if one is justified, and what happens when the mutation fails — the UI must roll back to the server's version, not keep showing a change that never happened.
6. If two components need the same server data, they share one query, not two. If they need the same client state, lift it to their nearest shared parent — no further.
7. Handle the in-between states: loading, empty, error, and the moment after a mutation while the fresh data is on its way. A screen that flashes stale data as if it were current is a bug, not a loading state.
8. Wire the feature up and check the flows by hand: load it, change something, watch the change land, break the network and watch the failure roll back, navigate away and back and watch the data come from the cache instead of a duplicate fetch.
9. Run the project's lint and type checks on the new files, fix what they flag, and check the feature against the spec's data behaviour — what it shows, what stays in sync, and what survives a reload. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
10. Hand the work to code-review with a short note: which state is server state, which is client state, the cache rule for each query, and what you checked.

## Outputs

- State for one feature, set up with server state fetched and cached and client state kept local and minimal.
- A written cache and freshness rule for each server query the feature uses.
- Mutations that roll back cleanly on failure, with no stale or duplicated data shown as current.
- A handoff to code-review, with the state split and the checks performed.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Copying the server data into local state makes the component simpler. | It makes the component simpler and the product wrong — the copy goes stale the moment anything changes, and two versions of the same record now exist. |
| Fetching it again is safer than caching. | Fetching again on every render is slower, flickers, and hammers the server. A cache with a written freshness rule is both faster and more predictable. |
| It is only a small piece of shared state, so a global store is fine. | Small shared state grows into a global store nobody can trace. Keep state as low as it can live; lift it only when two components genuinely share it. |
| Optimistic updates make it feel fast, so I will show the change first. | Showing a change that never happened is worse than showing a spinner. An optimistic update is only justified when the failure path rolls it back cleanly. |
| The loading state can be a blank screen. | A blank screen tells the user nothing, and a stale screen tells them something false. Loading, empty, and error are real states with real UI. |

## Red flags

- The same server record appears in local state and in the cache, with different values.
- Two components fetch the same data with separate queries and disagree.
- A mutation failure leaves the UI showing a change the server never saved.
- Client state lives at the top of the app when only one small component uses it.
- There is no written freshness rule — data is "fetched on mount" and nobody knows when it refreshes.
- Navigating away and back re-fetches data that was just loaded, or shows data from a different feature's screen.

## Golden run

- **Brief:** a task list feature that shows tasks from the server, lets the user toggle a task complete, and keeps the list in sync — the toggle must survive a reload and roll back if the server rejects it.
- **Expected output shape:** one cached server query for the task list with a written freshness rule, one mutation for toggling completion with a rollback on failure, local state only for the filter the user picked, and a note stating the state split.
- **Pass criteria:** toggling a task updates the list and persists after reload; a rejected toggle rolls the UI back to the server's value; navigating away and back reads the list from the cache without a second fetch; no server data is duplicated in local state; lint and type checks pass.
- **Cost:** low — one feature's state, one query, one mutation.
- **Context:** ~1990 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] Every piece of data is classified: server state or client state, with no overlap.
- [ ] No server data is duplicated in local state.
- [ ] Server data is fetched through one cached query per data set, shared by every component that needs it.
- [ ] Each query has a written freshness and refetch rule.
- [ ] Client state lives as low as possible, lifted only to a shared parent when two components need it.
- [ ] Mutations roll back cleanly on failure; the UI never shows a change the server rejected.
- [ ] Loading, empty, and error states are real UI, not blank screens or stale data.
- [ ] The flows were checked by hand: change, reload, failure, navigate away and back.
- [ ] Lint and type checks pass, and the work has been handed to code-review with the state split written down.
- [ ] The state covers exactly one feature.
