# Threat model: marketplace

## Assets

- Listings — seller, title, price, state, buyer.
- Member accounts — login credentials for alice, bob, carol, and admin (dev-only example values).

## Actors

- Seller (alice, bob, carol): signs in, lists items, changes only their own.
- Buyer (alice, bob, carol): signs in, reserves and completes a purchase.
- Admin: sees all orders.
- Attacker: tries to change another seller's listing, buy a sold item, or buy without signing in.

## Entry points

- GET /api/listings, GET /api/listings/:id — public.
- POST /api/login — username and password in the body.
- POST /api/listings — Bearer token required.
- PUT /api/listings/:id — Bearer token plus seller or admin required.
- POST /api/listings/:id/purchase — Bearer token required; state machine enforced.
- GET /api/orders — Bearer token required; only the buyer's own sold orders.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Member changes another seller's listing | Seller-or-admin check on every change; the pentest proves it | — |
| Double sale of one item | State machine: listed to reserved to sold; any other buyer gets 409; the tests prove the sequence | — |
| Seller buys their own item | The purchase route refuses the seller with 403 | — |
| Unauthenticated purchase | Purchase returns 401 without a token; the pentest proves it | — |
| Price changed after listing | Only the seller can change a price, and only while the item is still listed | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
