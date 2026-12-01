# API code

These rules apply to every API route and service in the project. The contract comes first: the route is a thin translation layer between HTTP and the service, and the service holds the rules. Nothing here overrides the coding standards or the security baseline — it adds the API-specific shape of them.

## Contract first

- The API contract is written before the route: the endpoint, its inputs, its outputs, and its error cases. A builder who has to guess the shape of a response will guess differently from the page that consumes it.
- Why: the contract is the agreement between the frontend and the backend. Changing it after both sides are built costs twice.
- If the spec and the contract disagree, stop and raise it. Building on a contradiction produces an API the review has to reject.

## Thin routes

- A route validates the request, calls the service, and returns the response. That is all it does.
- Why: logic in a route cannot be reused, cannot be tested without HTTP, and cannot be called from anywhere else. The service is where rules live, so they can be tested and reused.
- A route never calls the database directly. All data access goes through the repository, reached via the service.

## Validation at the boundary

- All input is validated at the boundary, in the schema, before it reaches the service. A request that fails validation never reaches business logic.
- Why: validation in one place means one rule to check and one place to fix. The same check repeated in the route and the service will drift apart.
- Validate everything the client sends: body, query, and path parameters. Never trust an identifier from the URL more than one from the body.

## Status codes

- Use the codes the client can rely on: 201 for a create, 200 for a read or an update, 204 for a delete, 400 for invalid input, 404 for a missing record, 401 for unauthenticated, 403 for forbidden, 500 for a server failure the client cannot fix.
- Why: status codes are the first thing a client reads. A create that returns 200 trains every consumer to ignore the code entirely, and then real errors get ignored too.
- Do not invent new codes for cases the standard ones already cover. If a case does not fit any code, the endpoint's design is wrong, not the code list.
- A 204 delete returns no body. A client that must confirm the delete reads the status code, not a body that is not there.

## Error shape

- Every error response has the same shape: a stable machine-readable code, a short human-readable message, and — for validation failures — which field failed and why.
- Why: a client that can parse errors can show the user what went wrong next to the right field. A client that gets a different shape per endpoint can do neither.
- Never leak internals in an error: no stack traces, no query text, no internal names in a response the client can see.

## Queries are parameterised, always

- Every database query uses parameterised values. No user input is ever concatenated into a query string, in any layer, for any reason.
- Why: string-built queries are the oldest injection hole in the field, and "this input is trusted" is a claim, not a guarantee.
- The repository is the only place that talks to the database, and it is the only place a query is written.
