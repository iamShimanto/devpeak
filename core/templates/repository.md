<!--
When to use: when one table or aggregate needs its data access written down — the queries, their indexes, and the transaction rules.
When not to use: for business rules — those belong in the service-layer template; for a read that joins many tables, split it or justify it here.
-->

# Repository: <Resource> repository

This spec defines one repository for `<Resource>` — the queries it owns, the indexes they need, and the transaction rules.

## Purpose and boundaries

- This repository owns all data access for `<table-or-tables>` and nothing else.
- It is called only by `<Service>` (and `<other-allowed-caller, if any>`); routes and jobs never import it directly.
- It returns plain data objects in the shape of `<dto-or-model>`; it never returns HTTP responses or framework objects.
- It contains no business rules: if a query needs a "should this be allowed" check, that check lives in the service.

## Queries it owns

- `<methodName>(<inputs>)` — SQL or ORM call: `<query-description>`; returns `<return-shape>`.
- `<methodName>(<inputs>)` — SQL or ORM call: `<query-description>`; returns `<return-shape>`.
- `<methodName>(<inputs>)` — SQL or ORM call: `<query-description>`; returns `<return-shape>`.
- `<methodName>(<inputs>)` — SQL or ORM call: `<query-description>`; returns `<return-shape>`.
- One function per query; a function that serves two callers with different filters is split, not parameterised into confusion.

## Indexes

- `<index-name>` on `<table>(<columns>)` — serves `<query-name>`, because `<reason, e.g. it filters on <column> and sorts by <column>>`.
- `<index-name>` on `<table>(<columns>)` — serves `<query-name>`, because `<reason>`.
- Every query above that filters, sorts, or joins must name its index here; a query with no index is a bug to fix, not a TODO.
- Unique indexes enforce `<uniqueness-rule>`; the service translates the resulting conflict into a `409`.

## Query rules

- All values are parameters, never string-concatenated into SQL; user input never reaches a query unparameterised.
- Queries select only the columns the caller needs; `SELECT *` is not used.
- List queries always carry a `LIMIT` and an `ORDER BY`; an unbounded list query is not allowed.
- A query that returns nothing returns `<empty-value, e.g. null for one row, [] for a list>` — never an exception for "not found" unless the method name says so.

## Transaction rules

- A single method that writes more than one row runs inside one transaction; a failure rolls back all of it.
- Transactions never span a service call to another repository, and never span a network call to an outside service.
- The transaction timeout is `<seconds>`; a transaction that outlives it is rolled back and logged.
- Optimistic locking uses `<version-field>`; a stale write fails with `<error>` and the caller retries or reports a conflict.

## Tests to write

- One test per query against a real test database: happy path, empty result, and the boundary of each filter.
- A test that proves each listed index is used (explain plan) for its query.
- A test that a multi-row write rolls back fully when the second write fails.
