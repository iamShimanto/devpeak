---
name: connection-pool
description: Set up the database connection pool — its size, its timeouts, and its failure — so the service reuses connections instead of opening one per request; use it when the service talks to the database.
invoked-by: model
cost: medium
---

## Purpose

A service that opens a new database connection per request pays the handshake every time, and under load it opens more than the database can hold. This skill sets up exactly one database connection pool in one run — its size, its timeouts, and its failure behaviour — so the service reuses connections instead of opening one per request. Requests borrow a connection, use it, and hand it back; the pool decides how many may exist at once and what happens when there are none free.

A pool with no size limit is a slow way to take the database down, a pool with no timeouts lets a request wait forever, and a pool whose failure is unhandled turns a database blip into a crash. Every number is chosen from the spec and the database's own limits, written down, and tested under pressure.

This skill owns the connections, not the queries. For the queries themselves — how they are written, how they map rows, and how they stay fast — use the repository-pattern skill instead; this skill goes deeper on the pool itself — how many connections, how long a request waits, what a timeout means, and what happens when the database cannot be reached.

## Inputs

- The approved spec, with the expected load and how long a request may wait for a connection.
- The database: which one it is, its connection limits, and how it is reached.
- The service the pool belongs to, and the queries that will borrow from it.
- The configuration approach, so the pool numbers live in configuration, not in code.
- The logging and alerting, so pool exhaustion has somewhere visible to go.

## Steps

1. Read the spec for the load: how many requests run at once, how long a request may wait, and what the database allows. If the database's own connection limit is unknown, stop and find it — do not size a pool against a number nobody has checked.
2. Choose the pool size and write it down with its reason: large enough for the expected concurrent work, small enough to leave room for other services and the database. The number comes from the load and the limit, not from a default.
3. Create the pool in one place, at service start, with its size, timeouts, and connection settings. Every query borrows from this pool; no query opens its own connection, and no second pool is created for the same database.
4. Set the timeouts and write them down: how long a request waits for a free connection, how long an idle connection may sit before it is closed, and how long a query may run. A timeout nobody writes down is a timeout nobody can tune.
5. Make borrowing safe: a connection is always returned after use, even when the query fails. A connection borrowed and never returned is a leak, and a leak empties the pool one request at a time.
6. Handle failure: when the database cannot be reached, the pool reports it clearly and the service answers with the agreed error instead of hanging or crashing. A failed connection attempt must not retry in a tight loop that hammers the database.
7. Make pool exhaustion visible: when requests wait, the wait is logged with the numbers — how many, how long — and the team can see it where they watch. Exhaustion found by users is exhaustion found too late.
8. Put the numbers in configuration, not in code: size, timeouts, and connection details are read from the environment at start, named in one place. A number baked into code cannot be changed without a deploy.
9. Write the tests: concurrent requests share the pool, a request that cannot get a connection in time fails with the agreed error, a failed query returns its connection, and the service answers cleanly when the database is unreachable. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
10. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Hand the pool to code-review with the size, timeouts, failure behaviour, and test results attached. Do not merge, and do not add the next query, until the review verdict is in.

## Outputs

- One connection pool, created once at service start.
- A written pool size, with its reason, from the load and the limit.
- Written timeouts: wait for a connection, idle close, and query stop.
- Safe borrowing: every connection is returned, even on failure.
- Failure behaviour: a clear error when the database is unreachable.
- Visible exhaustion: waiting requests are logged.
- Passing tests for the pool, including sharing, timeout, return-on-failure, and unreachable database.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| One connection per request is simpler, the pool can come later | One connection per request is a handshake per request, and under load it exceeds what the database allows |
| The default size is fine, it does not need choosing | A default chosen for another load is a guess; a pool sized by guess exhausts or starves |
| Timeouts can stay unset, a slow request will finish eventually | A request with no timeout waits forever, and every waiter behind it waits too |
| A failed query returning its connection is a detail | A connection kept after a failure is a leak, and leaks empty the pool one request at a time |

## Red flags

- A query opens its own connection instead of borrowing from the pool.
- Two pools exist for the same database in one service.
- The pool size is a default nobody chose, or larger than the database allows.
- A request can wait forever for a free connection.
- A failed query keeps its connection instead of returning it.
- The pool was added without a test for exhaustion or for an unreachable database.

## Golden run

- **Input:** the spec asks for a pool for the loans API: loan applications and payments, the database allows 20 connections, a request may wait at most 5 seconds; a failed payment query must return its connection, and the service must answer cleanly when the database is down.
- **Expected output:** one pool at start, sized below the database limit with its reason written down, a 5-second wait timeout plus idle and query timeouts, safe borrowing with return on failure, a clear error when the database is unreachable, visible logging when requests wait, numbers in configuration, and tests covering sharing, timeout, return-on-failure, and an unreachable database.
- **Pass criteria:** every test passes, lint and type checks pass, concurrent requests share the pool, a request that waits past 5 seconds fails with the agreed error, a failed query returns its connection, and the service answers cleanly with the database down.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~2000 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The pool is created once, at service start, and every query borrows from it.
- [ ] The pool size is written down with its reason, within the database's limit.
- [ ] The wait, idle, and query timeouts are written down.
- [ ] Every borrowed connection is returned, even on failure.
- [ ] An unreachable database produces a clear error, not a hang or a crash.
- [ ] Pool exhaustion is logged with waiting counts.
- [ ] Pool numbers live in configuration, not in code.
- [ ] Tests cover sharing, timeout, return-on-failure, and unreachable database, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The pool has been handed to code-review and not merged before its verdict.
