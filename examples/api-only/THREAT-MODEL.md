# Threat model: api-only

## Assets

- Todos — titles and completion state, owned per member.
- Member accounts — login credentials for alice and bob (dev-only example values).

## Actors

- Member (alice, bob): signs in, manages only their own todos.
- Attacker: tries to read or change todos without signing in, or as the wrong member.

## Entry points

- POST /api/login — username and password in the body.
- GET /api/todos, POST /api/todos — Bearer token required.
- GET /api/todos/:id, PUT /api/todos/:id, DELETE /api/todos/:id — Bearer token plus ownership required.
- GET /api/todos?search= — Bearer token required; the term is literal text.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Unauthenticated read or write of todos | Every route except login and health returns 401 without a token; the pentest proves it | — |
| Member reads or changes another member's todo | Ownership check on every single-todo route | — |
| Markup smuggled in through a title | Titles are refused when they contain angle brackets; the API returns JSON, never HTML | — |
| Injection through the search term | The term is a literal substring match; no query language, no eval | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
