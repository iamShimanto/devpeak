---
name: cache-setup
description: Set up caching for a project — the cache store, its connection, and the TTL policy — so repeated reads stop hitting the database; use it when the spec calls for a cache.
invoked-by: model
cost: medium
---

## Purpose

A database that answers the same read a hundred times a minute is doing work a cache could have done once. This skill sets up caching for a project in one run — the cache store, its connection, and the TTL policy that decides how long each entry lives. Repeated reads stop hitting the database, and the project gains a written rule for what is cached, for how long, and what happens when the cache is empty or down.

The distinction matters: cache-setup provisions the store and the policy. It chooses where cached values live, how the service connects to them, and how long each kind of entry survives. The cache-layer skill is the in-code layer that reads and writes individual keys inside a feature. Setting up the cache gives the project a store and rules; the layer is what a feature does with them, key by key.

## Inputs

- The approved spec, with the reads that must be cached and how fresh each one must be.
- The project's data model, so cached entries can be keyed by what they describe.
- The cache store the project will use, and where it runs.
- The project's configuration and secrets handling, so the connection details are never committed.
- The project's logging and monitoring, so cache misses, evictions, and outages are visible.
- The write paths that change cached data, so invalidation has somewhere to hook in.

## Steps

1. Read the spec for the reads to cache. Note each read, how often it repeats, and how stale it may be. If a read's freshness limit is missing, stop and raise it — do not guess how stale a loan balance may be.
2. Choose and provision the cache store, and write down where it runs and how the service reaches it. One store for the project; do not run a second store for one feature.
3. Wire the connection: the host, port, and credentials come from configuration, never from committed code. The service connects once at startup and reports a failed connection loudly instead of silently falling back to the database forever.
4. Write the TTL policy in one place: each kind of entry gets a lifetime, and the policy names it. A loan summary may live for minutes; a list of loan products may live for hours. No entry is cached without a lifetime.
5. Define the key scheme in one place: keys name what they hold and the version of the shape they hold, so a changed shape never reads an old entry as if it were new.
6. Define invalidation: every write that changes cached data clears or replaces the entries it affects, in the same step as the write. A write that leaves a stale entry behind serves yesterday's truth as today's.
7. Decide the failure behaviour and write it down: when the cache is down, reads fall back to the database and the outage is logged and alerted; writes never depend on the cache to succeed.
8. Add the visibility: log cache hits and misses at a rate the team can read, and expose the hit rate and the store's health where the service is watched. A cache nobody measures is a cache nobody trusts.
9. Write the tests: a repeated read hits the cache the second time, an expired entry is refetched, a write invalidates the entries it affects, and a cache outage still serves correct data from the database. Cover the TTL boundary — just before and just after expiry.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the setup to code-review with the store, the TTL policy, and the invalidation rules attached. Do not merge until the review verdict is in.

## Outputs

- A provisioned cache store, with its connection wired from configuration.
- A written TTL policy, with a lifetime for every kind of cached entry.
- A key scheme, defined in one place, that names what each entry holds.
- Invalidation rules tied to the writes that change cached data.
- A written failure behaviour: database fallback on outage, with logging and alerting.
- Cache visibility: hit rate and store health where the service is watched.
- Passing tests for hits, expiry, invalidation, and outage fallback.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The cache can have no TTL, entries can live until evicted | An entry with no lifetime serves stale data until memory pressure happens to remove it |
| Invalidation can come later, stale data is a small risk | A loan balance that stays wrong after a payment is not a small risk; it is the wrong answer |
| The connection can be hardcoded, the store never moves | The store moves on the first deploy to a new environment, and the hardcoded address breaks it |
| A cache outage can fail silently, the database covers it | The database covers it once, then drowns under the full read load with nobody alerted |
| Keys can be free text, the shape never changes | The shape changes, the old entry is read as the new shape, and the reader gets garbage it trusts |

## Red flags

- A cached entry has no lifetime in the written policy.
- A write changes data without clearing the entries it affects.
- The cache connection details are committed in code.
- A cache outage is silent, or a read fails instead of falling back to the database.
- Two features use two different stores, or two different key schemes for the same data.
- The setup was added without a test for expiry or for outage fallback.

## Golden run

- **Input:** the loans API spec asks for the loan detail read to be cached: a borrower's loan summary may be up to five minutes stale, and a payment against that loan must invalidate the summary at once.
- **Expected output:** a provisioned cache store with its connection from configuration, a TTL policy giving the loan summary five minutes, a key scheme for loan summaries, invalidation on payment, database fallback on outage, and tests covering hits, expiry, invalidation, and fallback.
- **Pass criteria:** every test passes, lint and type checks pass, a second read of the same loan hits the cache, a payment invalidates the summary so the next read shows the new balance, and a cache outage still returns the correct balance from the database.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1814 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The cache store is provisioned and connected from configuration, never from committed code.
- [ ] The TTL policy is written down, with a lifetime for every kind of cached entry.
- [ ] The key scheme is defined in one place and names what each entry holds.
- [ ] Every write that changes cached data invalidates the entries it affects.
- [ ] A cache outage falls back to the database, and the outage is logged and alerted.
- [ ] Cache hit rate and store health are visible where the service is watched.
- [ ] Tests cover hits, expiry, invalidation, and outage fallback, and all tests pass.
- [ ] The TTL boundary is tested just before and just after expiry.
- [ ] Lint and type checks pass on the new files.
- [ ] The setup has been handed to code-review and not merged before its verdict.
