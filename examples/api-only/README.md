# api-only

A JSON-only API for todos: validation, ownership checks, no HTML at
all. It demonstrates build-api, contract-test, input-validation-audit,
and auth-audit.

## Built with

- Skills: build-api, contract-test, input-validation-audit, auth-audit, threat-model, pentest-run.
- Commands: /api, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37102)
curl -s http://127.0.0.1:37102/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example api-only
```

## Data

Holds todo titles and their owners, plus who completed what.
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops — there is no database in this example.

## Security notes

- Every `/api/*` route except login and health requires a Bearer token.
- A todo is readable, changeable, and removable only by its owner.
- Titles are validated: 1–120 chars, no angle brackets.
- The search term is a literal substring match; there is no query language to inject into.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (7 tests) and the scripted pentest
  (`peak_security.py pentest --example api-only`).
- Written-only: nothing in this example.
