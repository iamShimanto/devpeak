# Threat model: dashboard

## Assets

- Widgets — per-user panels, including a billing widget.
- Audit log — who did what, admin-only.
- Member accounts — login credentials for alice, bob, and admin (dev-only example values).

## Actors

- Member (alice, bob): signs in, sees only their own widgets.
- Admin: sees every widget including billing, and the audit log.
- Attacker: tries to read another member's widget, reach the billing widget, or read the audit log without signing in.

## Entry points

- GET / — the shell page (public); /app.js — the frontend script (public).
- POST /api/login — username and password in the body.
- GET /api/widgets, POST /api/widgets — Bearer token required.
- GET /api/widgets/:id — Bearer token plus owner or admin role required; billing needs admin.
- GET /api/audit — Bearer token plus admin role required.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Member reads another member's widget | Ownership check on every widget read; the pentest proves it | — |
| Member reaches the billing widget | Billing widgets are admin-only at the list and at the single read | — |
| Member reads the audit log | Admin role check on the audit route; plain members get 403 | — |
| Token kept where scripts can read it | The frontend keeps the token in a variable, never in storage | — |
| Markup smuggled through a widget title | The frontend renders titles with textContent, never as markup | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
