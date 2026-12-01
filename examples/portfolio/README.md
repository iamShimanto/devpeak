# portfolio

A static portfolio page: a heading, a work list, and a contact
email link. No backend, no form, no network call. It demonstrates
build-page and content-structure.

## Built with

- Skills: build-page, content-structure, threat-model.
- Commands: /page, /copy, /shield, /threat.

## Run

```bash
node --test test.js      # checks the files on disk (no server, no network)
python3 ../../scripts/peak_security.py review --example portfolio
```

Serve the folder with any static host to see the page — for example:

```bash
python3 -m http.server 8000   # then open http://127.0.0.1:8000/
```

There is no server.js — this example has no backend by design.

## Data

Holds nothing. The page is static text and links; nothing is sent
anywhere, nothing is stored, and there is nothing kept to delete.

## Security notes

- No backend means no auth, no secrets, no data store — the attack
  surface is the page itself.
- No form, so no user input reaches the page at all.
- No third-party scripts, no analytics, no external requests.
- The email is a plain mail link; a real portfolio may want a contact
  form with spam protection instead.

## What ran vs written-only

- Ran here: `node --test test.js` (4 tests). The page was served with
  `python3 -m http.server` and `index.html` answered HTTP 200.
- Written-only: the rendered page itself was not opened in a browser
  in this run; the files were checked on disk and served once only.
