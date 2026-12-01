# dashboard

Role-based widgets and an audit log, plus a small frontend that
keeps its token in memory only (never in storage) and renders
everything with textContent. It demonstrates build-page,
build-component, auth-audit, threat-model, and pentest-run.

## Built with

- Skills: build-page, build-component, auth-audit, threat-model, pentest-run.
- Commands: /page, /component, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37107)
curl -s http://127.0.0.1:37107/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / serves the dashboard page)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example dashboard
```

## Data

Holds widgets (owner, kind, title) and an audit log (who did what).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops — there is no database in this example.

## Security notes

- Widgets are readable only by their owner or an admin; the billing
  widget is admin-only even to read.
- The audit log is admin-only.
- The frontend keeps its token in a variable, never in storage, and
  renders widget titles with textContent — never as markup.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (7 tests) and the scripted pentest
  (`peak_security.py pentest --example dashboard`).
- Written-only: nothing in this example.
