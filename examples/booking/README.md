# Booking

Time slots that cannot be double-booked: a booking takes a free slot,
and cancelling frees it again. It demonstrates the crud-module and
state-setup skills.

## Run it

```bash
node server.js          # listens on port 37109 by default (set PORT to change it)
curl -s http://127.0.0.1:37109/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 7 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the booking server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds bookings — owner, slot, and time. Bookings are kept only in memory
while the server runs; nothing is written to disk. A booking is deleted
when its owner or an admin cancels it, and everything is deleted when
the server stops.
