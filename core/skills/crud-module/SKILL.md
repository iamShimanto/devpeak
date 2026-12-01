---
name: crud-module
description: Build one CRUD module module-wise — route, service, repository, schema, and test on Next.js + Node with PostgreSQL; use it when the spec calls for a create/read/update/delete feature.
invoked-by: model
cost: medium
---

## Purpose

One feature, one module, built the same way every time. A CRUD module has five layers, each with one job: the route handles HTTP, the service holds the business rules, the repository talks to the database, the schema validates input, and the test proves it works. Keeping those layers separate is what makes the feature easy to change, easy to test, and easy to review. This skill builds exactly one module per run — if the spec lists three modules, run it three times.

The layering is not ceremony; it is where bugs go to die cheaply. Validation lives in the schema, so bad input never reaches business logic. Business rules live in the service, so they can be tested without HTTP. Data access lives in the repository, so a query change touches one file. When a layer does another layer's job, the whole module gets harder to test and harder to trust — the review will catch it, but it is cheaper not to write it that way in the first place.

Follow the project's existing conventions before inventing anything. A module that matches its neighbours is a module the next developer can read without a guide.

Build the layers in the order the template lists them: schema, repository, service, route, test. The order matters — validation first means the service never sees bad input, and the repository before the service means the service has something real to call. Writing the route first tempts you to put logic in it, and logic in a route is the one thing this skill forbids.

## Inputs

- The approved spec, with the module's data model and API contract.
- The module template from core/templates/module.md.
- The project's stack: Next.js API routes, a Node service layer, PostgreSQL.
- The existing codebase, so the new module follows its conventions rather than inventing new ones.
- The naming the spec uses for the feature — the module takes its name from the spec, not from a whim.

## Steps

1. Read the spec section for this module. Note the entity, its fields, the operations needed (create, read, update, delete — or the subset the spec asks for), and the validation rules.
   If the spec and the brief disagree, stop and raise it. Building on a contradiction produces a module the review has to reject.
2. Scaffold the module from the module template: route, service, repository, schema, and test files, with the feature's real name in place of the placeholders. Do not write logic yet.
3. Write the schema first: field types, required fields, and validation rules. A request that fails validation never reaches the service.
   Validation belongs here and only here. Do not re-check the same rules in the route or the service.
4. Write the repository: one function per database operation, using parameterised queries. No raw string concatenation of user input into SQL, ever.
   The repository returns plain data. It never builds HTTP responses and never enforces who is allowed to do what.
5. Write the service: the business rules — who may do this, what must be true before it happens, what side effects follow. The service calls the repository; it never builds SQL itself.
6. Write the route: a thin Next.js API route that validates the request against the schema, calls the service, and returns the right status code and shape. Never call the database directly from a route.
   Status codes matter: 201 for a create, 200 for a read or update, 204 for a delete, 400 for invalid input, 404 for a missing record.
7. Write the tests: one test per operation, plus one for each validation failure and one for the main error case (for example, updating something that does not exist). Tests hit the service and the route, not just the happy path.
8. Run the tests. Fix failures in the code, not by weakening the test. If a test cannot pass without changing the spec, stop and raise it — do not quietly change the contract.
9. Run the project's lint and type checks on the new files, and fix what they flag. A module that passes its tests but fails the type check is not done.
   If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties (`constructor(private repo: ...)`), no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping. Node rejects those at load time even though `tsc` accepts them — the proof run caught exactly this.
10. Hand the module to code-review. Do not merge, and do not start the next module, until the review verdict is in.

## Outputs

- One complete module: route, service, repository, schema, and test, following the template's layering.
- Passing tests for the module, including validation and error cases.
- Passing lint and type checks on the new files.
- A handoff to code-review, with the spec section and the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The route can query the database this once — it's a simple read." | One direct query in a route is the precedent the next ten routes copy; the layering rule has no "simple" exception. |
| "I'll validate in the service instead of the schema." | Validation split across layers means the same rule is checked twice in one place and never in another. |
| "String-building the query is fine, the input is trusted." | Trusted input is a claim, not a guarantee; a parameterised query costs nothing and removes the whole class of bug. |
| "Tests can come after the review." | A module without tests is a promise, not a result — review cannot verify what the tests never proved. |

## Red flags

- A route imports the database client or builds SQL.
- A query is assembled by concatenating user input.
- Validation is duplicated in the route or service instead of living in the schema.
- A test was weakened to make the module pass.
- Layers were built out of order (route first), or the module was merged before review.

## Golden run

- **Input:** a spec section for a Loan module — create, list, update, delete; fields borrower, book, due date; validation: due date required and in the future.
- **Expected output:** route, service, repository, schema, and test; 201 on create, 200 on read/update, 204 on delete, 400 on invalid input, 404 on a missing record; tests pass; lint and type checks pass; handed to code-review.
- **Pass criteria:** every item under Done means checks out, including no direct database call from the route and no concatenated SQL.
- **Cost:** medium — five files plus tests, one review handoff.
- **Context:** ~1938 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] The route, service, repository, schema, and test all exist and follow the template.
- [ ] No route calls the database directly; all data access goes through the repository.
- [ ] No SQL is built by concatenating user input; all queries are parameterised.
- [ ] All user input is validated by the schema before it reaches the service.
- [ ] Tests cover every operation, every validation failure, and the main error case — and they pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec conflicts were raised, not hidden.
- [ ] Layers were built in template order: schema, repository, service, route, test.
- [ ] The module's name comes from the spec, not from a new invention.
- [ ] The module has been handed to code-review and not merged before its verdict.
