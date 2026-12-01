<!--
When to use: when one resource needs the standard create, read, update, and delete operations behind a single base path.
When not to use: for a search, an action, or a webhook — use the search-endpoint, api-endpoint, or webhook-endpoint template instead.
-->

# CRUD endpoint set: <Resource>

This spec defines the five operations for one `<Resource>` — create, read one, list, update, and delete — including shapes, validation, and error cases.

## Base path and operations

- Base path: `/api/<resources>`; single item: `/api/<resources>/<id>`.
- `POST /api/<resources>` creates one item; `GET /api/<resources>/<id>` reads one.
- `GET /api/<resources>` lists items (see pagination-spec and filter-spec for the list rules).
- `PATCH /api/<resources>/<id>` updates only the fields sent; `DELETE /api/<resources>/<id>` removes one item.
- `<id>` is a `<id-format>`; an id that does not match that format is a `400`, never a `404`.

## Request and response shapes

- Create body: `<create-fields>`; the server sets `<server-set-fields>` and the client must never send them.
- Read and update responses return the full `<Resource>` shape: `<response-fields>`.
- Create returns `201` with the created item; read and update return `200`; delete returns `204` with no body.
- List responses wrap items in `<list-envelope>`; never return a bare array at the top level.

## Validation

- Required on create: `<required-create-fields>`; missing or empty values return `400` with one error per field.
- `<field>` must be `<rule, e.g. 3–80 characters, unique per <scope>>`; a duplicate returns `409`.
- Unknown fields are rejected with `400` — silently dropping them hides client bugs.
- Update validates only the fields present, using the same rules as create.

## Authorisation and ownership

- Who may call each operation: `<role-or-owner-rule>`.
- A caller who may not see an item gets `404`, not `403`, so item existence is not leaked.
- Delete is allowed only for `<who-may-delete>`; anything else returns `404` as above.

## Error cases

- `400` validation failed; `401` not signed in; `404` id not found or not visible to the caller.
- `409` a uniqueness rule was broken; `422` the shape is valid but the state forbids it, e.g. `<example>`.
- `500` never exposes a stack trace or database message; log the detail, return a safe message.
- Every error follows the error-response template for this API.

## Tests to write

- One test per operation on the happy path, plus one per validation rule and one per error case above.
- Test that update leaves untouched fields unchanged, and that delete of a missing id returns `404`.
- Test that a caller cannot read, update, or delete another owner's item.
