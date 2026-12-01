<!--
When to use: when a project needs seed data defined — what is seeded, in which environment, and who owns each row.
When not to use: do not use it to dump production data into staging, and never seed real user data or real secrets anywhere but production.
-->

# Seed data plan: <Project name>

This plan defines the seed data for <project> — what exists after a fresh setup, and what must never exist outside production.

## Environments

| Environment | Seed set | Purpose |
| ----------- | -------- | ------- |
| Development | <e.g. full demo set> | <A developer can run every feature locally> |
| Test | <e.g. minimal fixtures> | <Tests start from a known, small state> |
| Staging | <e.g. demo set, no real users> | <Demos and acceptance checks> |
| Production | <e.g. lookup rows only> | <Only the rows the app cannot run without> |

## What is seeded

- `<seed file or script>` — <what it creates, e.g. 3 demo users, 12 sample items>.
- `<seed file or script>` — <what it creates>.
- Lookup data seeded everywhere: <e.g. countries, roles, plan tiers> — these are part of the app, not demo data.

## Demo data

- Demo users: <e.g. `demo@<domain>` with role `<role>`> — password is set by the developer, never committed.
- Demo content: <what it shows, and why it exercises the main flows>.
- Demo data is clearly marked: <e.g. names prefixed `Demo`, emails on `<example.com>`>.

## What must never be seeded in production

- No demo users, no sample content, no test orders — production starts empty except lookup rows.
- No real user data copied from another environment.
- No secrets, API keys, or tokens in any seed file; seed scripts read them from the environment.

## Idempotency

- Every seed script is safe to run twice: it upserts by <natural key> instead of inserting blindly.
- Running seeds twice must not duplicate rows or break foreign keys.

## Order and dependencies

1. <First: lookup rows the rest depends on>
2. <Then: users and organisations>
3. <Then: content that references them>
4. <Last: anything derived, e.g. counters or search indexes>

## Verification

- After seeding, run: `<command, e.g. npm run seed:check>` — it reports row counts per table.
- Expected counts: <table> `<n>` rows, <table> `<n>` rows.
- A fresh developer setup is verified when <the smoke test or login> passes on seeded data alone.
