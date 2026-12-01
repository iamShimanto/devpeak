# mobile-app

A loans app for a phone: a loans list, a loan detail screen, and an
add-loan screen. The screens are written-only — no React Native
toolchain is on this machine — but the logic they depend on is real
and executed: an offline queue and deep-link routing. It
demonstrates mobile-screen, offline-sync, deep-links, and
threat-model.

## Built with

- Skills: mobile-screen, offline-sync, deep-links, threat-model, mobile-testing.
- Commands: /screen, /offline, /shield, /threat.

## Run

```bash
node --test App.test.js offline-queue.test.js deep-links.test.js
python3 ../../scripts/peak_security.py review --example mobile-app
```

## Data

Holds loans (title, amount) the user creates.
Loans created offline sit in a queue on the device and sync in order
when the connection returns; a failed item stays queued and is
retried. There is no server in this example — the queue drains
against whatever send function the app wires in. Data is deleted by
removing the loan from the app; queued items are deleted by clearing
the queue.

## Security notes

- Loans are validated before they enter the queue: title 1–120
  characters, amount a positive integer.
- Deep links only land on named screens; unknown schemes, unknown
  screens, and a loan link without an id all fall back to the list.
- The screens render loan titles as text, never as markup.
- No secrets live in the app; a real app authenticates against a
  server and never stores a token in plain storage.

## What ran vs written-only

- Ran here: `node --test` (13 tests: 4 offline queue, 6 deep links,
  3 screen definitions).
- Written-only: App.js itself — the screens were not rendered, because
  no React Native toolchain is on this machine.
