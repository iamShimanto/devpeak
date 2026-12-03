# Blog CMS

Posts with authors and publishing, plus an HTML home page that escapes
everything it renders — a title is data, never markup. It demonstrates
the build-page, crud-module, and a11y-check skills.

## Run it

```bash
node server.js          # listens on port 37106 by default (set PORT to change it)
curl -s http://127.0.0.1:37106/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 6 tests
```

Open http://127.0.0.1:37106/ in a browser to see the blog home page.

## What is inside

- `server.js` — the blog server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds posts — author, title, body, and published state. Posts are kept
only in memory while the server runs; nothing is written to disk. A post
is deleted when its author or an admin removes it, and everything is
deleted when the server stops.
