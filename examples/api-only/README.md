# API Only

A JSON-only API for todos — validation and ownership checks, no HTML at
all. It demonstrates the build-api, contract-test, input-validation-audit,
and auth-audit skills.

## Run it

```bash
node server.js          # listens on port 37102 by default (set PORT to change it)
curl -s http://127.0.0.1:37102/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 7 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the todos API server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds todo titles, their owners, and who completed what. Everything is
kept only in memory while the server runs; nothing is written to disk.
A todo is deleted when its owner removes it, and everything is deleted
when the server stops.
