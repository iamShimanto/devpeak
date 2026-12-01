# marketplace

Listings with a purchase state machine: listed, reserved, sold.
Only the buyer who reserved can complete, and a sold listing cannot
be bought again. It demonstrates crud-module, state-setup,
threat-model, and pentest-run.

## Built with

- Skills: crud-module, state-setup, threat-model, pentest-run, auth-audit.
- Commands: /crud, /api, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37108)
curl -s http://127.0.0.1:37108/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example marketplace
```

## Data

Holds listings (seller, title, price, state, buyer).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops — there is no database in this example.
No payment data is handled here at all.

## Security notes

- Listings are public to read; creating, changing, and buying require a Bearer token.
- Only the seller or an admin can change a listing, and only while it is still listed.
- The seller cannot buy their own item.
- The purchase state machine stops double sales: a reserved listing
  refuses any other buyer with 409, and a sold listing refuses everyone.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (6 tests) and the scripted pentest
  (`peak_security.py pentest --example marketplace`).
- Written-only: nothing in this example.
