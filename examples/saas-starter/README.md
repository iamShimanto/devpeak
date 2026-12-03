# SaaS Starter

A small SaaS backend: login with cookie sessions, a dashboard, admin
routes, and orders with ownership checks. It demonstrates the auth-setup,
auth-audit, and session-audit skills.

## Run it

```bash
node server.js          # listens on port 37101 by default (set PORT to change it)
curl -s http://127.0.0.1:37101/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 9 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the SaaS server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds member usernames, roles, and orders (which plan each member bought).
Everything is kept only in memory while the server runs; nothing is written
to disk. Everything is deleted when the server stops — there is no database
in this example.
