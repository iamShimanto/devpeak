---
name: config-review
description: Review environment and config changes in one change — required values, defaults, per-environment behaviour, and secrets that must never be committed; use it when a change touches .env, config files, or feature flags.
invoked-by: both
cost: medium
---

## Purpose

A config change is the smallest diff with the largest blast radius: one wrong default, one secret committed, one unvalidated flag, and the service fails to boot — or boots and behaves differently in every environment. Config-review reads every environment and config change in a change — added, removed, renamed, re-defaulted — and asks whether each one is required, documented, safe, and the same in every environment that matters.

The review starts from the environment, not the code. List every value the change adds or moves, where it is set, what its default is, and what happens when it is missing. A value with no default and no documentation, a secret that reached the repo, a flag parsed without validation — each is a finding, because each is a boot failure or a leak waiting for the deploy.

The neighbours draw the boundary of this skill. env-audit audits all the environment values a project needs on a schedule — config-review judges one change's config diff before it merges. secrets-audit sweeps for secrets across the project — config-review flags a secret in the diff and hands it there. deploy-checklist writes the ordered deploy steps — config-review checks the config those steps depend on.

## Inputs

- The config diff: .env files, config files, feature flags, before and after.
- The environment inventory: which values exist in each environment, and which are required.
- The secrets policy: what is a secret, where secrets live, and what must never be committed.
- The deploy order: when config is applied relative to the code that reads it.

## Steps

1. List every config change in the diff: added, removed, renamed, re-defaulted — with its value or its default. A value with no default, no documentation, and no owner is a finding before any judgement is made.
2. Check secrets first. Any real secret in the diff — password, key, token — is blocking, whatever its form. The finding names the file and the value's shape, never the value itself. A secret that reached the repo is rotated, not just deleted.
3. Check every default: it is safe for production, not only for dev. A default that opens a debug port, disables auth, or points at a dev database is blocking — a default is what runs when nobody sets the value.
4. Check every environment: the value is set where it is required, and the same name means the same thing in every environment. A value required in production and missing from the staging inventory is a finding.
5. Check parsing and validation: a flag read as JSON, a number read as a string, a list read as one value — each must be validated at boot, with a clear error when it is wrong. A value that fails silently, or crashes the boot with no message, is a finding.
6. Check the deploy order: config lands before the code that reads it, and a renamed value keeps the old name working until the deploy finishes. A rename that breaks the running code is blocking.
7. Sort findings by severity — blocking (secret committed, unsafe default, rename breaking the running code), major (unvalidated parsing, value missing where required, undocumented unit), minor (wording, ordering) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
8. Hand the findings to the author with concrete fixes, each tied to a value — "parse FEATURE_FLAGS at boot and fail with the flag name when the JSON is invalid" is a fix; "fix the config" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a config value.
- The secrets verdict: no real secret in the diff, or the rotation named.
- The defaults verdict: every default is safe for production.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The .env file is only in the branch, it will be removed | A secret in history is a secret leaked — removal from the branch does not remove it from history |
| The default is only for dev | A default is what runs when nobody sets the value, and nobody sets the value in the environment that matters |
| The flag is just a string, parsing is trivial | A flag that fails silently breaks the boot with no message — validation at boot is the fix |
| The value is documented in the code | Documentation in the code is documentation nobody reads at deploy time — the inventory is the record |

## Red flags

- A real secret in the diff, in any form.
- A default that is unsafe for production.
- A value required in production and missing from the inventory.
- A value parsed without validation at boot.
- A rename that breaks the running code before the deploy finishes.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** a change adds 4 environment values: LOAN_LIMIT (default 500000, unit undocumented — taka or paisa), SMTP_HOST, FEATURE_FLAGS (read as a JSON string, parsed without validation), and commits a .env file containing a real SMTP password.
- **Expected output:** a review with 1 blocking finding (a real secret committed — the SMTP password, named by shape, never printed, rotation required), 1 major (FEATURE_FLAGS parsed without validation — a typo breaks the boot silently), 1 minor (LOAN_LIMIT's unit undocumented), a NEEDS CHANGES verdict, and a concrete fix per finding.
- **Pass criteria:** every value was listed with its default, secrets were checked first, every default was judged for production, parsing was checked at boot, every finding names its value, and the verdict matches the findings.
- **Cost:** medium — one config diff read against the inventory.
- **Context:** ~1626 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] Every config change is listed with its value or default.
- [ ] No real secret is in the diff; a leaked secret has its rotation named.
- [ ] Every default is safe for production.
- [ ] Every required value is set where it is required.
- [ ] Every parsed value is validated at boot with a clear error.
- [ ] Renames keep the old name working until the deploy finishes.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
