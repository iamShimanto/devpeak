# landing-page

A static landing page with a quote form that validates in the
browser. No backend, no network call. It demonstrates build-page,
content-structure, and the static-site part of pentest-run.

## Built with

- Skills: build-page, content-structure, threat-model.
- Commands: /page, /copy, /shield, /threat.

## Run

```bash
node --test test.js      # checks the files on disk (no server, no network)
python3 ../../scripts/peak_security.py review --example landing-page
```

Serve the folder with any static host to see the page — for example:

```bash
python3 -m http.server 8000   # then open http://127.0.0.1:8000/
```

There is no server.js — this example has no backend by design.

## Data

Holds nothing. The quote form validates in the browser and reports
its result as a message on the page; nothing is sent anywhere,
nothing is stored, and there is nothing kept to delete.

## Security notes

- No backend means no auth, no secrets, no data store — the attack
  surface is the page itself.
- Form input renders with textContent, never as markup, so a visitor
  typing markup into a field cannot run it.
- No third-party scripts, no analytics, no external requests.

## What ran vs written-only

- Ran here: `node --test test.js` (5 tests). The page was served with
  `python3 -m http.server` and `index.html` answered HTTP 200.
- Written-only: the rendered page itself was not opened in a browser
  in this run; the files were checked on disk and served once only.
