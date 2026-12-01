# Threat model: mobile-app

## Assets

- Loans — title and amount the user creates.
- The offline queue — loans waiting to sync.
- Deep links — links from outside the app that open a screen inside it.

## Actors

- Member: signs in, views loans, adds a loan, works offline.
- Attacker: sends a hostile deep link, or a loan title carrying markup.

## Entry points

- Deep links — devpeak-loans://loans, //loan/<id>, //add.
- The add-loan form — title (1–120) and amount (positive integer).
- The offline queue — drains in order when the connection returns.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Hostile deep link opens the wrong screen | Only named screens are routable; unknown schemes, unknown screens, and a loan link without an id all fall back to the list; the tests prove it | — |
| Markup smuggled through a loan title | Titles render as text, never as markup, and are validated to 1–120 characters at enqueue | — |
| Bad loan data enters the queue | Validation rejects a bad loan at enqueue, before it is stored; the tests prove it | — |
| A failed sync loses a loan | A failed item stays queued and is retried; the queue only drops an item after the send reports success; the tests prove it | — |
| Screens not rendered on this machine | App.js is written-only here — no React Native toolchain is on this machine | Accepted: screens are written-only until a device or toolchain run checks them (owner: example maintainer) |
