# Threat model: portfolio

## Assets

- The page itself — the designer's public work and contact email.

## Actors

- Visitor: reads the page, follows the work links, sends an email.
- Attacker: loads the page from a hostile frame, or harvests the public email address.

## Entry points

- GET / — the page (public).
- GET /styles.css — the stylesheet (public).
- GET /app.js — the frontend script (public).
- The contact email link — opens the visitor's mail app.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Page loaded in a hostile frame | Serve with X-Frame-Options or frame-ancestors (the hosting setup must add these; a static file cannot set them itself) | Accepted: headers depend on the host and are not part of this example (owner: example maintainer) |
| Public email address harvested for spam | The email is shown as a plain link on purpose; a real portfolio may use a contact form instead | Accepted: the address is public by design in this example (owner: example maintainer) |
| No backend, so no data store to protect | Nothing is sent or stored | — |
