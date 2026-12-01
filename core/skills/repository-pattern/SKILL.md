---
name: repository-pattern
description: Build one repository — the queries, the mapping, and the boundary — so services never talk to the database directly; use it when a service needs data access in one place.
invoked-by: model
cost: medium
---

## Purpose

When services run their own queries, the same table is read five different ways, the same row is mapped five different ways, and a schema change becomes a hunt through every service. This skill builds exactly one repository in one run — one class or module that owns the queries for one aggregate, maps rows to domain objects, and is the only place that touches the database for that aggregate. Every service that needs that data goes through the repository, and no service writes SQL, calls the database client, or reaches into a table on its own.

That boundary is what makes this skill different from service-layer: the repository holds data access — the queries, the mapping, and where the database ends — while service-layer holds the business rules that decide what the data means and what should happen next. A repository never decides whether a loan may be approved or a payment is late; it only fetches, saves, and maps, and hands clean objects to the service that decides.

One repository covers one aggregate in one run — users, loans, or payments, never all three at once. A repository that grows to cover the whole database is the same scattered access it was meant to replace, wearing one name.

## Inputs

- The approved spec, with the aggregate the repository covers and the operations it must support.
- The data model for that aggregate: its fields, its relations, and what "one record" means.
- The database schema and the project's database client or query layer.
- The service that will call the repository, and the calls it needs to make.
- The query patterns the service needs: lookups by id, lists, filters, and any ordering or paging.
- The project's logging and error conventions, so database failures are reported the same way everywhere.

## Steps

1. Read the spec for the aggregate. Note every operation the service needs — find by id, list, create, update, delete — and nothing the service does not need. If an operation is missing from the spec, stop and raise it; do not invent a query the service never asked for.
2. Define the repository interface in one place: one method per operation, with plain inputs and domain objects out. The interface names what the service asks for, never how the database stores it.
3. Implement the queries behind the interface, one method at a time, using the project's database client. Keep every query inside the repository; no query, table name, or raw SQL lives outside it.
4. Map rows to domain objects at the boundary, in the repository only. The service receives objects with the fields it uses, in the shapes it expects, and never sees a raw row, a column name, or a database null it has to interpret.
5. Keep writes honest: a create or update saves exactly the fields the method was given, returns the saved object, and never silently drops a field or writes a default the caller did not ask for.
6. Decide the transaction rule and write it down: whether each method runs in its own transaction or the caller owns the transaction, and what happens when one step of a multi-step write fails.
7. Translate database failures at the boundary into the project's error shape — a missing record becomes "not found", a duplicate becomes a conflict — and never leak a driver error, a constraint name, or a SQL fragment to the service.
8. Write the tests: each method returns the right object for good input, returns not-found for a missing id, maps every field correctly, and a write followed by a read returns what was written. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the repository to code-review with the interface, the transaction rule, and the test results attached. Do not merge, and do not build the next repository, until the review verdict is in.

## Outputs

- One repository: interface, implementation, and mapping, in one place.
- A written list of the operations it supports, and nothing more.
- Domain objects at the boundary; no raw rows or column names leave the repository.
- A written transaction rule for single and multi-step writes.
- Database failures translated into the project's error shape at the boundary.
- Passing tests for every method, including not-found and write-then-read cases.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The service can run this one query itself, it is only one line | One line becomes ten, and a schema change becomes a hunt through every service |
| Mapping can happen in the service, the row is almost the right shape | "Almost" is where the service starts knowing column names, and the boundary is gone |
| The repository can cover loans and payments together, they are related | Related is not one aggregate; a repository for everything is scattered access with one name |
| A driver error is fine to pass through, the service can read it | The service then depends on the driver, and swapping the database breaks the service |
| Tests can use the real database only, mocks prove nothing | A test that needs a live database is not run; a repository with no fast test is untested |

## Red flags

- A service imports the database client or writes SQL outside the repository.
- A raw row, a column name, or a driver error reaches a service.
- The repository decides a business rule, such as whether a loan may be approved.
- One repository covers two aggregates, or the whole database.
- A write silently drops a field or writes a default the caller did not ask for.
- A multi-step write has no stated transaction rule.
- The repository was added without a test for the not-found case.

## Golden run

- **Input:** the spec asks for a LoanRepository for a loans API with users, loans, and payments: find a loan by id, list loans for one user, and record a payment against a loan.
- **Expected output:** a repository interface with those three methods, queries and row-to-object mapping inside the repository only, a written transaction rule for recording a payment, database failures translated to not-found and conflict errors, and tests covering find, list, record, not-found, and write-then-read.
- **Pass criteria:** every test passes, lint and type checks pass, no service in the codebase imports the database client or writes SQL, and a write followed by a read returns exactly what was written.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1985 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The repository is defined in one place, with one method per operation the service needs.
- [ ] Every query for the aggregate lives inside the repository; no service writes SQL.
- [ ] Rows are mapped to domain objects at the boundary; no raw row leaves the repository.
- [ ] Writes save exactly the fields given and return the saved object.
- [ ] The transaction rule is written down for single and multi-step writes.
- [ ] Database failures are translated into the project's error shape at the boundary.
- [ ] The repository holds no business rule; decisions live in the service.
- [ ] Tests cover every method, including not-found and write-then-read, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The repository has been handed to code-review and not merged before its verdict.
