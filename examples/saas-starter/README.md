# saas-starter

A small SaaS backend: login with cookie sessions, a dashboard, admin
routes, and orders with ownership checks. It demonstrates auth-setup,
auth-audit, session-audit, threat-model, and pentest-run.

## Built with

- Skills: auth-setup, auth-audit, session-audit, threat-model, pentest-run, secrets-audit.
- Commands: /shield, /threat, /pentest-prep, /security-review.

## Run

```bash
node server.js          # listens on PORT (default 37101)
curl -s http://127.0.0.1:37101/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example saas-starter
```

## Data

Holds member usernames, roles, and orders (which plan each member bought).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops — there is no database in this example.

## Security notes

- Every protected route requires a Bearer token; admin routes also require the admin role.
- Orders are readable only by their owner or an admin.
- Login sets an HttpOnly, SameSite=Lax cookie as well as returning the token.
- Credentials are dev-only example values — short, wordy, and labelled. A real deployment reads secrets from the environment and stores hashed passwords.
- The search query is a literal substring match; there is no query language to inject into.

## What ran vs written-only

- Ran here: `node --test test.js` (9 tests) and the scripted pentest
  (`peak_security.py pentest --example saas-starter`).
- Written-only: nothing in this example.
