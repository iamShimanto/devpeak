<!--
When to use: every time the crud-module skill builds a feature — copy this scaffold and replace <Feature> with the real name.
When not to use: for a page (use the build-page skill instead); for a feature that is not create/read/update/delete.
-->

# Module scaffold: <Feature>

This is a scaffold, not working code. Replace every `<Feature>` placeholder with the feature's real name, fill in each TODO, and delete the guidance notes as you go. The crud-module skill walks through these layers in order.

> Note: if the project runs `.ts` directly under Node's type stripping, use only erasable TypeScript — no parameter properties, enums, or namespaces. Node rejects those at load time even though `tsc` accepts them.

## Layout

```
<feature>/
  route.ts        # HTTP only — validates, calls the service, returns a response
  service.ts      # business rules — who may do this, what must be true first
  repository.ts   # database only — one function per query
  schema.ts       # input validation — types, required fields, rules
  service.test.ts # tests — one per operation, plus validation and error cases
```

## Schema — schema.ts

```ts
// TODO: define the input shape for <Feature>.
// - List every field with its type.
// - Mark which fields are required.
// - Write the validation rules: lengths, formats, allowed values.
// - A request that fails validation never reaches the service.
```

## Repository — repository.ts

```ts
// TODO: one function per database operation this feature needs.
// - create<Feature>, get<Feature>ById, list<Feature>s, update<Feature>, delete<Feature> —
//   keep only the operations the spec asks for, delete the rest.
// - Use parameterised queries. Never build SQL by concatenating user input.
// - Return plain data, not HTTP responses.
```

## Service — service.ts

```ts
// TODO: the business rules for <Feature>.
// - Who may perform each operation? Check it here, not in the route.
// - What must be true before the operation happens?
// - What happens afterwards — any side effects, notifications, or follow-up writes?
// - Call the repository for data. Never write SQL here.
```

## Route — route.ts

```ts
// TODO: a thin Next.js API route for <Feature>.
// - Validate the request body against the schema first.
// - Call the service. Do not call the repository or the database directly.
// - Return the right status code: 201 for a create, 200 for a read or update,
//   204 for a delete, 400 for invalid input, 404 for a missing record.
```

## Test — service.test.ts

```ts
// TODO: one test per operation, plus:
// - one test for each validation failure in the schema,
// - one test for the main error case (e.g. updating a record that does not exist),
// - no test that only checks the happy path.
```
