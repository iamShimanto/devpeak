<!--
When to use: every time the build-api skill builds a non-CRUD endpoint — copy this scaffold and replace <Endpoint> with the real name.
When not to use: for a plain create/read/update/delete feature (use the module template instead); for a page (use the build-page skill instead).
-->

# API endpoint scaffold: <Endpoint>

This is a scaffold, not working code. Replace every `<Endpoint>` placeholder with the endpoint's real name, fill in each TODO, and delete the guidance notes as you go. The build-api skill walks through these layers in order: contract, schema, service, route, test.

> Note: if the project runs `.ts` directly under Node's type stripping, use only erasable TypeScript — no parameter properties, enums, or namespaces. Node rejects those at load time even though `tsc` accepts them.

## Contract — contract.md

```md
<!-- TODO: write the contract before any code. -->
<!-- - Method and path: <METHOD> /api/<endpoint> -->
<!-- - Request shape: every field, its type, whether it is required. -->
<!-- - Response shape: every field, its type, and one example response. -->
<!-- - Status codes: success and every error case. -->
<!-- - Error shape: the project's agreed error format, with one example error. -->
<!-- - Versioning note: what happens to existing callers if this contract changes. -->
```

## Layout

```
<endpoint>/
  route.ts        # HTTP only — validates, calls the service, returns a response
  service.ts      # business rules — what must be true, what happens, side effects
  repository.ts   # database only — one function per query (omit if no database access)
  schema.ts       # input validation — types, required fields, rules
  service.test.ts # tests — one per success case, plus validation and error cases
```

## Schema — schema.ts

```ts
// TODO: define the input shape for <Endpoint>.
// - List every field with its type.
// - Mark which fields are required.
// - Write the validation rules: lengths, formats, ranges, allowed values.
// - For a search endpoint: the filters, their defaults, and their limits.
// - A request that fails validation never reaches the service.
```

## Repository — repository.ts

```ts
// TODO: one function per database operation this endpoint needs.
// - Use parameterised queries. Never build SQL by concatenating user input.
// - Return plain data, not HTTP responses.
// - Omit this file entirely if the endpoint needs no database access,
//   and say so in the contract note.
```

## Service — service.ts

```ts
// TODO: the business rules for <Endpoint>.
// - What must be true before the action happens?
// - What does the calculation or action do, in plain order?
// - What happens afterwards — any side effects or follow-up writes?
// - Call the repository for data. Never write SQL here.
// - Never build an HTTP response here.
```

## Route — route.ts

```ts
// TODO: a thin Next.js API route for <Endpoint>.
// - Validate the request against the schema first.
// - Call the service. Do not call the repository or the database directly.
// - Return the contract's status code and shape.
// - Use the project's agreed error shape for every failure,
//   with a safe message for the caller and detail in the logs.
```

## Test — service.test.ts

```ts
// TODO: one test per success case in the contract, plus:
// - one test for each validation failure in the schema,
// - one test for each error case in the contract,
// - no test that only checks the happy path.
```
