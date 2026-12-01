---
name: multi-tenant-data
description: Design data isolation for one multi-tenant feature — tenant key, query scoping, and what a tenant must never see on PostgreSQL; use it when a feature serves more than one tenant from shared tables.
invoked-by: both
cost: low
---

## Purpose

In a multi-tenant system, the worst bug is not a crash — it is tenant A seeing tenant B's data, quietly, in a list that looked correct. This skill designs data isolation for exactly one multi-tenant feature: the tenant key, how every query is scoped to it, and what a tenant must never see. It is a design skill — it writes the spec and the leak tests; the build follows it.

The design has one rule above all others: the tenant filter is enforced in one shared place — the repository base query — so no individual query can forget it. The `tenant_id` is set by the service layer from the request context, never from a client-supplied field, because a client who can name their tenant can name someone else's. And a cross-tenant access returns 404, not 403, so the existence of another tenant's record is never confirmed.

The neighbours draw the boundary of this skill. rbac-setup controls who may do what; tenancy isolates whose data it is, and a user with the right role in the wrong tenant still sees nothing. data-partition is physical layout — how rows are stored; tenancy is logical isolation — whose rows a query may return, and the two are decided separately. schema-design writes the tables; tenancy decides how tenants share them, and every tenant-owned table carries the key.

## Inputs

- The feature and its tenants: what a tenant is, and which users belong to which.
- The tables the feature touches, and which of them hold tenant data.
- The multi-tenant template from core/templates/multi-tenant-spec.md.
- The roles from rbac-setup, so role and tenant are checked together.

## Steps

1. Define the tenant: what it is — usually an organisation — and the rule that every user belongs to exactly one tenant. If a user can belong to two, say so now, because the whole scoping rule changes with it.
2. Choose the separation model and write down why: shared database, shared schema, `tenant_id` on every tenant-owned row is the usual choice. List every table that carries the key, and the rule that decides which tables do — lookup tables with no tenant data are shared, everything else carries it.
3. Decide where the `tenant_id` comes from: the session or request context, set by the service layer, never from a client-supplied field. A tenant id taken from the request body is a tenant id an attacker can change.
4. Enforce the filter in the repository base query: every query adds `tenant_id = ?` automatically. A query that forgets the filter fails closed, because the base query applies it — the only bypass is a raw query, and raw queries are reviewed.
5. Name the exceptions, if any: platform admin reports are the usual one. Each exception is listed by name, with who may use it and what it may return. An unlisted exception does not exist.
6. Decide what is shared: lookup tables, plan definitions, feature flags — shared data carries no tenant rows. Shared infrastructure — one database, one queue — is separated by data, not by deployment.
7. Write the leak tests from the template: tenant A's user requests tenant B's record by id and gets 404, not 403; tenant A's list returns zero tenant B rows with seeded data in both; tenant A's search returns no tenant B matches; a job queued for tenant A cannot read tenant B's rows. These run on every change touching a tenant-owned table.
8. Write the incident rule: a suspected leak is an incident — stop, contain, tell the security lead before fixing — and after a leak the affected tenants are told what was exposed. Hand the spec to the security lead with the leak tests attached.

## Outputs

- One multi-tenant spec from the template: tenants, separation model, shared data, enforcement, leak tests, incidents.
- The list of tenant-owned tables and the rule that decides which tables carry `tenant_id`.
- The named exceptions to cross-tenant queries, if any.
- Leak tests proving no tenant can see another's data, and the incident rule.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Add the tenant filter to each query as it is written | The next query written will forget it, and the leak will be silent — the base query enforces it once |
| The tenant id can come from the request body, it is simpler | A client who can name their tenant can name someone else's — the id comes from the authenticated context, never the client |
| A 403 is fine for another tenant's record | A 403 confirms the record exists; a 404 does not — the difference is what an attacker learns |
| Leak tests can wait until the feature is built | The leak is built in with the first unscoped query; the tests must exist before the queries do |

## Red flags

- A tenant-owned table has no `tenant_id` column.
- The tenant id is taken from a client-supplied field.
- A query bypasses the base query with a raw query that was never reviewed.
- An unlisted cross-tenant exception exists in the code.
- A background job touches tenant data without a `tenant_id` in its payload.
- The leak tests do not run on changes to tenant-owned tables.

## Golden run

- **Input:** the lending feature serves two tenants — Dhaka Microfinance (`tn-dhk`) and Chattogram Credit (`tn-ctg`) — sharing the `loans` table; loan `ln-8841` belongs to `tn-dhk`, loan `ln-9107` belongs to `tn-ctg`, and a user of `tn-ctg` requests `ln-8841` by id.
- **Expected output:** a multi-tenant spec naming `tenant_id` on `loans` and `payments`, the base-query filter, no exceptions, and leak tests proving the `tn-ctg` user gets 404 for `ln-8841`, sees zero `tn-dhk` rows in their list, and finds no `tn-dhk` matches in search.
- **Pass criteria:** every tenant-owned table carries `tenant_id`, the filter is enforced in the base query, the cross-tenant request returns 404, and all four leak tests pass with seeded data in both tenants.
- **Cost:** low — one spec and four leak tests, local only, no external calls.
- **Context:** ~1714 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The tenant is defined, including whether a user can belong to more than one.
- [ ] The separation model is chosen with its reason, and every tenant-owned table carries `tenant_id`.
- [ ] The `tenant_id` comes from the authenticated context, never from the client.
- [ ] The filter is enforced in the repository base query, and raw-query bypasses are reviewed.
- [ ] Cross-tenant exceptions are listed by name, or stated as none.
- [ ] Shared data carries no tenant rows.
- [ ] All four leak tests pass with seeded data in both tenants.
- [ ] The incident rule names the security lead as the first call on a suspected leak.
