# Threat model: saas-starter

## Assets

- Member accounts — login credentials for alice, bob, and admin (dev-only example values).
- Orders — who bought which plan, owned per member.
- Admin user list — usernames and roles.

## Actors

- Member (alice, bob): signs in, sees only their own orders.
- Admin: sees all orders and the user list.
- Attacker: tries to read orders or admin routes without signing in, or as the wrong member.

## Entry points

- POST /api/login — username and password in the body.
- GET /api/me, /api/dashboard, /api/orders — Bearer token required.
- GET /api/admin/users — Bearer token plus admin role required.
- GET /api/orders/:id — Bearer token plus ownership or admin role required.
- POST /api/orders — Bearer token required; item validated.
- GET /api/search?q= — Bearer token required; the query is literal text.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Unauthenticated read of orders or admin routes | Every protected route returns 401 without a token; the pentest proves it | — |
| Member reads another member's order | Ownership check on every order read; admin bypass only | — |
| Member reaches admin routes | Role check on every admin route; plain members get 403 | — |
| Token stolen from the browser | HttpOnly cookie, SameSite=Lax, token tied to the session secret | — |
| Injection through the search box | The query is a literal substring match; no query language, no eval | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
