# AI Chatbot

A chatbot that answers only from a small local knowledge base. It refuses
prompts that ask for its own instructions, and says "I do not know" when
the base has no answer. It demonstrates the llm-feature, rag-setup,
guardrails, eval-set, and prompt-injection-review skills.

## Run it

```bash
node server.js          # listens on port 37105 by default (set PORT to change it)
curl -s http://127.0.0.1:37105/health   # {"ok":true,"version":"0.1.0"}
node --test test.js     # 7 tests
```

The root path `/` has no route and answers 404 — use `/health` to check
the server is up.

## What is inside

- `server.js` — the chatbot server (no dependencies, Node built-ins only).
- `test.js` — the checks; boots the server on a test port.
- `package.json` — `start` and `test` scripts.
- `PENTEST-TARGETS.json` — the scripted pentest targets for this example.
- [THREAT-MODEL.md](THREAT-MODEL.md) — the threat model for this example.

## Data

Holds chat history — who asked what, and what was answered. It is kept
only in memory while the server runs; nothing is written to disk, and it
is deleted when the server stops. Prompts are never sent to any outside
model; answers come from the local knowledge base in `server.js`.
