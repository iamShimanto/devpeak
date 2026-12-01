---
name: encryption-audit
description: "Audit encryption: in transit, at rest, key management, and algorithms; use it when sensitive data is stored or sent."
invoked-by: both
cost: high
---

## Purpose

An encryption audit reads how one feature protects sensitive data: in transit, at rest, and in the hands of whoever holds the keys. Encryption with a key in the code is not encryption; data stored in plain text is not protected because the database has a password. The audit ends with each sensitive field's protection named, and each gap carrying its fix.

## Inputs

- The feature and its sensitive fields.
- The transport: how data moves between client, server, and services.
- The storage: how sensitive fields rest, and how backups rest.
- The key handling: where keys live, who holds them, how they rotate.

## Steps

1. List every sensitive field the feature handles.
2. Check transport: sensitive data moves only over a secure channel, never in plain text.
3. Check storage: sensitive fields are protected at rest, and backups carry the same protection.
4. Check algorithms: current, named, and used as designed — no home-made ciphers, no outdated ones.
5. Check keys: keys live in the environment or a key service, never in code or config; keys rotate, and old keys retire.
6. Check the failure path: a missing key fails closed, never open.
7. Write each finding with its field and its fix.

## Outputs

- A per-field verdict: protected in transit and at rest, or not.
- Findings with fixes, per field.
- A note on keys: where they live, how they rotate.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The database is behind a firewall." | A firewall is not encryption; a copied database is a copied database. |
| "The key is only in the config." | A key in the config is a key in the repo; keys live in the environment or a key service. |
| "Our algorithm is custom but strong." | Custom ciphers are guilty until proven otherwise; the audit names a current standard instead. |

## Red flags

- Sensitive data stored in plain text.
- A key in code or config.
- An outdated algorithm, or a home-made one.
- An unencrypted backup.
- A key with no rotation story.

## Golden run

- **Input:** a member service storing national ids in plain text, with its key in the config file.
- **Expected output:** both flagged with field and fix (protect the field at rest, move the key to the environment with rotation); transport and backups verified.
- **Pass criteria:** every sensitive field checked in transit and at rest, keys checked, backups checked, findings have fixes.
- **Cost:** high — one full data-protection read.
- **Context:** ~765 tokens to load the full skill; ~29 tokens descriptions-first.

## Done means

- [ ] Every sensitive field listed.
- [ ] Transport checked: secure channel only.
- [ ] Storage checked: protected at rest, backups included.
- [ ] Algorithms checked: current and named.
- [ ] Keys checked: environment or key service, rotating.
- [ ] Failure path fails closed.
- [ ] Findings written with field and fix.
