# booking

Time slots that cannot be double-booked. A booking takes a free
slot, and cancelling frees it again. It demonstrates crud-module,
state-setup, threat-model, and pentest-run.

## Built with

- Skills: crud-module, state-setup, threat-model, pentest-run, auth-audit.
- Commands: /crud, /api, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37109)
curl -s http://127.0.0.1:37109/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example booking
```

## Data

Holds bookings (owner, slot, time).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops, or when the owner or an admin cancels
a booking — there is no database in this example.

## Security notes

- Slots are public to read; booking, listing, and cancelling require a Bearer token.
- A slot cannot be double-booked: the second booking gets 409.
- A booking is readable and cancellable only by its owner or an admin.
- Unknown slots are refused with 400.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (7 tests) and the scripted pentest
  (`peak_security.py pentest --example booking`).
- Written-only: nothing in this example.
