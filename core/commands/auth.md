---
name: auth
description: "Add session-cookie authentication: login, logout, hashed passwords, protected routes and session expiry; use it when the spec calls for users signing in."
cost: medium
model_tier: default
group: build
---

## Purpose

Add session-cookie authentication: login, logout, hashed passwords, protected routes and session expiry; use it when the spec calls for users signing in.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:auth-engineer | Owns auth: sessions, hashing, protected routes. |
| 2 | skill:auth-setup | Runs the auth flow with tests. |

## Inputs

- The spec section for auth.
- The session and password rules the project uses.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: auth added — login works, unauthenticated access is denied, both tested.
```

## Done means

- [ ] Passwords are hashed, never stored plain.
- [ ] Protected routes deny unauthenticated access, tested.
- [ ] Session expiry is enforced and tested.
