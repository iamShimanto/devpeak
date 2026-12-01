# ecommerce

Products, cart checkout, and orders. The total is always computed on
the server from its own prices; a price or total sent by the client
is never read. It demonstrates crud-module, build-api, threat-model,
and pentest-run.

## Built with

- Skills: crud-module, build-api, threat-model, pentest-run, auth-audit.
- Commands: /crud, /api, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37103)
curl -s http://127.0.0.1:37103/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example ecommerce
```

## Data

Holds buyer usernames and their orders (items and totals).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops — there is no database in this example.
No payment data is handled here at all; a real shop adds that behind
its own payment skill, never in this example.

## Security notes

- Products are public; checkout and orders require a Bearer token.
- The total is computed from the server's own prices. A client that
  sends `total: 1` still pays the server's total.
- An order is readable only by its owner or an admin.
- Quantities are capped at 10 per line, and unknown products are refused.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (6 tests) and the scripted pentest
  (`peak_security.py pentest --example ecommerce`).
- Written-only: nothing in this example.
