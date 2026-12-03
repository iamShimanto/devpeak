# Dashboard

Role-based widgets and an audit log, with a small frontend that keeps its
token in memory only (never in storage) and renders everything as text.
It demonstrates the build-page, build-component, and auth-audit skills.

## Run it

```bash
node server.js          # listens on port 37107 by default (set PORT to change it)
curl -s http://127.0.0.1:37107/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 7 tests
```

Open http://127.0.0.1:37107/ in a browser to see the dashboard page.

## What is inside

- `server.js` — the dashboard server (no dependencies, Node built-ins only).
- `index.html` — the dashboard page.
- `app.js` — the frontend; keeps its token in a variable, never in storage.
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds widgets (owner, kind, title) and an audit log (who did what). Both
are kept only in memory while the server runs; nothing is written to disk.
Everything is deleted when the server stops — there is no database in
this example.
