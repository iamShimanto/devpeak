<!--
When to use: when a service must isolate tenants — how they are separated, what is shared, and how leaks are tested.
When not to use: do not use it for a single-tenant product, and never bolt tenant checks onto queries one by one without a shared rule.
-->

# Multi-tenant spec: <Service name>

This spec defines tenant isolation for <service>: how tenants are separated, what is shared between them, and the tests that prove no tenant can see another's data.

## Tenants

- A tenant is: <e.g. an organisation — every user belongs to exactly one tenant>.
- Tenant id: `<tenant_id>` — <type, e.g. uuid> — carried in <the session / the JWT / the request context>.
- Tenants are created by: <role or flow> — creation also creates <the default rows a new tenant needs>.

## Separation model

- Model: <shared database, shared schema, `tenant_id` on every row — or the alternative chosen, and why>.
- Every tenant-owned table has a `tenant_id` column: <list the tables, or the rule that decides which tables carry it>.
- The `tenant_id` is set by: <the service layer, from the request context — never from a client-supplied field>.
- Cross-tenant queries are: <forbidden by default; the only exceptions are <list them, e.g. platform admin reports>>.

## What is shared

- Shared across tenants: <e.g. lookup tables, plan definitions, feature flags> — these carry no tenant data.
- Shared infrastructure: <e.g. one database, one queue — tenants are separated by data, not by deployment>.
- Shared code paths: <every query goes through the same tenant filter; there is no per-tenant branch>.

## Enforcement

- The filter is enforced in: <e.g. the repository base query — every query adds `tenant_id = ?` automatically>.
- A query that forgets the filter: <fails closed — the base query applies it, so a raw query is the only way to bypass, and raw queries are reviewed>.
- The tenant id is checked against: <the authenticated user's tenant — a mismatch is rejected with 403, and logged>.
- Background jobs carry: <the `tenant_id` in the job payload; a job without one cannot touch tenant data>.

## Leak tests

- Test 1: <user of tenant A requests tenant B's record by id — expects 404, not 403, so ids are not confirmed>.
- Test 2: <list endpoint for tenant A returns zero rows belonging to tenant B — verified with seeded data in both tenants>.
- Test 3: <search across tenant A returns no tenant B matches>.
- Test 4: <a job queued for tenant A cannot read tenant B's rows>.
- These tests run: <on every change touching a tenant-owned table, in CI>.

## Incidents

- A suspected leak is: <an incident — stop, contain, and tell the security lead before fixing>.
- After a leak: <affected tenants are told what was exposed, and the fix is verified by the leak tests above>.
