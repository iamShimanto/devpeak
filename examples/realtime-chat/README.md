# realtime-chat

Messages over REST plus a live stream over SSE. Text is data, never
markup: messages travel as JSON, and the stream sends JSON events.
It demonstrates llm-endpoint patterns for live data, auth-audit,
threat-model, and pentest-run.

## Built with

- Skills: llm-endpoint, llm-streaming, auth-audit, threat-model, pentest-run.
- Commands: /api, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37104)
curl -s http://127.0.0.1:37104/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example realtime-chat
```

## Data

Holds chat messages (author, text, time) in one shared room.
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops, or when the author or an admin removes
a message — there is no database in this example.

## Security notes

- Messages and the stream require a Bearer token.
- Only the author or an admin can remove a message.
- Message text is validated (1–500 chars) and travels as JSON, never
  as HTML — markup in a message stays literal text.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (7 tests) and the scripted pentest
  (`peak_security.py pentest --example realtime-chat`).
- Written-only: nothing in this example.
