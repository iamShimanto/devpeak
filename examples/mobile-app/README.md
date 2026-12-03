# Mobile App

A loans app for a phone: a loans list, a loan detail screen, and an
add-loan screen. The screens are written definitions — no React Native
toolchain is available here, so they are not rendered — but the logic
they depend on is real and executed: an offline queue and deep-link
routing. It demonstrates the mobile-screen, offline-sync, and
deep-links skills.

## Run it

```bash
node --test App.test.js offline-queue.test.js deep-links.test.js   # 13 tests
```

There is no server in this example. The screens in `App.js` are not
rendered here; only the queue and deep-link logic runs under Node.

## What is inside

- `App.js` — the three screens (written, not rendered here).
- `offline-queue.js` — the offline queue: loans queue in order and drain when the connection returns.
- `deep-links.js` — deep-link routing to named screens.
- `App.test.js`, `offline-queue.test.js`, `deep-links.test.js` — the checks.
- `package.json` — `test` script (no `start` — there is no server).
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds loans (title, amount) the user creates. A loan created offline is
kept in the queue in memory on the device until it syncs; there is no
server and no on-device store in this example. A queued loan is deleted
once it has been sent, and everything in the queue is deleted when the
app restarts.
