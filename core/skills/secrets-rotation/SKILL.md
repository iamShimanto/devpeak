---
name: secrets-rotation
description: Rotate a secret safely — new value in, old value out, with no downtime and no secret ever written down; use it on a schedule and the moment a secret is exposed.
invoked-by: both
cost: medium
---

## Purpose

A secret that never changes is a secret whose exposure never ends. Secrets-rotation changes each secret on a schedule — and at once when one is exposed — in the order that keeps the service running: the new value is created and placed where the service reads it, the service is told to use it, and only then is the old value revoked. A rotation that revokes first and creates second is an outage with a secret in the middle of it.

The rotation never writes a secret down. Values move from the secret store to the service through the environment, and the record names the secret, the date, and the person who rotated it — never the value. A value that appears in a chat message, a ticket, or a log is a value that must be rotated again, at once.

## Inputs

- The secret to rotate, and where it lives: the secret store and the services that read it.
- The rotation schedule the project follows.
- The secrets-audit skill's findings, where a rotation is owed.

## Steps

1. List every place the secret is read: each service, each workflow, each machine. A place missed in the list is a place that keeps using the old value after the rotation.
2. Create the new value in the secret store, and place it where each service reads it — through the environment, never in a file that gets committed.
3. Tell each service to use the new value: restart it, or reload it, in the order the deploy checklist names. Confirm each one answers health with the new value in place.
4. Only after every service is confirmed on the new value, revoke the old one. The old value stays valid until the last service has moved — revoking early is an outage.
5. Check for the old value everywhere it could linger: logs, config files, workflow files, and the repository — the secrets-audit skill sweeps for it. A lingering copy is a copy that must be removed and the rotation repeated.
6. Record the rotation: which secret, when, who rotated it, and that the old value is revoked. The record names the secret, never the value.

## Outputs

- A rotated secret with the new value in place everywhere it is read.
- A revoked old value, with a sweep proving no copy lingers.
- A record naming the secret, the date, and the person — never the value.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The secret has never leaked, so rotation can wait." | A secret that never changes is a secret whose exposure, when it happens, never ends; the schedule exists for the leak nobody has found yet. |
| "Revoking first is cleaner, then we create the new one." | Revoking first stops the service; the new value goes in, the services move, and only then is the old value revoked. |
| "One place still uses the old value, it will catch up." | A place that keeps the old value after revocation is a place that breaks; every reader moves before the old value dies. |
| "Writing the value in the ticket helps the next person." | A value in a ticket is a value that must be rotated again; the record names the secret, never the value. |

## Red flags

- The old value is revoked before every reader has moved to the new one.
- A service still reads the old value after the rotation.
- The new value is written into a file, a ticket, a chat message, or a log.
- A copy of the old value lingers in the repository or the logs.
- The rotation is not recorded, so nobody knows which secrets are fresh.

## Golden run

- **Input:** a database password used by two services, due for its quarterly rotation.
- **Expected output:** a new value in the secret store, both services confirmed on it, the old value revoked, a sweep showing no lingering copy, and a record with the date and the person.
- **Pass criteria:** every reader moved before the old value died, no value was written down anywhere, and the sweep is clean.
- **Cost:** medium — new value, move, confirm, revoke, sweep, record.
- **Context:** ~1187 tokens to load the full skill; ~40 tokens descriptions-first.

## Done means

- [ ] Every place the secret is read was listed before the rotation.
- [ ] The new value arrived through the environment, never a committed file.
- [ ] Every service was confirmed healthy on the new value before the old one died.
- [ ] The old value is revoked.
- [ ] A sweep proves no copy of the old value lingers in logs, files, or the repository.
- [ ] The rotation is recorded with the secret name, the date, and the person — never the value.
- [ ] This skill rotates values; the secrets-audit skill finds them — the line between the two is kept.
