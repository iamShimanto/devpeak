---
name: session-audit
description: "Audit sessions, cookies, and tokens: expiry, rotation, fixation, storage, and logout; use it when a login or session flow changes."
invoked-by: both
cost: medium
---

## Purpose

A session audit reads one login and session flow end to end: how a session starts, how long it lives, how it rotates, where its token sits, and how it ends. A session that never expires is a session an attacker keeps; a logout that only clears the client side is a logout that never happened. The audit ends with each part of the lifecycle verified, not assumed.

## Inputs

- The login and session flow: start, life, rotation, end.
- The cookie and token handling: flags, storage, transport.
- The spec: expiry, idle timeout, and logout behaviour.
- The security rules for the project.

## Steps

1. Map the session lifecycle: login, active use, idle, expiry, logout.
2. Check expiry: a session ends on schedule, and idle sessions end sooner.
3. Check rotation: the session changes on login and on privilege change, so a stolen session does not survive them.
4. Check the cookie: set for the right scope, sent only over a secure channel, not readable by page scripts, not sent cross-site without a reason.
5. Check storage: tokens never sit in a URL, and never in storage a page script can read.
6. Check logout: the server ends the session, not only the client forgetting it.
7. Write each finding with its lifecycle step and its fix.

## Outputs

- A per-step verdict for the session lifecycle.
- Findings with fixes, per step.
- A note on cookie and token handling.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Our sessions are short-lived anyway." | Short-lived is a number, not a feeling; the audit checks the number. |
| "Logout clears the cookie, so the session is gone." | Clearing the client side does not end the server side; the audit checks the server. |
| "The token is random, so it is safe anywhere." | A random token in a URL is a token in logs, history, and referrers. |

## Red flags

- A session that never expires.
- No rotation on login or privilege change.
- A token in a URL.
- A logout that only clears the client side.
- A cookie readable by page scripts.

## Golden run

- **Input:** a member login flow: session cookie with no expiry, no rotation on role change, logout clearing only the client side.
- **Expected output:** all three flagged with lifecycle step and fix (expiry + idle timeout, rotation on login and role change, server-side logout); cookie flags verified.
- **Pass criteria:** every lifecycle step checked, every finding has a fix, cookie and storage verified.
- **Cost:** medium — one login flow read end to end.
- **Context:** ~773 tokens to load the full skill; ~32 tokens descriptions-first.

## Done means

- [ ] Session lifecycle mapped.
- [ ] Expiry and idle timeout checked.
- [ ] Rotation checked on login and privilege change.
- [ ] Cookie scope and flags checked.
- [ ] Token storage checked: never in a URL or readable storage.
- [ ] Logout checked server-side.
- [ ] Findings written with step and fix.
