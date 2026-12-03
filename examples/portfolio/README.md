# Portfolio

A static portfolio page: a heading, a work list, and a contact email
link. No backend, no form, no network call. It demonstrates the
build-page and content-structure skills.

## Run it

```bash
node --test test.js     # 4 tests — checks the files on disk (no server, no network)
```

Serve the folder with any static host to see the page — for example:

```bash
python3 -m http.server 8000   # then open http://127.0.0.1:8000/
```

There is no `server.js` — this example has no backend by design.

## What is inside

- `index.html` — the portfolio page.
- `app.js` — the page script.
- `styles.css` — the page styles.
- `test.js` — the checks on the files on disk.
- `package.json` — `test` script (no `start` — there is no server).
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds nothing. The page is static text and links — nothing is sent
anywhere and nothing is stored. There is no personal data kept, so there
is nothing to delete.
