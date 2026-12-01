<!--
When to use: when a project needs one written policy for secrets — what counts as one, where they live, how they rotate, and what never happens.
When not to use: do not use it for a one-off audit of env values (use env-audit.md), or for a sweep of one change (use the secrets-audit skill).
-->

# Secrets Policy — <Project name>

What counts as a secret in <project name>, where secrets live, how they rotate, and what never happens to them.

## What counts as a secret

- <API keys, tokens, and access keys.>
- <Passwords, private keys, and signing keys.>
- <Database credentials and connection strings that carry a password.>
- <Session secrets, encryption keys, and webhook signing secrets.>
- <Any value that, if leaked, lets someone act as the project or read its private data.>

## What is not a secret

- <Public keys, public identifiers, and non-sensitive config such as ports and hostnames.>
- <Example values in `.env.example` — these must be fake, never real.>

## Where secrets live

| Secret | Lives in | Never in |
| ------ | -------- | -------- |
| <e.g. Production API key> | <e.g. the secret manager or vault, named.> | <Git, chat, tickets, screenshots, logs.> |
| <e.g. Database password> | <e.g. the deployment secret store.> | <Code, env files committed to git, docs.> |
| <e.g. Local dev secret> | <e.g. `.env`, gitignored, per developer.> | <The shared repo, or a pasted message.> |

## Rules that never break

- <Never commit a secret. If one appears in a new file, the write is blocked and the secret is rotated.>
- <Never print a secret — in a log, a ticket, a chat message, or a review comment.>
- <Never share a secret in a group chat, a screenshot, or an email thread.>
- <Never reuse a production secret in development, staging, or a test.>
- <Access is least-privilege: a secret is visible only to the people and services that need it.>

## Rotation

| Secret | Rotation schedule | How it rotates |
| ------ | ----------------- | -------------- |
| <Secret 1> | <e.g. every 90 days, or on every team change.> | <The steps: new value in, old value out, no downtime.> |
| <Secret 2> | <e.g. on exposure, or every <period>.> | <The steps.> |

## When a secret is exposed

1. <Revoke or rotate it immediately — do not wait for proof it was used.>
2. <Check the logs for use of the exposed value, and record what was found.>
3. <Tell the people affected, and file the incident if data was reached.>
4. <Fix the cause: how it leaked, and what stops the next leak.>

## Review

<How often this policy is reviewed, who reviews it, and where the review is recorded.>
