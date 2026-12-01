---
name: graphql-api
description: Build one GraphQL API — the schema, the resolvers, and the error shape — so clients ask for exactly the fields they need; use it when the spec calls for GraphQL instead of REST.
invoked-by: model
cost: medium
---

## Purpose

Some clients need a little of a loan and a lot of its payments, others need the loan and its user and nothing else, and a fixed REST shape gives both of them the wrong fields. This skill builds exactly one GraphQL API in one run — one schema, its resolvers, and its error shape — so a client asks for exactly the fields it needs and gets exactly those fields back. The schema is the contract, the resolvers fetch only what was asked for, and errors come back in one shape the client can handle.

That GraphQL contract is what makes this skill different from build-api: build-api is contract-first REST — one endpoint, one fixed request and response shape, per operation — while graphql-api is the GraphQL schema and resolvers, where one endpoint serves many shapes and the client chooses the fields. A REST endpoint that returns everything "just in case" is not GraphQL, and a GraphQL schema that mirrors one REST response per query is REST wearing a schema.

One API covers one domain in one run — the loans domain, with its types, queries, and mutations, never every domain at once. A schema that grows to cover the whole product in one run cannot be reviewed, tested, or changed safely.

## Inputs

- The approved spec, with the types, queries, and mutations the API must offer.
- The data model for the domain: its entities, their fields, and their relations.
- The services or repositories the resolvers will call, and what each one returns.
- The project's GraphQL setup: the server, the schema location, and how it is served.
- The auth rules: who may ask for what, and what a field costs to check.
- The project's logging and error conventions, so GraphQL errors are reported the same way everywhere.

## Steps

1. Read the spec for the API. Note every type, query, and mutation, with its fields and arguments. If any of those are missing, stop and raise it — do not invent a field the client never asked for.
2. Define the schema in one place: types with their fields, queries with their arguments, mutations with their inputs and results. The schema names what the client may ask for, never how the database stores it.
3. Write one resolver per field that needs one, and keep each resolver small: it calls a service or repository, returns what was asked for, and fetches nothing the query did not ask for.
4. Guard the relations: a list that asks for a related list must not run one query per item. Batch or join the related fetch, and write down which relations are batched, so a list of loans does not become a hundred queries.
5. Apply auth at the field and the query, not only at the door: a client may ask for a loan it does not own, and the resolver must refuse that field, not return it and hope the client ignores it.
6. Decide the error shape and write it down: what a client gets for a bad argument, a missing record, and a refused field — one shape, with a code the client can act on, never a stack trace and never a different shape per resolver.
7. Keep mutations honest: a mutation validates its input, does its one change, and returns the changed object with the fields the client asked for — never a bare success flag, and never a change the client did not ask for.
8. Write the tests: each query returns exactly the fields asked for, each mutation changes exactly what it was given, a refused field is refused, a missing record returns the stated error shape, and a list query runs a bounded number of fetches. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the API to code-review with the schema, the batched relations, the error shape, and the test results attached. Do not merge, and do not add the next domain, until the review verdict is in.

## Outputs

- One schema: types, queries, and mutations, in one place.
- One resolver per field that needs one, fetching only what was asked for.
- A written list of batched relations, so lists do not become one query per item.
- Auth applied at the field and the query, not only at the door.
- A written error shape, with a code per failure, in one shape everywhere.
- Passing tests for queries, mutations, refused fields, missing records, and bounded fetches.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The schema can mirror the database, the fields are the same | The database is not the contract; a schema that mirrors tables leaks storage into every client |
| One query per item is fine, the lists are small | Small lists grow, and a list that works for ten loans times out for a thousand |
| Auth at the door is enough, clients only ask for their own data | Clients ask for what they are given; a resolver that trusts the client leaks another user's loan |
| Each resolver can shape its own errors, they are all different cases | Different shapes per resolver mean the client cannot handle any error without guessing |
| A mutation can return a bare success flag, the client can re-fetch | A re-fetch is a second round trip for data the mutation already had, and a flag hides what changed |

## Red flags

- The schema mirrors the database tables instead of what clients need.
- A resolver fetches fields the query never asked for.
- A list query runs one fetch per item.
- A client can read a record it does not own through a relation.
- Errors come back in a different shape per resolver, or with a stack trace.
- A mutation returns a bare success flag instead of the changed object.
- The API was added without a test for the refused-field case.

## Golden run

- **Input:** the spec asks for a GraphQL API for a loans API with users, loans, and payments: query a loan by id with its user and its payments, and a mutation to record a payment against a loan.
- **Expected output:** a schema with Loan, User, and Payment types, a loan query and a recordPayment mutation, resolvers fetching only the fields asked for, batched payment fetching, auth refusing another user's loan, a written error shape, and tests covering the query, the mutation, a refused loan, a missing loan, and a bounded fetch count for a list.
- **Pass criteria:** every test passes, lint and type checks pass, a query returns exactly the fields asked for, a list of loans runs a bounded number of fetches, and a refused loan returns the stated error shape.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1969 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] The schema is defined in one place, with its types, queries, and mutations.
- [ ] Each resolver fetches only the fields the query asked for.
- [ ] Relations are batched, and the batched list is written down.
- [ ] Auth is applied at the field and the query, not only at the door.
- [ ] The error shape is written down, with a code per failure, in one shape everywhere.
- [ ] Mutations validate input, do one change, and return the changed object.
- [ ] The schema names what clients need, not how the database stores it.
- [ ] Tests cover queries, mutations, refused fields, missing records, and bounded fetches, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The API has been handed to code-review and not merged before its verdict.
