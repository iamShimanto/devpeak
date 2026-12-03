# Realtime Chat

Messages over REST plus a live stream over SSE. Text is data, never
markup: messages travel as JSON, and the stream sends JSON events. It
demonstrates the llm-endpoint, llm-streaming, and auth-audit skills.

## Run it

```bash
node server.js          # listens on port 37104 by default (set PORT to change it)
curl -s http://127.0.0.1:37104/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 7 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the chat server, REST plus SSE stream (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds chat messages — author, text, and time — in one shared room.
Messages are kept only in memory while the server runs; nothing is
written to disk. A message is deleted when its author or an admin removes
it, and everything is deleted when the server stops.
