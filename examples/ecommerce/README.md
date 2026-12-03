# E-commerce

Products, cart checkout, and orders. The total is always computed on the
server from its own prices — a price or total sent by the client is never
read. It demonstrates the crud-module and build-api skills.

## Run it

```bash
node server.js          # listens on port 37103 by default (set PORT to change it)
curl -s http://127.0.0.1:37103/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 6 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the shop server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds buyer usernames and their orders (items and totals). Orders are kept
only in memory while the server runs; nothing is written to disk. Everything
is deleted when the server stops. No payment data is handled here at all.
