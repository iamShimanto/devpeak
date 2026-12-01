# Threat model: ecommerce

## Assets

- Orders — who bought what, and for how much.
- Member accounts — login credentials for alice, bob, and admin (dev-only example values).
- Product prices — the server's own price list.

## Actors

- Buyer (alice, bob): signs in, checks out, sees only their own orders.
- Admin: sees all orders.
- Attacker: tries to pay less than the price, read another buyer's order, or check out without signing in.

## Entry points

- GET /api/products, GET /api/products/:id — public.
- POST /api/login — username and password in the body.
- POST /api/checkout — Bearer token required; items validated, total computed on the server.
- GET /api/orders, GET /api/orders/:id — Bearer token plus ownership or admin role required.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Buyer pays less by sending a fake total | The total is computed from the server's own prices; client-sent prices and totals are never read; the pentest proves it | — |
| Unauthenticated checkout | Checkout returns 401 without a token; the pentest proves it | — |
| Buyer reads another buyer's order | Ownership check on every order read; admin bypass only | — |
| Bad quantities or unknown products | Quantities capped at 10 per line; unknown products refused with 400 | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
