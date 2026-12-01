# Threat model: realtime-chat

## Assets

- Messages — text and authors in one shared room.
- Member accounts — login credentials for alice, bob, and admin (dev-only example values).

## Actors

- Member (alice, bob): signs in, posts, reads the room, removes only their own messages.
- Admin: removes any message.
- Attacker: tries to read or post without signing in, remove another member's message, or smuggle markup into the room.

## Entry points

- POST /api/login — username and password in the body.
- GET /api/messages, POST /api/messages — Bearer token required; text validated.
- DELETE /api/messages/:id — Bearer token plus author or admin role required.
- GET /api/stream — Bearer token required; sends JSON events.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Unauthenticated read, post, or stream | Every route except login and health returns 401 without a token; the pentest proves it | — |
| Member removes another member's message | Author-or-admin check on every removal; the pentest proves it | — |
| Markup smuggled into the room | Messages travel as JSON with an application/json content type; nothing is rendered as HTML | — |
| Oversized message text | Text capped at 500 chars; bodies capped at 100 KB | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
