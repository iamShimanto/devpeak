---
name: data-fetching
description: Wire data fetching for one page or feature — loading, error, and retry states, stale-while-revalidate, dedup, cache keys, no fetch in render; use it when a page or feature needs data from the server.
invoked-by: model
cost: medium
---

## Purpose

Every page that shows data has to get it from somewhere, and the way it fetches decides whether the page feels fast or fragile. A fetch in render fires on every render, a fetch with no cache key refetches what it already has, and a fetch with no error state leaves the user staring at a spinner that will never stop. This skill wires data fetching for one page or feature: loading, error, and retry states, stale-while-revalidate, dedup, and cache keys — the runtime pattern, not a generated client.

The rule at the centre is simple: no fetch in render. Data fetching lives in a Server Component, a route handler, or a declared data hook — never inline in render, where it runs again on every re-render and cannot be cached, deduped, or retried. A component that fetches in render works once in development and falls apart under real use.

The distinction from api-client-gen matters: api-client-gen generates the typed client for an API from its contract, so callers never hand-write what the contract already says. This skill is what happens at runtime once that client exists — or without one: when to fetch, what key the result is cached under, when stale data may show, and what the user sees while waiting. The distinction from mobile-api-client matters too: mobile-api-client builds the native app's API client once — auth, retries, timeouts, and the offline queue — for a phone that loses connection. This skill is the web pattern: Server Components first, the framework's cache and revalidation.

## Inputs

- The page or feature that needs data, and the spec section describing what it shows.
- The data source: the service, API route, or generated client that provides the data.
- The freshness the spec requires: what may be stale, for how long, and what must stay fresh.
- The project's fetching conventions: cache keys, error shape, and retry policy.
- The project's tests and code-review step, so the fetching is proven before it merges.

## Steps

1. Read the spec for the page or feature. List every piece of data it shows, where each comes from, and how fresh each must be. If the freshness is vague — "live data" for a list that changes hourly — stop and raise it.
2. Decide where each fetch lives. Server Components fetch on the server; client components fetch only for data that changes with interaction, such as a filter or a search. Never fetch in render, or in a component that could have received the data as a prop.
3. Give every fetch a cache key that names exactly what it asks for: the resource, the id, and every filter or page. Two different questions must never share a key, and the same question must never get two keys.
4. Choose the freshness per fetch: static where data rarely changes, revalidated on an interval where it changes slowly, fresh on every request where the spec demands it. Write the choice next to the key.
5. Dedup the fetches. The framework's request memoisation or the data layer's dedup must mean one render that asks for the same loan three times sends one request, not three.
6. Wire stale-while-revalidate where the spec allows it: show cached data at once, refetch in the background, and replace it when fresh data lands — no spinner over data the user is reading.
7. Build the three states for every fetch: a loading state, an error state with a retry the user can reach, and the empty state when the fetch succeeds with nothing in it. A fetch with no error state is unfinished.
8. Add retries with backoff for transient failures, and stop on errors that will not change — a 404, a 403, a validation error. Retrying a permission denial is noise, not resilience.
9. Write the tests: a fetch returns data, a slow fetch shows the loading state, a failed fetch shows the error state and the retry works, the same question asked twice sends one request, and stale data shows while the refetch runs. Cover the error path first.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the change to code-review with the fetch and key list attached. Do not merge, and do not add the next feature's fetching, until the review verdict is in.

## Outputs

- Fetching wired for one page or feature, in Server Components first, never in render.
- A cache key per fetch, naming the resource, id, and filters, with its freshness written down.
- Dedup so one render asking the same question sends one request.
- Stale-while-revalidate where the spec allows it, with no spinner over readable data.
- Loading, error with retry, and empty states for every fetch.
- Retries with backoff for transient failures only.
- Passing tests for data, loading, error, retry, dedup, and stale display.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Fetching in render is fine, it works in development | It fires on every re-render, cannot be cached or deduped, and falls apart under real use |
| One cache key for the whole list is enough | A filtered list then shows another filter's data, or refetches what it already has |
| Always fetch fresh, stale data is a bug | Fresh on every request is the slowest option; most data is fine stale for minutes |
| An error state can come later, failures are rare | Failures are common on real networks, and a page with no error state strands the user |
| Retry everything, it can only help | Retrying a 404 or a 403 burns requests and hides the real error from the user |

## Red flags

- A fetch runs in render, or in a component that could have received the data as a prop.
- Two different questions share a cache key, or one question has two keys.
- A fetch has no loading state, no error state, or no retry the user can reach.
- The same question asked twice in one render sends two requests.
- Stale data is hidden behind a spinner instead of shown while the refetch runs.
- Retries run on errors that cannot change, such as a 404 or a 403.
- A fetch was added without a test proving its error path.

## Golden run

- **Input:** the loans dashboard shows the loan counts, the five most recent loans, and the overdue total; counts may be stale for a minute, the recent list must be fresh on each visit, and the overdue total comes from the loan service.
- **Expected output:** Server Component fetching with a cache key per query, one-minute revalidation for counts, fresh fetch for the recent list, dedup across the three queries, stale counts shown while refetching, and loading, error with retry, and empty states per section.
- **Pass criteria:** every test passes, lint and type checks pass, the three queries send one request each, a failed overdue query shows its error state with a working retry, and stale counts stay visible during the refetch.
- **Cost:** medium — one page's fetching, keys, and states, one review handoff.
- **Context:** ~1996 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] Every piece of data the page shows has a fetch, and none runs in render.
- [ ] Server Components fetch first; client fetching exists only for interactive data.
- [ ] Every fetch has a cache key naming the resource, id, and filters.
- [ ] Freshness is chosen per fetch and written down next to its key.
- [ ] The same question asked twice in one render sends one request.
- [ ] Stale data shows while the refetch runs, with no spinner over readable data.
- [ ] Every fetch has loading, error with retry, and empty states.
- [ ] Retries run with backoff for transient failures only, never for 404 or 403.
- [ ] Tests cover data, loading, error, retry, dedup, and stale display, and all tests pass.
- [ ] Lint and type checks pass on the new files, and the change has been handed to code-review.
