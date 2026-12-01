---
name: security-review
description: Review one change for security — auth, input validation, secrets, dependencies, error leakage, with blocking findings; use it on every change touching auth, secrets, or user data.
invoked-by: both
cost: high
---

## Purpose

A security review reads one change the way an attacker would: where untrusted input enters, what it reaches, what is checked, and what leaks when something fails. It covers authentication, authorisation, input validation, secrets, dependencies, and error messages — where a small mistake becomes a real incident. A change touching auth, secrets, or user data does not merge without this review. The review is blocking by design. The reviewer writes the concrete fix for each finding, so the author can close it without guessing.

## Inputs

- The change under review: the full diff, not a summary.
- The spec section and contract behind the change.
- The project's security rules and PeakShield policy.
- Dependency and secret-scan results for the change.
- The security-lead agent.

## Steps

1. Read the full diff. List every untrusted input — body, query, header, file, user value — and trace each to what it reaches.
2. Check auth on every route the change touches, including quiet ones. Each check must match the role the spec requires.
3. Check validation at the boundary: every input validated before reaching anything trusted. The input skipped as "from our own page" is the one an attacker sends directly.
4. Check secrets: none in code, logs, errors, or the diff. If one is found, say where and what kind — never the value — and treat it as blocking.
5. Check dependencies added or changed: vulnerable versions, over-broad packages, unreviewed packages. A new dependency is new shipped code.
6. Check errors for leakage: no stack traces, query text, file paths, credential hints. Log detail server-side; send a safe message.
7. Check data exposure: only needed fields, only the caller's records. A list returning other users' records is a breach.
8. Sort findings by severity, write the concrete fix per blocking finding, give the verdict: APPROVED only with zero blocking findings. Send blocking findings to the owning lead too.

## Outputs

- Findings grouped by severity, each blocking finding with a concrete fix.
- A verdict: APPROVED or BLOCKED, with the reason. BLOCKED means the same thing as NEEDS CHANGES in the shared review vocabulary — the change does not merge until the blocking findings are fixed; the word is kept because a security block is a hard stop, not a suggestion.
- A note to the team when a pattern appears.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Input from our own page is safe." | Attackers bypass the page; every input is untrusted until validated. |
| "The route is unlinked, so nobody finds it." | Unlinked routes are found by scanning. |
| "The secret is in one commit — I'll remove it later." | History keeps the secret; once committed, it must be revoked. |

## Red flags

- A route needing an auth check has none, or checks the wrong role.
- User input reaches a query, shell, or rendered page without validation.
- A secret appears in code, logs, or the diff — or is repeated in the findings.
- An error response leaks a stack trace, a query, or a file path.
- A response returns records the caller is not allowed to see.

## Golden run

- **Input:** a diff adding a loan detail route, plus its spec, security rules, and scan results.
- **Expected output:** findings by severity with a fix per blocking finding, verdict BLOCKED (no ownership check: any signed-in user can read any loan) — or APPROVED if clean.
- **Pass criteria:** every input traced, every route's auth checked, no secret repeated, verdict matches findings.
- **Cost:** high — one full diff read plus input tracing.
- **Context:** ~1098 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Full diff read; every input traced.
- [ ] Auth checked on every route touched.
- [ ] Input validation checked at the boundary for every input.
- [ ] No secret, token, or password in code, logs, or findings.
- [ ] Dependencies checked for vulnerabilities.
- [ ] Error responses checked for leaked internals.
- [ ] Data exposure checked: own records, needed fields.
- [ ] Every blocking finding has a concrete fix.
- [ ] Verdict APPROVED only with zero blocking findings.
