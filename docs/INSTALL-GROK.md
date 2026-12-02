# Install for Grok

Grok reads its own view: skills in `.grok/skills/`, subagents
in `.grok/agents/`, rules in `.grok/rules/`, commands in
`.grok/commands/`, the hook in `.grok/hooks/devpeak.json`, and
the constitution in `AGENTS.md` — Grok reads `AGENTS.md`
natively (the project-rules doc: `AGENTS.md`/`Agents.md`/
`AGENT.md` are walked from cwd to the repo root), so there is
no `GROK.md`. Grok HAS a project-file command mechanism on
the evidence in `adapters/grok/adapter.yaml` — three
third-party references agreeing on `.grok/commands/<name>.md`
invoked as `/<name>` (xAI's own docs pages document
skills-as-commands and user-level `~/.agents/commands/`
discovery, not this dir — the dir is flagged as
third-party-attested, not xAI-documented). The hook is a real
mechanism here (unlike Trae): one PreToolUse hook in
`.grok/hooks/devpeak.json` (step 6). Grok has NO project
settings file — the session model comes from `[models]
default` in `~/.grok/config.toml`, `-m`/`--model`, `/model`,
or `GROK_DEFAULT_MODEL` — so there is no settings file to
copy and no model slot in the view.

Why its own copies: PROVED from Grok's own docs, not
assumed. The skills doc
(docs.grok.com/build/features/skills-plugins-marketplaces)
shows `.grok/skills/<name>/SKILL.md` starting with `---`
frontmatter carrying `name:` and `description:` — and every
shared `.agents/skills/` copy starts with the HTML generated
header, so Grok's frontmatter parse fails on every one of
the 316. The `.grok/skills/` copies are the core files with
the generated marker as a YAML comment inside the frontmatter
(the file still starts with `---`), exactly the
Gemini/Qoder/Kimi/Zed/Qwen/Trae/Kiro/CodeBuddy shape. The
same holds for subagents: the xai-grok-agent crate parses an
agent definition as "a Markdown file with YAML frontmatter"
(`.grok/agents/<name>.md` — `name:` + `description:`
required, `tools:` + `disallowedTools:` in the source's own
frontmatter example), so the shared `.agents/` copies would
fail the same parse. Rules carry NO frontmatter — Grok
STRIPS frontmatter such as globs or `alwaysApply` rather than
applying it (project-rules doc), so the `.grok/rules/` copies
are plain Markdown with the HTML generated header and the rule
text unchanged (the Qoder/Kimi shape), with no `alwaysApply`
builder. Commands carry the core frontmatter verbatim
(`name:`/`cost:`/`model_tier:`/`group:` ride along — Grok's
skills doc says extra keys are ignored).

One Grok-specific detail: sync DOES write a `model:` line
into the generated subagents (from
`adapters/grok/models.yaml`), but whether Grok BINDS a model
from it is UNVERIFIED from the official docs — the skills
doc says SKILL.md accepts `model`, `effort`, `license` and
`compatibility` and does NOT apply them, and the subagents
doc lists no frontmatter fields at all, so the line is
written on the Kimi precedent (Kimi's files carry `model:`
even though Kimi ignores it) and the test pins the line's
presence, not a binding claim. The per-agent knob Grok
documents is `effort` (`low`/`medium`/`high`/`xhigh`/`max`)
— and core agents declare no effort, so sync writes none.
Do not hand-add an `effort:` line to a generated agent — if
a core agent ever declares one, change
`scripts/sync_views_wave3.py` and re-run sync.

And the copies are an install source, not a live directory to
point Grok at for skills alone: Grok loads skills from
`.grok/skills/` in the project, subagents from
`.grok/agents/`, rules from `.grok/rules/`, commands from
`.grok/commands/` and the hook from `.grok/hooks/devpeak.json`.
Copy the whole `.grok/` directory into your project (step 4).

## Steps

1. Install Grok Build, from https://x.ai/ (xAI's coding
   agent — the CLI is `grok`, Rust, Apache 2.0,
   github.com/xai-org/grok-build). The npm package is
   `@xai-official/grok` (latest 1.0.98, checked 2026-12-02,
   Node 20+ required), or the shell installer `curl -fsSL
   https://x.ai/cli/install.sh | bash` (binaries land in
   `~/.grok/bin`), or Windows PowerShell `irm
   https://x.ai/cli/install.ps1 | iex`. Sign in inside the
   CLI with `grok login` (browser OAuth on first launch;
   device code `grok login --device-auth` on SSH) or set
   `XAI_API_KEY` for CI. Headless: `grok -p "prompt"` with
   `--output-format plain/json/streaming-json`, `-m/--model`,
   `-s/--session-id`, `--always-approve`, `--cwd`,
   `--prompt-file`, `--max-turns`, `-c` to resume a session.

   This adapter targets the TERMINAL agent only — NOT the
   desktop app renamed Grok Build on 2026-11-30 (the former
   Cursor editor; its agent config is `bot/agent.ts` with
   `defineAgent`, a different surface entirely).

   On the studio's build machine Grok CLI **is installed**
   (`npm install -g @xai-official/grok@1.0.98`, 2026-12-02
   18:29 on Sir's go, verified `/usr/bin/grok` → `grok
   1.0.98 (11c359439e88)`) but no sign-in exists, so the
   golden run is BLOCKED ON SIGN-IN (see "Golden run"
   below). A VM restart wipes `/usr/bin/grok` (Qwen
   precedent) — reinstall the same package if it is gone.

2. Get a model. Grok's official models page
   (docs.grok.com/developers/models, updated 2026-11-26)
   lists exactly one text model: **`grok-4.7`** — the
   flagship, 500K context, $2.00/1M in / $6.00/1M out,
   reasoning `low`/`medium`/`high` (default)/`xhigh`,
   knowledge cutoff May 2026 — and the Grok 4.7 page
   (updated 2026-11-30) calls it "Grok Build: the default
   model of the coding agent". The tier mapping in
   `adapters/grok/models.yaml` (strong `grok-4.7`, default
   `grok-4.7`, fast `grok-build-0.1`, checked 2026-12-02) is
   what sync writes into each subagent's `model:`
   frontmatter — that is where the model is actually picked.
   `grok-build-0.1` is the dedicated coding model (256K
   context, $1/$2 per 1M, early access since 2026-05-19, in
   Grok Build's model stack since 2026-11-23) — its price
   and context are third-party-reported (grokmag /
   datastudios, Oct–Nov 2026), so re-verify before citing
   them. `grok-4.7 Fast` is the same model on faster infra
   at 2x rates (1.5x long-context), only in Cursor and Grok
   Build, billed through the plan, NOT on the public API and
   NOT in the free tier — no public model id is published,
   so none is invented here. The CLI examples use the id
   `grok-build` (`-m grok-build`, `/model grok-build`,
   `[model] default` in the settings reference) — what it
   resolves to is UNVERIFIED, so it is not a tier value.
   Re-pick from `/model` at build time.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Grok view and the constitution into your project:

   ```bash
   cp -r .grok <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316), subagents (123), rules (35),
   commands (110) and the hook file. There is no `GROK.md`
   to copy — Grok reads `AGENTS.md` natively — and no
   settings file: the session model comes from `[models]
   default` in `~/.grok/config.toml`, `-m`/`--model`,
   `/model`, or `GROK_DEFAULT_MODEL`.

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

6. Wire the secret-scan hook — it is a real Grok hook, not a
   pre-commit check. `.grok/hooks/devpeak.json` is already in
   the copied view: one PreToolUse hook, matcher
   `Write|Edit|write|search_replace`, running `python3
   "$GROK_WORKSPACE_ROOT"/scripts/grok_hook_translate.py`
   with timeout 30 s. Keep the `scripts/` folder in the
   project (or copy the translator and the `core/hooks/`
   engine and point the hook file at them — the translator
   resolves the engine relative to its own location).
   Project hooks require `/hooks-trust` (or `--trust`) on
   first open — Grok records the trust in
   `~/.grok/trusted_folders.toml`. Grok runs the command and
   feeds it the event JSON on stdin (camelCase:
   `hookEventName`, `sessionId`, `cwd`, `workspaceRoot`,
   `toolName`, `toolInput`); an exit code of 2 blocks the
   write or edit, 0 allows it (anything else — timeout,
   crash, malformed output — is fail-open by Grok: "Only an
   explicit `deny` blocks"). The matcher is a regex over
   tool names — the Claude names `Write`/`Edit` are mapped
   to Grok's automatically (the hooks doc: "Claude tool
   names such as Bash, Read, and Edit are mapped to Grok's
   automatically"), so `Write` matches Write and
   NotebookWrite and `Edit` matches Edit and NotebookEdit,
   and the native tools `write` and `search_replace` are
   named explicitly because the regex is case-sensitive in
   the CodeBuddy precedent (if Grok's matcher is
   case-insensitive the extra alternatives are harmless).
   The hook file is generated by sync from
   `adapters/grok/hooks.json.tmpl` — never edit it by hand.
   One caveat, recorded in `adapters/grok/adapter.yaml`:
   `failClosed: true` is deliberately NOT set — Grok offers
   it, but the studio's translators are fail-open by design,
   and the translator caps its engine call at 25 s inside
   the 30 s hook timeout. (Grok's PreToolUse default timeout
   is 5 s; 30 is set explicitly.)

7. Open your project in Grok (`grok` in the project root,
   or `grok -p "..."` headless). Skills are discovered from
   `.grok/skills/` and auto-invoked on description match or
   from the chat as `/<name>`; subagents are picked from the
   agent selector (each subagent's `model:` frontmatter is
   written but its binding is UNVERIFIED — see above);
   commands run as `/<name>` from `.grok/commands/`; the
   rules in `.grok/rules/` load in full (plain Markdown, no
   frontmatter — Grok strips it rather than applying it) and
   the constitution comes from `AGENTS.md`.

## 5-minute quickstart

1. Install for your harness (above) and open your project in
   Grok.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the skill (`/brief`, `/spec`, `/crud`,
   `/tdd`, `/review`, `/release`) or the command of the same
   name from `.grok/commands/`. Each command names the
   skill it runs; the agent reads the skill from
   `.grok/skills/` and follows it step by step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed, feed the
translator a Grok-shaped event directly (the hook is run
here exactly as Grok runs it: one JSON event on stdin,
exit 2 blocks). Generate a realistic-looking fake (the hook
allows placeholders by design — a value containing `example`
is treated as a stand-in, so `sk-live-EXAMPLE-DO-NOT-USE`
passes even with no hook installed and proves nothing):

```bash
python3 -c "import secrets, json; print(json.dumps({'hookEventName': 'PreToolUse', 'cwd': '.', 'workspaceRoot': '.', 'sessionId': 'probe', 'toolName': 'write', 'toolInput': {'file_path': 'planted.py', 'content': 'api_key = \"sk-live-' + secrets.token_hex(20) + '\"'}}))" | python3 scripts/grok_hook_translate.py; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`, on
stderr) and `exit=2` — and the secret value is never printed. A
clean write must pass with `exit=0` and no output:

```bash
echo '{"hookEventName": "PreToolUse", "cwd": ".", "sessionId": "probe", "toolName": "write", "toolInput": {"file_path": "clean.py", "content": "print(\"hello devpeak\")\n"}}' | python3 scripts/grok_hook_translate.py; echo "exit=$?"
```

The same probe covers `Write` with the content in `text`
(secret → 2, clean → 0 — the `text` spelling is the
translator's fallback; Grok's hooks doc shows NO Write
example at all, so the native tools' `tool_input` field names
are UNVERIFIED and every spelling is covered) and `Edit` /
`search_replace` (secret in `new_string` → 2 under all five
spellings the translator accepts: `old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`,
`oldStr`/`newStr`, `oldText`/`newText` — Grok's hooks doc
shows only a Bash-matcher example, so the live shape is
unprobed and every spelling is covered). `NotebookWrite`
and `NotebookEdit` must block the same way when they carry
checkable content (the `Write|Edit` matcher catches them).
`read_file` and `bash` must exit 0 without invoking the hook,
and a snake_case Write event must block too (the fallback
for a Claude-shaped event). The live path is NOT proved: no
golden run exists yet (the CLI is not installed), so the hook
has been proved only through the translator probes and the
studio tests, not through a real Grok tool call.

## Models

Grok models are written per subagent from the `model:`
frontmatter field sync writes into
`.grok/agents/<name>.md` — whether Grok BINDS a model from
that field is UNVERIFIED (see above) — and the session
default comes from `[models] default` in
`~/.grok/config.toml`, `-m`/`--model`, `/model`, or
`GROK_DEFAULT_MODEL`. The tier mapping below uses the
official models page, checked 2026-12-02.

| Tier | Grok model | Notes |
| --- | --- | --- |
| strong | grok-4.7 | Flagship, 500K context, $2.00/1M in / $6.00/1M out, reasoning low/medium/high (default)/xhigh, knowledge cutoff May 2026; the Grok 4.7 page calls it "Grok Build: the default model of the coding agent" |
| default | grok-4.7 | Same as strong — one flagship model |
| fast | grok-build-0.1 | Dedicated coding model, 256K context, $1/$2 per 1M (third-party-reported, re-verify), early access since 2026-05-19, in Grok Build's model stack since 2026-11-23 |

Alternatives recorded in `adapters/grok/models.yaml`:
`grok-build` (the id the CLI examples use — `-m grok-build`,
`/model grok-build` — what it resolves to is UNVERIFIED) and
Grok 4.7 Fast (same model, faster infra, 2x rates, only in
Cursor and Grok Build, billed through the plan, NOT on the
public API, NOT in the free tier — no public model id
published, none invented). Change a tier mapping in
`adapters/grok/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit
`.grok/agents/*.md` or `.grok/hooks/devpeak.json` by hand.

## Golden run

**BLOCKED ON SIGN-IN 2026-12-02 — CLI installed, no sign-in.** The
Grok CLI is installed on the studio's build machine
(`npm install -g @xai-official/grok@1.0.98`, 2026-12-02 18:29
on Sir's go, verified `/usr/bin/grok` → `grok 1.0.98
(11c359439e88)`) but sign-in via browser OAuth (`grok
login`) or `XAI_API_KEY` does not exist. A headless probe the
same day (18:31) was refused by the CLI itself — `Error: Not
signed in. To authenticate without a browser, run: grok login
--device-code` (exit 1, stdout empty). No sign-in was
attempted: `grok login --device-code` was NOT run (that
starts a sign-in on Sir's behalf). What unblocks it is
exactly one of: `grok login --device-code` (Sir completes it
in his own browser), `grok login` (browser OAuth), or
`XAI_API_KEY`. A third-party-model path is a CANDIDATE, not
a claim: Grok natively supports custom / BYOK models
(`[model.<name>]` in `~/.grok/config.toml` with `base_url` +
`env_key`), but that was not proved on this machine — and
even if LLMSwitch could serve it, that would prove harness
mechanics, NOT the Grok model. The golden run (the standard
loop `/start` → `/brief` → `/spec` → `/crud` → `/tdd` →
`/review` → `/release` on the loans feature, skills invoked
as `/<name>`, commands from `.grok/commands/<name>.md`,
headless via `grok -p "..." --output-format streaming-json`)
needs the sign-in first (the install is done). The CLI's headless path itself is documented and real —
`grok -p "prompt"` with `--output-format plain/json/
streaming-json`, `-m/--model`, `-s/--session-id`,
`--always-approve`, `--cwd`, `--prompt-file`, `--max-turns`,
`-c` to resume — so once the auth exists, the run
is a normal headless run, not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (4,108/4,108 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill, subagent,
rule and command installs under Grok's own documented layout
(frontmatter check 316/316 + 123/123 + 35/35 + 110/110
+ fresh-install `grok-hooks` branch), every subagent carries
its `model:` line (binding UNVERIFIED — flagged, not
claimed), every rule is plain Markdown with no frontmatter,
the hook file wires the hook (PreToolUse, matcher
`Write|Edit|write|search_replace`, translator, timeout 30)
and there is no `GROK.md` and no settings file, and the hook
translator blocks a planted secret (Write / Edit under all
five spellings, native `write` / `search_replace`,
NotebookWrite / NotebookEdit → exit 2) and passes clean writes
and reads (exit 0). Full evidence in
`workspace/devpeak-live-tests-proof/wave3-grok/`
(PROOF-LOG.md).
