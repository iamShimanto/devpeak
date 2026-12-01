---
name: laravel-setup
description: Set up one Laravel feature the standard way — routes, controller, service, models, and migration — with a test; use it when the spec calls for a feature in Laravel.
invoked-by: model
cost: medium
---

## Purpose

A Laravel feature is a route, a thin controller, a service that owns the rules, and the models and migration behind it — and if any of those is missing, the feature is half built. This skill builds exactly one feature per run: its routes, its service, its models, and its migration, with a test that proves it behaves. If the spec lists three features, run it three times.

Where this skill overlaps with crud-module, it does not repeat it: crud-module owns the generic CRUD shape, and this skill owns the Laravel shape around it — the routes, the Eloquent queries, the service layer, and the migration. One run may call on both, but each owns its own part.

## Inputs

- The approved spec section for this feature: what it does, what data it needs, and what the user can do.
- The data model the feature builds on, or the data it needs if no model exists yet.
- The project's existing services, models, and conventions, so the new feature fits the service instead of inventing its own.
- The API contract for the feature, if it exposes routes.

## Steps

1. Read the spec section for the feature. Note what it does, what data it needs, and what happens when the data fails or the input is invalid. If the purpose or the data source is unclear, stop and raise it — do not invent a service shape.
2. Decide the routes: what each route does, what it validates, and what it returns — from the shared error shape, never an invented one.
3. Write the migration first, forward-only, and test it on a copy of the database before it runs anywhere real. Never edit a migration that has already run.
4. Build the models with their relations, and write the queries with eager loading where a list would otherwise fire one query per row.
5. Write the service that owns the business rules. Controllers are thin: they validate, call a service, and return. A controller that holds business rules is a rule nobody can reuse or test.
6. Put background work in a queue job with a retry policy and a visible failure, following the laravel-queues skill, whenever the work does not need to finish before the user gets an answer.
7. Write the test for the feature, as the php-laravel-testing-specialist defines 'tested': the success case, the validation failures, each error case in the contract, and a query-count test for every list view. Run it against the test database, never the development database.
8. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
9. Hand the feature to code-review with the spec section, the migration, and the test results attached. Do not merge, and do not start the next feature, until the review verdict is in.

## Outputs

- One complete feature: its routes, controller, service, models, and migration.
- A migration that runs forward-only and was tested on a copy first.
- A test covering the routes, the service, and the query count, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The controller can hold the rules, it is faster | A controller that holds business rules is a rule nobody can reuse or test |
| The list works with ten rows, it does not need a query-count test | It works with ten rows in development and falls over with ten thousand in production |
| The migration can be edited, it has only run locally | An edited migration makes two databases disagree about their own history |
| Background work can run in the request, the user will wait | A slow request is a user-facing bug — background work goes in a queue job |

## Red flags

- A controller holds business rules.
- A list view fires one query per row.
- A migration was edited after it ran.
- A route returns an error shape that is not the project's shared one.
- Background work runs in the request instead of a queue job.
- Tests run against the development database instead of the test database.

## Golden run

- **Brief/input:** the spec asks for a feature that lists items with pagination, creates an item with validation, and shows a 404 for a missing item — with the list query-counted.
- **Expected output shape:** routes, a thin controller, a service, models with eager loading, a forward-only migration tested on a copy, and a test covering success, validation failure, 404, and the list query count.
- **Pass criteria:** the routes behave, the list fires a bounded number of queries, validation failures return the shared error shape, and all tests pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1389 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The feature matches the spec: the right routes, the right data, the right actions.
- [ ] Controllers are thin; business rules live in services.
- [ ] The migration is forward-only and was tested on a copy first.
- [ ] List views eager-load and carry a query-count test.
- [ ] Validation failures return the shared error shape.
- [ ] The feature's test covers success, validation, and each error case, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The feature has been handed to code-review and not merged before its verdict.
