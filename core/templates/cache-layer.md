<!--
When to use: when one read is slow or hot and the same answer is asked for again and again — a list, a profile, a computed value.
When not to use: for data that must always be fresh, or for a write path — caches never own truth; for a single slow query, fix the query or its index first.
-->

# Cache layer: <CacheName>

This spec defines one cache, `<CacheName>` — what is cached, its keys, TTLs, invalidation, and what happens on a miss.

## What is cached

- Cached entries: `<what, e.g. the <Resource> list for <filter> / one <Resource> by id / the result of <computation>>`.
- Not cached: `<what-is-excluded, e.g. anything user-specific beyond <scope>, anything that changes every request>`.
- The cache holds a copy only; the database remains the source of truth, and a cache loss never loses data.
- Entry size is bounded at `<bytes>`; anything larger is not cached, it is re-read from the source.

## Keys

- Key format: `<prefix>:<part>:<part>`, e.g. `<example-key>`; every variable part of the key is listed here.
- The key includes every input that changes the answer — filters, sort, page, and the caller's `<scope, if any>`.
- Two different answers never share a key; a key collision here is a data leak, not a performance bug.
- Keys are built by one helper (`<helper-name>`); no caller constructs a key string by hand.

## TTLs

- Default TTL: `<duration>`; entries for `<hot-item>` use `<duration>`; entries for `<slow-changing-item>` use `<duration>`.
- TTLs are chosen from `<how-often-the-data-changes>` — a TTL longer than the data's real change rate serves stale answers.
- A TTL of zero or "forever" is not allowed unless this spec justifies it and names the invalidation that covers it.
- Expired entries are removed lazily on read; there is no background sweep unless this spec adds one.

## Invalidation

- When `<write-event, e.g. a <Resource> is updated>` happens, invalidate `<keys, e.g. the single-item key and every list key for <scope>>`.
- Invalidation runs in `<where, e.g. the service method that performs the write, after the transaction commits>`.
- A failed invalidation is logged and retried `<n>` times; a stale entry that survives is bounded by its TTL, never permanent.
- Bulk changes invalidate by `<mechanism, e.g. a version number in the key, a tag that is bumped>` — list keys are never enumerated by hand.

## Miss and failure behaviour

- On a miss, the caller reads the source, serves the answer, and fills the cache — in that order.
- A cache outage never fails a request: the caller reads the source directly and logs the cache error.
- Concurrent misses for the same key are handled by `<mechanism, e.g. a short lock / single-flight>` so the source is not hit `<n>` times at once.
- The cache never serves an entry past its TTL, and never serves an entry written by a different version of the code unless the key includes the version.

## Tests to write

- First read misses and fills, second read hits, and a read after the TTL expires misses again.
- A write invalidates the right keys and leaves unrelated keys untouched.
- Cache down: the request still succeeds from the source; cache up again: it fills normally.
