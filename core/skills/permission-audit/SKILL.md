---
name: permission-audit
description: "Audit permissions end to end: workflow permissions, plugin permissions, MCP server scopes, file modes, service accounts; use it when permissions change and before every release."
invoked-by: both
cost: medium
---

## Purpose

A permission audit reads every grant of power in a project and asks whether each one is the smallest that still works: workflow permissions, plugin permissions, MCP server scopes, file modes, and service accounts. Power granted broadly is power an attacker inherits. The audit ends with a narrow replacement for every broad grant.

## Inputs

- The workflow files and their permission blocks.
- The plugin manifests and their permission lists.
- The MCP server configs and their scopes.
- The file modes and the service accounts.

## Steps

1. List every permission grant: workflow, plugin, MCP server, file mode, service account. A grant nobody listed is a grant nobody checked.
2. Check each grant against least privilege: read-only where the job only reads, write only where the job writes.
3. Flag every broad grant: write-all, wildcard, and shared admin. Each gets a narrow replacement in the report.
4. Check file modes: no world-writable files, no credentials in readable files.
5. Check service accounts: one account per job, no shared admin account, keys that rotate.
6. Write each finding with its grant, its risk, and its narrow replacement.

## Outputs

- Every grant listed with its verdict.
- A narrow replacement for every broad grant.
- A note on file modes and service accounts.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The job needs write access." | Then it gets write access to exactly what it writes — not to everything. |
| "It is only a test workflow." | A test workflow with broad grants runs the same code the release runs. |
| "Nobody will abuse our own account." | The audit is for the account if it is stolen, not for the team that holds it. |

## Red flags

- A write-all grant.
- A wildcard permission.
- A world-writable file.
- A shared admin account.
- A permission with no owner.

## Golden run

- **Input:** a repo with a workflow granting write-all, a plugin with a wildcard permission, and a shared deploy account.
- **Expected output:** all three flagged, each with its narrow replacement (contents read for the workflow, named permissions for the plugin, one account per job), file modes clean.
- **Pass criteria:** every grant listed, every broad grant has a narrow replacement, file modes and accounts checked.
- **Cost:** medium — one repo read across five grant kinds.
- **Context:** ~756 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Every grant listed: workflow, plugin, MCP, file, account.
- [ ] Each grant checked against least privilege.
- [ ] Every broad grant has a narrow replacement.
- [ ] File modes checked: nothing world-writable.
- [ ] Service accounts checked: one per job, keys rotate.
- [ ] Findings written with grant, risk, and replacement.
