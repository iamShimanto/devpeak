# Install for Claude Code

Claude Code is the primary v1 harness, and the only one with its own
`CLAUDE.md` view.

## Steps

1. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

2. Copy the Claude view and the shared constitution into your project:

   ```bash
   cp -r .claude <your-project>/
   cp AGENTS.md CLAUDE.md <your-project>/
   ```

   Or run the studio from the DevPeak repo itself — the views are
   committed, so a clone already works.

3. Check the provenance record before installing: every skill lists its
   author, licence, golden run, static eval, and harness limits in
   `core/shield/PROVENANCE.md`, and the record must match the skills on
   disk:

   ```bash
   python3 scripts/peak_shield.py --check-provenance
   ```

   If the check fails, do not install — the record and the skills have
   drifted, and something in the copy is not what it claims to be.

4. Open your project in Claude Code.

5. Check the wiring:
   - `.claude/skills/` holds the skills, copied unchanged from `core/`.
   - `.claude/agents/` holds the agents, with the model resolved from
     each agent's `model_tier` (see `adapters/claude/models.yaml`).
   - `.claude/settings.json` wires the secret-scan hook
     (`core/hooks/studio-check.py`) to PreToolUse for Write and Edit.

## Try it

Run the 5-minute quickstart from the README:

```text
/start a task tracker with login, lists and due dates
```

Then `/spec-writer`, `/crud-module`, `/build-page`, `/code-review`, `/release`. If the hook is working, a
write containing a secret-like string is blocked with an explanation —
and the secret is never printed back.

## Keeping it in sync

When DevPeak updates, pull the repo, re-copy the three paths above, and
re-run the quickstart. If you change `core/` yourself, run
`python3 scripts/sync_harnesses.py` and commit the regenerated views with
your change — never edit `.claude/` by hand.
