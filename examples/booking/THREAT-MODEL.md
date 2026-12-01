# Threat model: booking

## Assets

- Bookings — who holds which slot, and when.
- Time slots — the three bookable slots.
- Member accounts — login credentials for alice, bob, and admin (dev-only example values).

## Actors

- Member (alice, bob): signs in, books a free slot, cancels only their own bookings.
- Admin: sees all bookings.
- Attacker: tries to book without signing in, take a slot twice, or read and cancel another member's booking.

## Entry points

- GET /api/slots — public.
- POST /api/login — username and password in the body.
- POST /api/bookings — Bearer token required; slot must exist and be free.
- GET /api/bookings, GET /api/bookings/:id — Bearer token plus owner or admin required.
- DELETE /api/bookings/:id — Bearer token plus owner or admin required.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| One slot booked twice | The slot is marked taken on booking; the second booking gets 409; the tests prove the sequence | — |
| Unauthenticated booking | Booking returns 401 without a token; the pentest proves it | — |
| Member reads or cancels another member's booking | Owner-or-admin check on every read and cancel; the pentest proves it | — |
| Booking of a slot that does not exist | Unknown slots are refused with 400; the pentest proves it | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
