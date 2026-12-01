# Security Policy

## Reporting a vulnerability

Do not open a public issue for a security problem. Open a **private
security advisory** on the DevPeak GitHub repository (Security tab →
Report a vulnerability) with:

- what the problem is and where it lives,
- steps to reproduce it,
- what you think the impact is, if you know it.

We will acknowledge the report, investigate, and agree a fix and a
disclosure timeline with you before anything goes public. Please give us
a reasonable window to fix the issue before disclosing it elsewhere.

## What the studio itself protects

- **Secrets are never committed.** The hook in
  `core/hooks/studio-check.py` scans new and edited files for secret-like
  strings (API keys, passwords, tokens) and blocks the write. It never
  prints the secret back — the message names the pattern, not the value.
- **Real secrets never live in code.** Keep them in environment variables
  or a secret manager. Commit a `.env.example` with placeholder names,
  never a real `.env` file.
- **Dependencies are checked.** The security-baseline rule covers auth,
  input handling and dependency hygiene for every agent, in every harness.
- **Generated files are not a hiding place.** `.claude/`, `.agents/` and
  `.codex-plugin/` are generated from `core/`; a secret smuggled into a
  generated file is still a secret, and sync will overwrite the file —
  report it, do not rely on that.

## What we ask of contributors

- Never include a real credential, token, password or private key in an
  issue, pull request, fixture or example. Test fixtures use obviously
  fake values (for example the all-zero placeholder
  `sk-live-0000000000000000000000000000000000000000`, which the hook
  passes because it carries no entropy) — never a value from a real
  account. The CI hook test generates its own random-looking fixture at
  runtime instead of storing one in the repo, so this repo contains no
  secret-like string at all.
- If you find a secret that was committed by mistake, report it privately
  as above so it can be revoked and scrubbed from history — do not just
  delete the file and move on.
- Keep dependencies current and prefer the latest stable versions.
