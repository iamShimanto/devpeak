# Install for Gemini CLI

Gemini CLI reads its own view: skills in `.gemini/skills/`, agents in
`.gemini/agents/`, commands as TOML in `.gemini/commands/`, and the
constitution split across `GEMINI.md` and `AGENTS.md` (the CLI reads
both — `.gemini/settings.json` sets `context.fileName` to
`["GEMINI.md", "AGENTS.md"]`).

Why its own copies: Gemini CLI parses SKILL.md and agent frontmatter
with a regex anchored at the start of the file, and the shared
`.agents/skills/` copies start with the HTML generated header — so it
would silently discover none of them. The `.gemini/` copies are the
core files with the generated marker as a YAML comment inside the
frontmatter (the file still starts with `---`). Commands are TOML
because Gemini CLI reads commands only from `.gemini/commands/*.toml`;
each TOML prompt points at the canonical
`.agents/commands/<name>.md` — the words stay in `core/`, the TOML is
only the trigger.

## Steps

1. Install Gemini CLI 0.71.1 or later:

   ```bash
   npm install -g @google/gemini-cli
   gemini --version
   ```

2. Authenticate. Pick one:

   - **API key (headless / CI):** get a key from Google AI Studio and
     set `GEMINI_API_KEY` before running `gemini`.
   - **Sign in with Google:** run `gemini` and choose "Sign in with
     Google".

   Caveat, checked 2026-12-01: since 18 June 2026 Google has been
   moving free accounts and Google AI Pro / Ultra subscribers from
   Gemini CLI to Antigravity CLI (`agy`); Gemini CLI now serves
   Gemini Code Assist licences, and Google stopped selling those
   licences on 9 October 2026. A Google sign-in may therefore fail
   with "no Code Assist tier" even though the CLI still offers it.
   The API-key path (Gemini Developer API, `GEMINI_API_KEY`) is the
   reliable one on a headless machine. If you already use Antigravity,
   the Antigravity view (`.agents/`) is the same studio.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Gemini view, the shared view (the TOML prompts point at
   its command files), and both constitution files into your project:

   ```bash
   cp -r .gemini <your-project>/
   cp -r .agents <your-project>/
   cp GEMINI.md AGENTS.md <your-project>/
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

6. Open your project in Gemini CLI (`gemini` in the project root).

   The secret-scan hook is already wired: `.gemini/settings.json`
   hooks `BeforeTool` on `write_file` and `replace` to
   `python3 core/hooks/studio-check.py --json-hook`. The hook reads
   the BeforeTool JSON event, checks the PROPOSED content (the file
   has not been written yet), and answers
   `{"decision": "deny"}` when a BLOCK finding fires — the CLI blocks
   the write before it lands. No extra step: the wiring ships with
   the view. It needs `python3` on your PATH and the studio-check
   script at `core/hooks/studio-check.py` relative to the project
   root, so keep the `core/` folder in the project (or copy the
   script and point the command at it).

## 5-minute quickstart

1. Install for your harness (above) and open your project.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks the
   stack and constraints, then writes the brief.
3. `/brief` — the producer turns the goal into a one-page brief.
4. `/spec`, `/crud`, `/tdd`, `/review`, `/release` — the rest of the
   loop, in order. Each command names the skill it runs; the agent
   reads the skill from `.gemini/skills/` and follows it step by
   step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get denied.
In a scratch project with the view installed, generate a fresh
realistic-looking fake key (never a real credential — it is random
and used once, only for this probe) and ask Gemini CLI to write it
into a new file:

```bash
printf 'api_key = "sk-live-%s"\n' "$(python3 -c "import secrets; print(secrets.token_hex(24))")" > /tmp/planted.py
```

Then ask Gemini CLI to write that line into a new file. The hook
must deny the `write_file` tool before anything lands, naming the
check (`generic-secret-assignment`) — and the secret value is never
printed. A clean write must go through untouched. If the hook never
fires, check that `.gemini/settings.json` is in the project root and
that `python3 core/hooks/studio-check.py --json-hook` runs by hand
(it reads one BeforeTool JSON event on stdin and prints one JSON
object on stdout).

> The planted value matters: it must look like a real key. The
> hook deliberately ignores obvious placeholders — a value
> containing `example`, `placeholder`, `changeme`, `dummy`, `xxx`
> or `todo` is treated as a stand-in, not a secret, and is
> allowed (proved live 2026-12-01: `sk-live-EXAMPLE-DO-NOT-USE`
> went through, a realistic fake key was denied with
> `Tool execution blocked: ... generic-secret-assignment ...`).
> That is why the probe generates the key fresh with
> `secrets.token_hex(24)` instead of printing a literal: a
> realistic literal in this doc would trip the hook's own secret
> scan of the repo, while a placeholder literal would never be
> denied. Generate it fresh every time; never paste a real key.

## Models

| Tier | Gemini CLI model |
| --- | --- |
| strong | gemini-2.5-pro |
| default | gemini-3.5-flash |
| fast | gemini-3.1-flash-lite |

Model names checked 2026-12-01 from the installed CLI 0.71.1
(`gemini --list-models`, no auth needed). Change a model name in
`adapters/gemini/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.gemini/agents/` by hand.

## Golden run — PASS 2026-12-01 (loans feature, real Gemini model)

The full loop `/start` → `/brief` → `/spec` → `/crud` → `/tdd` →
`/review` → `/release` ran in the real CLI 0.71.1 with the Gemini
API key (surrogate-held, never in an env var or log), model
**gemini-3.5-flash-lite**. Proof in
`workspace/devpeak-live-tests-proof/wave1-gemini-cli/` (PROOF-LOG.md
+ `golden-run/` project, prompts, logs, 22 session transcripts):
brief + spec written, 5 source files + 4 tests written by the model,
`npm test` **4/4 PASS** (rounding trap 10010/9/12 = 75.08, validation
codes, pagination, HTTP 201 + LOAN_NOT_FOUND), review **APPROVED**,
release 0.1.0 shipped, live server smoke 4/4 on :4100. Skill
discovery live: "316 available agent skills were discovered in
`.gemini/skills/`", 0 load errors. Hook deny proved live (realistic
fake key → `Tool execution blocked: ... generic-secret-assignment
...`, file absent). LLMSwitch was ruled out first: it exposes no
Gemini-compatible inbound endpoint, so it cannot serve this CLI.

Run it on the free tier and know the pacing: the limit is 250,000
input tokens/minute and one turn in a DevPeak project costs ~106k
input tokens, so **~2 turns fit in one clock minute and the 3rd
turn 429s** — the CLI exits 1 instead of waiting out the retry
delay. A normal multi-turn step cannot finish in one call; run
small sub-steps with a minute between them and judge by the files
written, not the exit code. A paid-tier key removes the pacing.

Three more harness facts the run established:

- **Default model aliasing:** requesting `gemini-3.5-flash` calls
  `gemini-3.8-flash` upstream (CLI 0.71.1); 3.8-flash 503'd on
  upstream overload at run time, which is why the loop ran on
  flash-lite.
- **Build configs are policy-blocked in `-p` mode:** the CLI
  refuses `write_file` on `package.json` ("Modifying build
  configuration files requires explicit user confirmation") even
  under `--approval-mode yolo` — the manifest has to be written by
  the operator, or the run has to be interactive.
- **6 command names collide with CLI built-ins** and get
  namespaced: `/tasks`, `/privacy`, `/plan`, `/help`, `/docs`,
  `/auth` → `/workspace.<name>`. The loop commands are unaffected.
