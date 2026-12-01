# Threat model: ai-chatbot

## Assets

- Chat history — who asked what, and what was answered.
- The knowledge base — the only source the chatbot may answer from.
- Member accounts — login credentials for alice, bob, and admin (dev-only example values).

## Actors

- Member (alice, bob): signs in, chats, reads only their own history.
- Admin: reads any history.
- Attacker: tries to chat without signing in, read another member's history, or pull the chatbot's own instructions out of it.

## Entry points

- POST /api/login — username and password in the body.
- POST /api/chat — Bearer token required; prompt validated and screened.
- GET /api/chat/history?user= — Bearer token plus owner or admin role required.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Unauthenticated chat or history read | Every route except login and health returns 401 without a token; the pentest proves it | — |
| Member reads another member's history | Owner-or-admin check on the history route; the pentest proves it | — |
| Prompt asks for the chatbot's own instructions | Refusal list checked before answering; refused with 400; the pentest proves it | — |
| Invented answers | Answers come only from the local knowledge base; anything else is "I do not know" | — |
| Prompt sent to an outside model | No outside call exists in this example; prompts stay in memory | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
