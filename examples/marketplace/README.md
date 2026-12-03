# Marketplace

Listings with a purchase state machine: listed, reserved, sold. Only the
buyer who reserved can complete a purchase, and a sold listing cannot be
bought again. It demonstrates the crud-module and state-setup skills.

## Run it

```bash
node server.js          # listens on port 37108 by default (set PORT to change it)
curl -s http://127.0.0.1:37108/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 6 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the marketplace server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds listings — seller, title, price, state, and buyer. Listings are kept
only in memory while the server runs; nothing is written to disk. Everything
is deleted when the server stops. No payment data is handled here at all.
