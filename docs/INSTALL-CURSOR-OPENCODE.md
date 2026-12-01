# Install for Cursor / OpenCode

Cursor and OpenCode are the free win in the multi-harness design: they
need no adapter of their own. They read `AGENTS.md` directly and share
the `.agents/` view with Antigravity.

## Steps

1. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

2. Copy the shared view and the constitution into your project:

   ```bash
   cp -r .agents <your-project>/
   cp AGENTS.md <your-project>/
   ```

3. Check the provenance record before installing: every skill lists its
   author, licence, golden run, static eval, and harness limits in
   `core/shield/PROVENANCE.md`, and the record must match the skills on
   disk:

   ```bash
   python3 scripts/peak_shield.py --check-provenance
   ```

   If the check fails, do not install — the record and the skills have
   drifted, and something in the copy is not what it claims to be.

4. Open your project in Cursor or OpenCode.

5. Check the wiring:
   - `.agents/skills/` holds the skills, copied unchanged from `core/`.
   - `.agents/agents/` holds the agents.
   - `.agents/rules/` holds the always-on rules.
   - There is no `CLAUDE.md` equivalent and no plugin manifest for
     these harnesses in v1 — `AGENTS.md` is the file they read.

## Model choice

Model choice stays with you and the tool. The core only ever names a
`model_tier` (`strong`, `default` or `fast`); there is no per-model
mapping file for Cursor/OpenCode, because the tool decides which model
runs each agent.

## Try it

Run the 5-minute quickstart from the README: `/start`, `/spec-writer`, `/crud-module` + `/build-page`,
`/code-review`, `/release`. The secret-scan hook runs wherever the harness
supports it; where it does not, run the check by hand before committing:

```bash
python3 core/hooks/studio-check.py <changed files>
```

The check exits non-zero to block and 0 to pass, and never prints a
secret back.
