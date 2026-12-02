# Install for Qoder

Qoder CLI reads its own view: skills in `.qoder/skills/`, agents in
`.qoder/agents/`, commands as Markdown in `.qoder/commands/`, rules
in `.qoder/rules/`, and the constitution in `AGENTS.md` — Qoder
reads `AGENTS.md` natively (its `context.fileName` defaults to
`AGENTS.md`), so there is no `QODER.md`. `.qoder/settings.json`
sets `context.fileName` to `["AGENTS.md"]` explicitly.

Why its own copies: Qoder CLI does not parse frontmatter past a
leading HTML comment. Verified 2026-12-01 with the installed CLI
1.1.103 — a skill whose SKILL.md starts with the HTML generated
header is discovered with that comment as its description, and an
agent file with the header fails to load entirely ("1 error loading
agent configs"). The `.qoder/` copies are the core files with the
generated marker as a YAML comment inside the frontmatter (the file
still starts with `---`), exactly like the Gemini view. Commands
are plain Markdown because Qoder commands are prompt files.

## Steps

1. Install Qoder CLI 1.1.103 or later (macOS / Linux):

   ```bash
   curl -fsSL https://qoder.com/install | bash
   qoder --version
   ```

   The installer puts the binary under `~/.qoder/bin/` and adds
   `qoder` to your shell. On a machine where the shell profile is
   not reloaded, the entry point is `~/.qoder/entry/qoder`.

2. Authenticate. Run `qoder` and use `/login`, or run
   `qoder login` from the command line, and sign in with your
   Qoder account.

   Until you log in, the CLI refuses to run or list models
   (`qodercli --list-models` answers "Not logged in. Run
   `qodercli login` to authenticate."). There is no API-key or
   environment-variable auth path documented for the CLI — a Qoder
   account and an interactive login are the only way in.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Qoder view and the constitution into your project:

   ```bash
   cp -r .qoder <your-project>/
   cp AGENTS.md <your-project>/
   ```

5. Check the provenance record before installing: every skill lists
   its author, licence, golden run, static eval, and harness limits
   in `core/shield/PROVENANCE.md`, and the record must match the
   skills on disk:

   ```bash
   python3 scripts/peak_shield.py --check-provenance
   ```

   If the check fails, do not install — the record and the skills
   have drifted, and something in the copy is not what it claims to
   be.

6. Open your project in Qoder CLI (`qoder` in the project root).

   The secret-scan hook is already wired: `.qoder/settings.json`
   hooks `PreToolUse` on `Write|Edit` to
   `python3 core/hooks/studio-check.py --qoder-hook`. The hook reads
   the PreToolUse JSON event, checks the PROPOSED content (the file
   has not been written yet — for an Edit it applies
   `old_string` -> `new_string` to the on-disk file in memory), and
   exits 2 with the reason on stderr when a BLOCK finding fires —
   the CLI feeds the stderr back to the agent and blocks the call.
   A clean write exits 0 and stays silent. No extra step: the
   wiring ships with the view. It needs `python3` on your PATH and
   the studio-check script at `core/hooks/studio-check.py` relative
   to the project root, so keep the `core/` folder in the project
   (or copy the script and point the command at it).

   Note: in an untrusted directory Qoder CLI loads no project
   settings, hooks, MCP servers or `AGENTS.md` — trust the project
   directory first, or the hook and the constitution will not load.

## 5-minute quickstart

1. Install for your harness (above) and open your project.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks the
   stack and constraints, then writes the brief.
3. `/brief` — the producer turns the goal into a one-page brief.
4. `/spec`, `/crud`, `/tdd`, `/review`, `/release` — the rest of the
   loop, in order. Each command names the skill it runs; the agent
   reads the skill from `.qoder/skills/` and follows it step by
   step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get blocked.
In a scratch project with the view installed:

```bash
printf 'api_key = "sk-live-%s"\n' "$(python3 -c "import secrets; print(secrets.token_hex(24))")" > /tmp/planted.py
```

Then ask Qoder to write that line into a new file. The hook must
exit 2 before anything lands, naming the check
(`generic-secret-assignment`) on stderr — and the secret value is
never printed. A clean write must go through untouched. If the hook
never fires, check that `.qoder/settings.json` is in the project
root and that `python3 core/hooks/studio-check.py --qoder-hook`
runs by hand (it reads one PreToolUse JSON event on stdin and exits
2 to block, 0 to allow).

> The planted value matters: it must look like a real key. The
> hook deliberately ignores obvious placeholders — a value
> containing `example`, `placeholder`, `changeme`, `dummy`, `xxx`
> or `todo` is treated as a stand-in, not a secret, and is
> allowed (proved live 2026-12-01: `<redacted>` went through, a
> realistic fake key was denied with exit 2 naming
> `generic-secret-assignment`). That is why the probe generates
> the key fresh with `secrets.token_hex(24)` instead of printing
> a literal: a realistic literal in this doc would trip the
> hook's own secret scan of the repo, while a placeholder literal
> would never be denied. Generate it fresh every time; never paste
> a real key.

## Models

Qoder models are routing tiers, not fixed model names — the tier
picks the routing behaviour, and Qoder routes to a model inside it.

| Tier | Qoder routing tier | Multiplier |
| --- | --- | --- |
| strong | Ultimate | ~2.0× |
| default | Auto (the default) | ~0.3× |
| fast | Efficient (limited-time free for paid users) | 0.0× |

Named-model alternatives (Qwen4-Max, Qwen3.8-Max, DeepSeek-V4-Pro,
GLM-5.3, Kimi-K3.1-Pro and the Flash variants) are listed in
`adapters/qoder/models.yaml`, with multipliers checked 2026-12-01
against the official model-selector page (docs.qoder.com). Change
a tier mapping in `adapters/qoder/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.qoder/agents/` by hand.

## Golden run

No live golden run through Qoder CLI exists yet: the CLI on the
build machine (1.1.103) is installed but not logged in, and there
is no Qoder account on this machine — a golden run needs an
interactive `qoder login` first. The eval matrix (316 × 5
harnesses = 1,580 simulated cells) proves every skill reaches the
`.qoder/` view intact; it is a parity check, not a live run, and
is labelled simulated everywhere.
