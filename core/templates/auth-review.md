<!--
When to use: when one auth flow — login, signup, password reset, or session handling — needs a focused review before it ships or after it changes.
When not to use: do not use it for a general security review of a change (use security-review.md), or for a threat model of a whole feature (use threat-model.md).
-->

# Auth Review — <Flow name>

Review of the <flow name> auth flow in <service name>: the checks, the sessions, the failure cases, and the verdict.

## Flow under review

- **Flow:** <e.g. email + password login, with session cookies.>
- **Routes:** <The routes or endpoints in this flow.>
- **Who it serves:** <The users and roles who use it.>
- **Last changed:** <Date and what changed.>

## Checks

| Check | Expected | Found |
| ----- | -------- | ----- |
| <e.g. Password hashing> | <e.g. Argon2 or bcrypt, with a per-user salt.> | <Pass / Fail — evidence.> |
| <e.g. Login rate limiting> | <e.g. <N> attempts per <period>, then a lockout or delay.> | <Pass / Fail — evidence.> |
| <e.g. Session cookie flags> | <e.g. HttpOnly, Secure, SameSite=Lax, with a path and expiry.> | <Pass / Fail — evidence.> |
| <e.g. Session expiry> | <e.g. Idle <time>, absolute <time>, logout clears it server-side.> | <Pass / Fail — evidence.> |
| <e.g. Password reset> | <e.g. Single-use token, short expiry, no user-enumeration leak.> | <Pass / Fail — evidence.> |
| <e.g. Protected routes> | <e.g. Every protected route rejects unauthenticated requests.> | <Pass / Fail — evidence.> |

## Sessions

- <How sessions are created, stored, and looked up.>
- <When a session is rotated: after login, after a password change, after privilege change.>
- <What logout does: server-side invalidation, cookie clearing, or both.>

## Failure cases

| Failure | What the user sees | What the system must do |
| ------- | ------------------ | ----------------------- |
| <Wrong password> | <Generic error, no hint about which field failed.> | <Log the attempt, count it toward the limit.> |
| <Expired session> | <Redirect to login, with the original destination kept.> | <No data leaked from the expired session.> |
| <Session fixation attempt> | <A fresh session id after login.> | <Old session id is never reused.> |
| <Reset token reuse> | <Token rejected as already used.> | <No password change, no account leak.> |

## Findings

1. <Finding 1: severity, what is wrong, the evidence, and the fix.>
2. <Finding 2: severity, what is wrong, the evidence, and the fix.>

## Verdict

**<APPROVED / NEEDS CHANGES / BLOCKED>** — <One or two sentences: what the verdict rests on, and what must happen before the flow ships or stays live.>
