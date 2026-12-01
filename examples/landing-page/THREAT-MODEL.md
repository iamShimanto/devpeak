# Threat model: landing-page

## Assets

- The page itself — the studio's public pitch and quote form.
- Visitor input — name, email, and project description typed into the form.

## Actors

- Visitor: reads the page, fills in the quote form.
- Attacker: types markup or a script into a form field, or loads the page from a hostile frame.

## Entry points

- GET / — the page (public).
- GET /styles.css — the stylesheet (public).
- GET /app.js — the frontend script (public).
- The quote form — name, email, project (browser-only, no network call).

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Markup smuggled through a form field | The message renders with textContent, never as markup; the tests prove it | — |
| Invalid email accepted as a lead | The form checks the email shape before accepting it | — |
| Page loaded in a hostile frame | Serve with X-Frame-Options or frame-ancestors (the hosting setup must add these; a static file cannot set them itself) | Accepted: headers depend on the host and are not part of this example (owner: example maintainer) |
| No backend, so no data store to protect | Nothing is sent or stored; the form result is a message on the page only | — |
