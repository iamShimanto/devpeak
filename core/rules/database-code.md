# Database code

These rules apply to every migration, query, index, and repository in the project. The repository is the single doorway to the database: everything else in the codebase reaches data through it, and nothing else touches the database at all.

## PostgreSQL for heavy read/write

- Projects with heavy read/write load use PostgreSQL from the start. Lighter stores are only for light, single-writer workloads.
- Why: moving a database under a running product is the most expensive migration there is. Picking the store that fits the expected load at the start costs nothing by comparison.
- Judge the expected read/write volume at scoping time, not after the first slow page. If the load is genuinely uncertain, choose the stronger store.

## Migrations are forward-only

- Schema changes ship as migrations, in order, and migrations only move forward. A bad migration is fixed by a new migration, never by editing an old one that has already run.
- Why: every environment — local, staging, production — must be able to replay the same history and land on the same schema. Editing history breaks that guarantee silently.
- Make a migration re-runnable where possible: guard with "if not exists" so a partial run can be safely retried instead of leaving the database half-changed.
- A migration that needs data backfilled says so, and the backfill runs in the same change, not as a manual step someone has to remember.

## The repository is the only doorway

- The repository is the only place that talks to the database. Routes never query it, services never build SQL, and pages never reach past the service.
- Why: one doorway means one place to fix a slow query, one place to change a table, and one place to audit what the application actually reads and writes.
- A repository function does one database operation and returns plain data. It never builds HTTP responses and never decides who is allowed to do what — those are the route's and the service's jobs.

## Queries are parameterised, never concatenated

- No SQL is ever built by string concatenation, in any file, for any reason. Every value in a query is a parameter.
- Why: a concatenated value is an injection hole waiting for the one input nobody expected. Parameterised queries remove the whole class of bug at zero cost.
- The same rule covers identifiers and filters built from user choices: validate the choice against an allowed list first, then use it — never paste it into the query.

## Indexes for queried columns

- Every column used in a filter, a join, or an ordering gets an index — added in the same change as the query that needs it, not as a later optimisation.
- Why: a query without an index scans the whole table, which is fast at a hundred rows and a full outage at a million. The index is part of the feature, not a performance tweak.
- Review the index list when a query changes: a new filter on an unindexed column is a regression in disguise, and an index nobody's query uses is dead weight to drop.

## Keep data honest

- Required fields are required in the schema, not just in the application. Uniqueness that matters is a constraint in the database, not a check the code hopes runs first.
- Why: the database is the last line of defence. Application checks can be skipped, raced, or forgotten; a constraint cannot.
- Never store a value the application has to re-derive to trust — store the fact, and derive the rest. Duplicated truth drifts apart, and then no copy can be believed.
