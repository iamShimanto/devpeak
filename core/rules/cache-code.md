# Cache code

Caching trades freshness for speed. These rules keep that trade deliberate, so a fast answer is never a wrong answer.

## What may be cached

- Cache data that is expensive to compute and safe to reuse: public listings, rendered pages, reference data, and results of slow queries.
- Never cache per-user data in a shared cache. A cache key that forgets whose data it holds will serve one person's private data to another.
- Why: a shared cache has no idea who is asking. Per-user data belongs in a per-user store, or behind the auth check on every read.
- Cache keys name exactly what they hold: the resource, its version, and any filter that changes the result. A vague key is a collision waiting to happen.

## Invalidation

- Every cached value has a named time-to-live, written next to the code that sets it — `CACHE_TTL_PUBLIC_LISTING = 300`, not a bare number.
- Why: a TTL nobody can find is a TTL nobody can change when the data starts going stale.
- When the source data changes, the cache entry for it is removed or refreshed in the same change. Do not rely on the TTL to clean up after an edit.
- Why: a stale cache that survives for minutes after an edit looks like the edit never happened, and the user loses trust before the TTL runs out.
- Never cache an error response, a redirect to a login page, or a half-finished computation. Cache only a complete, successful result.

## When not to cache

- Do not add a cache to fix a slow query. Fix the query first; a cache over a broken query hides the problem and makes it harder to find.
- Why: caching is a performance choice, not a repair. The slow query still runs on every cache miss, and the misses are exactly when the system is under load.
