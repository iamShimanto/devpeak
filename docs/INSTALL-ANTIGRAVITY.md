# Install for Google Antigravity

Antigravity shares the `.agents/` view with Codex and reads the shared
`AGENTS.md` constitution.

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

4. Open your project in Antigravity.

5. Check the wiring:
   - `.agents/skills/` holds the skills, copied unchanged from `core/`.
   - `.agents/agents/` holds the agents. The `strong` tier maps to
     `model: pro`; every other tier maps to `model: inherit`, so the
     agent uses your chosen model.
   - `.agents/rules/` holds the always-on rules.
   - `.agents/hooks.json` wires the secret-scan hook
     (`core/hooks/studio-check.py`) to PreToolUse for Write and Edit.

## Model tiers

Core files name only a `model_tier` (`strong`, `default` or `fast`). The
Antigravity adapter translates the tiers into Gemini tiers — see
`adapters/antigravity/models.yaml`. Change a model name there, never in
`core/`.

## Try it

Run the 5-minute quickstart from the README: `/start`, `/spec-writer`, `/crud-module` + `/build-page`,
`/code-review`, `/release`. If the hook is working, a write containing a
secret-like string is blocked with an explanation — and the secret is
never printed back.
