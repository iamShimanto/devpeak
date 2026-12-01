<!--
When to use: before building a feature that touches auth, money, secrets, or user data — the model is written first, the build follows it.
When not to use: for a change with no user input, no auth, no data, and no dependency change (say so in one line instead).
-->

# Threat model: <feature>

## Assets

- <What is worth taking — data, money, accounts, access — and what each is worth.>

## Actors

- <Every actor who can touch the feature: the user, the admin, the service itself, and the attacker.>

## Entry points

- <Every way in: every input, every route, every file, every integration.>

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| <What can go wrong — impersonation, tampering, denial, disclosure, privilege gain.> | <How it is prevented or detected — or "—" if accepted.> | <"—" if mitigated, or "Accepted: <reason> (owner: <name>)".> |

## Rules

- Every threat has a mitigation or an accepted risk with an owner. A threat with neither is a threat left open.
- An accepted risk nobody owns is a risk nobody watches.
- The model is handed to security-review and to the technical director with the spec, before building starts.

## Mitigations the build must include

1. <Mitigation, in the order it is built.>
