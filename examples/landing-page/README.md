# Landing Page

A static landing page with a quote form that validates in the browser.
No backend, no network call. It demonstrates the build-page and
content-structure skills.

## Run it

```bash
node --test test.js     # 5 tests — checks the files on disk (no server, no network)
```

Serve the folder with any static host to see the page — for example:

```bash
python3 -m http.server 8000   # then open http://127.0.0.1:8000/
```

There is no `server.js` — this example has no backend by design.

## What is inside

- `index.html` — the landing page.
- `app.js` — the quote-form validation in the browser.
- `styles.css` — the page styles.
- `test.js` — the checks on the files on disk.
- `package.json` — `test` script (no `start` — there is no server).
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds nothing. The quote form validates in the browser and reports its
result as a message on the page — nothing is sent anywhere and nothing is
stored. There is no personal data kept, so there is nothing to delete.
