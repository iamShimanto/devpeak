---
name: cache-layer
description: Build the in-code caching layer — the keys, the reads and writes, and the invalidation — so the service caches without the cache leaking into every function; use it when a service reads the same data twice.
invoked-by: model
cost: medium
---

## Purpose

A service that reads the same data twice pays for it twice. This skill builds exactly one in-code caching layer in one run — the keys, the reads and writes, and the invalidation — so the service caches without the cache leaking into every function. The cache lives behind one small boundary: callers ask the layer for data, the layer decides whether the store already has it, and the rest of the code never touches the store directly.

A cache with no key rule collides, a cache with no invalidation serves stale data forever, and a cache that every function calls directly cannot be changed, tested, or turned off. Every key is built one way, every write sets its lifetime, and every change to the data clears what it must — no more, no less.

This skill is the in-code layer; it does not provision the store. For choosing and provisioning the cache store itself — which store, where it runs, how much memory it gets, and the eviction policy — use the cache-setup skill instead; this skill goes deeper on the code side — the keys, the read and write paths, and the invalidation that keeps the cached data true.

## Inputs

- The approved spec, with the data that is read twice and how fresh it must be.
- The project's cache store: where it runs, how it is reached, and what it can hold.
- The data model for the cached data, and what changes it after it is cached.
- The project's error handling, so a cache failure degrades to the source instead of failing the request.
- The service the layer belongs to, and the functions that will read through it.

## Steps

1. Read the spec for the caching. Note which data is read twice, how fresh it must be, and what counts as stale. If the freshness requirement is missing, stop and raise it — do not invent a lifetime while writing the keys.
2. Define the key rule in one place: how a key is built from the data it names, what separates one key from another, and what never goes into a key. A key that can collide is a bug waiting for traffic.
3. Build the layer behind one boundary: a small set of functions — read, write, and invalidate — that the rest of the code calls. No function outside the layer talks to the store directly, and no caller builds a key by hand.
4. Write the read path: ask the layer first; on a hit, return the cached value; on a miss, read the source, store the result, and return it. A miss never returns an empty answer, and a hit never re-reads the source.
5. Write the write path: every write sets its lifetime from the spec, in one place. A value with no lifetime is a value that never expires, and a cache that never expires is a stale cache.
6. Write the invalidation: for every change to the data, name exactly which keys must be cleared, and clear them in the same change. A write that forgets its invalidation serves the old value until the lifetime runs out — or forever.
7. Make cache failure safe: if the store is down or a call fails, the layer reads from the source and the request still succeeds. A cache is a speedup, never a dependency — the service must work with the cache off.
8. Make the layer testable: the store can be swapped for a fake in tests, and the layer can be turned off by configuration. A layer that cannot be turned off cannot be proven innocent when data looks wrong.
9. Write the tests: a second read for the same data hits the cache, a write invalidates the keys it must and no others, an expired value is re-read from the source, a store failure still returns the right data, and the layer works with the cache turned off. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
10. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Hand the layer to code-review with the key rule, the lifetimes, the invalidation list, and the test results attached. Do not merge, and do not add the next cached read, until the review verdict is in.

## Outputs

- One in-code caching layer: read, write, and invalidate behind one boundary.
- A written key rule, with one way to build a key and no collisions.
- Written lifetimes for every cached value, set in one place.
- An invalidation list: every data change and the keys it clears.
- Safe degradation: the service works with the store down or the cache off.
- Passing tests for the layer, including hits, invalidation, expiry, and store failure.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Callers can build keys inline, the rule is obvious | Two callers building the same key two ways is a collision, and a collision serves the wrong data |
| Invalidation can be added later, the lifetime will cover it | A lifetime is a delay, not a fix; until it runs out, every reader sees the old value |
| The cache can be called directly, a layer is overkill | A cache in every function cannot be tested, turned off, or replaced without touching every function |
| A cache failure can fail the request, the store is reliable | A store that has never failed will fail once, and that once will be the request that matters |

## Red flags

- A function outside the layer talks to the store or builds a key by hand.
- Two different pieces of data share one key, or one key is built two ways.
- A cached value has no lifetime, or lifetimes are set per caller.
- A change to the underlying data leaves the cached copy in place.
- A store failure fails the request instead of falling back to the source.
- The layer was added without a test that a write invalidates the right keys.

## Golden run

- **Input:** the spec asks for a loan-terms cache: the service reads the same loan product's terms — interest rate, term lengths, and fees — on every loan application, and the terms must refresh within an hour of a change; a product change must clear only that product's terms.
- **Expected output:** a caching layer with a key rule naming the product, a read path that hits the cache on the second application, a one-hour lifetime, an invalidation that clears only the changed product's keys, safe fallback to the source when the store is down, and tests covering hits, invalidation, expiry, and store failure.
- **Pass criteria:** every test passes, lint and type checks pass, the second read for the same product hits the cache, a product change clears only that product's keys, an expired value is re-read, and the service still answers correctly with the store down.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1998 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The layer is defined in one place, with read, write, and invalidate behind one boundary.
- [ ] The key rule is written down, with one way to build a key and no collisions.
- [ ] Every cached value has a lifetime, set in one place from the spec.
- [ ] Every data change names the keys it clears, and clears them in the same change.
- [ ] No function outside the layer talks to the store or builds a key by hand.
- [ ] A store failure falls back to the source, and the service works with the cache off.
- [ ] Tests cover hits, invalidation, expiry, store failure, and cache-off, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; caching gaps were raised, not hidden.
- [ ] The layer has been handed to code-review and not merged before its verdict.
