# ai-chatbot

A grounded chatbot over a local knowledge base. The model answers
only from the base, refuses prompts that ask for its own
instructions, and says "I do not know" when the base has no answer.
It demonstrates llm-feature, rag-setup, guardrails, eval-set, and
prompt-injection-review.

## Built with

- Skills: llm-feature, rag-setup, guardrails, eval-set, prompt-injection-review, threat-model, pentest-run.
- Commands: /ai-feature, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37105)
curl -s http://127.0.0.1:37105/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / has no route and answers 404 by design)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example ai-chatbot
```

## Data

Holds chat history (who asked what, and what was answered).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops — there is no database in this example.
Prompts are never sent to any outside model; the answers come from
the local knowledge base in `server.js`.

## Security notes

- Chat and history require a Bearer token.
- History is readable only by its owner or an admin.
- Prompts asking for the chatbot's own instructions are refused with 400.
- Prompts are capped at 1000 chars; the answer is never invented — it
  comes from the base, or it is "I do not know".
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (7 tests) and the scripted pentest
  (`peak_security.py pentest --example ai-chatbot`).
- Written-only: nothing in this example.
