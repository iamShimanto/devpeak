# Install for Pi

Pi reads its own view: skills in `.pi/skills/`, agents in
`.pi/agents/`, prompt templates in `.pi/prompts/`, the
settings in `.pi/settings.json`, the hook as a TypeScript
extension in `.pi/extensions/devpeak-secret-scan.ts`, and
the constitution in `AGENTS.md` — Pi reads `AGENTS.md`
natively (the configuration doc: `AGENTS.md` / `CLAUDE.md`
are loaded from the agent dir, the working dir and parents),
so there is no `PI.md`. Pi HAS a project-file command
mechanism — prompt templates in `.pi/prompts/<name>.md`,
invoked as `/<name>` (docs.pi.dev/latest/prompt-templates).
The hook is a real mechanism here (unlike Trae): a
TypeScript extension on `tool_call` (step 6). Pi has NO
native rules dir — rules reach it only as the `AGENTS.md`
roster, exactly like OpenClaw — so there is no `.pi/rules/`
to copy.

Why its own copies: PROVED from Pi's own docs, not
assumed. The skills doc (docs.pi.dev/latest/skills) shows
`.pi/skills/<name>/SKILL.md` starting with `---`
frontmatter carrying `name:` and `description:` —
description is REQUIRED ("files without it are not loaded"),
names at most 64 chars, descriptions at most 1024 chars —
and every shared `.agents/skills/` copy starts with the
HTML generated header, so Pi's frontmatter parse fails on
every one of the 316. The `.pi/skills/` copies are the core
files with the generated marker as a YAML comment inside
the frontmatter (the file still starts with `---`), exactly
the Gemini/Qoder/Kimi/Zed/Qwen/Trae/Kiro/CodeBuddy/Grok
shape. The same holds for agents: the shipped subagent
example reads agent files as Markdown with YAML frontmatter
(`.pi/agents/<name>.md` — `name:` + `description:`
REQUIRED, files missing either are skipped), so the shared
`.agents/` copies would fail the same parse. Commands carry
the core frontmatter verbatim (`name:`/`cost:`/
`model_tier:`/`group:` ride along — whether the
prompt-template loader ignores extra keys is NOT
documented; if the real CLI rejects them, the view must be
rebuilt with description-only frontmatter, see
`adapters/pi/adapter.yaml`).

One Pi-specific detail, and it is the opposite of Grok's:
sync DOES write a `model:` line into the generated agents
(from `adapters/pi/models.yaml`), and whether Pi BINDS a
model from it is VERIFIED from the official source — the
shipped subagent example's `index.ts` (L531–535) does
`const model = agent.model ?? dispatchDefaults.model; if
(model) args.push("--model", model);` — the agent file's
`model:` is passed as `--model` to the child `pi` process,
and `tools:` as `--tools <csv>`. When `model` is omitted,
the subagent inherits the dispatching session's active
model and thinking level (example README). Do not hand-add
a `tools:` line to a generated agent — core agents declare
no tools, so sync writes none; if a core agent ever
declares one, change `scripts/sync_views_wave3.py` and
re-run sync.

And the agent view has a dependency no other harness has:
Pi core has NO built-in subagent tool. The `.pi/agents/`
files are only live when the subagent example extension
(or an equivalent) is installed — copy the shipped
`subagent/` example from the Pi repo
(`packages/coding-agent/examples/extensions/subagent/`,
Pi >= 1.5.2) into `~/.pi/agent/extensions/` (global) or
`.pi/extensions/` (project) — AND the dispatching prompt
passes `agentScope` `"project"` or `"both"` (it is a
per-call tool parameter, default `"user"`; project agents
need trust + a confirm dialog unless the project dir is
trusted). Without the extension, or with the default
`agentScope`, the agent files sit unread — the tier
resolution is recorded in the file either way. The
example ships workflow prompts (`prompts/implement.md` —
scout → planner → worker — plus `/scout-and-plan` and
`/implement-and-review`).

And the copies are an install source, not a live directory to
point Pi at for skills alone: Pi loads skills from
`.pi/skills/` in the project, agents from `.pi/agents/`,
prompt templates from `.pi/prompts/`, settings from
`.pi/settings.json` and the extension from
`.pi/extensions/`. Copy the whole `.pi/` directory into your
project (step 4).

## Steps

1. Install Pi, from https://pi.dev (Earendil Inc.'s
   open-source terminal coding agent — the CLI is `pi`,
   MIT, github.com/earendil-works/pi, created by Mario
   Zechner). The npm package is
   `@earendil-works/pi-coding-agent` (latest 1.7.0, checked
   2026-12-02, Node.js 22.19+ required), or the shell
   installer `curl -fsSL https://pi.dev/install.sh | sh`,
   or the Nix flake `github:earendil-works/pi/stable`.
   Sign in inside the CLI with `/login` (subscription or
   API key, stored in `~/.pi/agent/auth.json`) or set
   provider env vars. Headless: `pi -p "prompt"` (print
   mode) with `--model`, `--continue`, `/model`,
   `/thinking`, `/reload`, and `pi update` to update.

   On the studio's build machine Pi **is NOT installed**
   (`which pi` empty, no `~/.pi/`, the global npm list is
   empty — checked 2026-12-02) and no sign-in exists, so
   the golden run is BLOCKED (see "Golden run" below).
   Installing needs Sir's explicit go naming the exact
   file — no such go exists.

2. Get a model. Pi's own catalog (pi.dev/models, checked
   2026-12-02) lists the Anthropic flagship family as
   `provider/modelId` refs — the tier mapping in
   `adapters/pi/models.yaml` (strong
   `anthropic/claude-opus-5.5`, default
   `anthropic/claude-sonnet-5.5`, fast
   `anthropic/claude-haiku-5.5`, checked 2026-12-02) is
   what sync writes into each agent's `model:` frontmatter
   and into `.pi/settings.json` as `defaultModel` +
   `defaultProvider` — that is where the model is actually
   picked. All three tiers are 1,000,000-token context:
   opus-5.5 at $4.00/1M in / $20.00/1M out, sonnet-5.5 at
   $2.00/$10.00, haiku-5.5 at $0.10/$0.50. Re-pick from
   `/model` at build time — Pi's bundled catalog is fetched
   from pi.dev and ids move with the Anthropic releases.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Pi view and the constitution into your project:

   ```bash
   cp -r .pi <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316), agents (123), prompt
   templates (110), the settings file and the extension.
   There is no `PI.md` to copy — Pi reads `AGENTS.md`
   natively — and no rules dir: Pi has no native rules
   mechanism, so rules reach it only as the `AGENTS.md`
   roster (the full rule text lives in `core/rules/` and
   the shared `.agents/rules/` view, read on demand).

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

6. Wire the secret-scan hook — it is a real Pi hook, not a
   pre-commit check. `.pi/extensions/devpeak-secret-scan.ts`
   is already in the copied view: a TypeScript extension
   that registers `pi.on("tool_call", ...)` for `write` /
   `edit` and spawns `python3
   scripts/pi_hook_translate.py` (found by walking up from
   the session cwd) with the event as JSON on stdin,
   timeout 25 s. Keep the `scripts/` folder in the project
   (or copy the translator and the `core/hooks/` engine and
   point the extension at them — the translator resolves
   the engine relative to its own location). Extensions are
   auto-discovered from `.pi/extensions/` (project,
   trusted) — the extension is NOT listed in
   `.pi/settings.json`, so it cannot double-load — and
   project extensions need trust on first open, or the file
   is present but never runs, silently. Pi runs the handler
   and feeds it the event (`toolName`, `input`); an exit
   code of 2 from the translator blocks the write or edit
   (the extension returns `{block: true, reason}`), 0
   allows it. FAIL-SAFE, recorded in
   `adapters/pi/adapter.yaml`: Pi's docs say "`tool_call`
   errors block the tool" — a handler that throws BLOCKS
   the write — so the extension never throws: every failure
   path returns undefined (allow), preserving the studio's
   fail-open translator design. The extension file is
   copied verbatim from
   `adapters/pi/devpeak-secret-scan.ts.tmpl` by sync — never
   edit it by hand. One caveat, recorded in
   `adapters/pi/adapter.yaml`: the translator caps its
   engine call at 20 s inside the extension's 25 s spawn
   cap, so a healthy run never trips it.

7. Open your project in Pi (`pi` in the project root, or
   `pi -p "..."` headless). Skills are discovered from
   `.pi/skills/` and auto-invoked on description match or
   from the chat as `/skill:<name>`; agents are dispatched
   through the `subagent` tool (which needs the example
   extension installed and `agentScope` `"project"` /
   `"both"` — see above; each agent's `model:` frontmatter
   IS a real binding here, passed as `--model` to the
   child process); prompt templates run as `/<name>` from
   `.pi/prompts/`; the settings in `.pi/settings.json`
   pick the startup model (`defaultModel`
   `anthropic/claude-sonnet-5.5`, `defaultProvider`
   `anthropic`); the constitution comes from `AGENTS.md`.

## 5-minute quickstart

1. Install for your harness (above) and open your project in
   Pi.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the skill (`/skill:brief`,
   `/skill:spec`, `/skill:crud`, `/skill:tdd`,
   `/skill:review`, `/skill:release`) or the prompt template
   of the same name from `.pi/prompts/`. Each command names
   the skills it runs; the agent reads the skill from
   `.pi/skills/` and follows it step by step. (Command names
   do NOT match skill names 1:1 — measured 94 of the 110
   command names are not skill dir names — so the chain in
   `AGENTS.md`, not a name match, is what runs.)

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed, feed the
translator a Pi-shaped event directly (the hook is run
here exactly as the extension runs it: one JSON event on stdin,
exit 2 blocks). Generate a realistic-looking fake (the hook
allows placeholders by design — a value containing `example`
is treated as a stand-in, so `sk-live-EXAMPLE-DO-NOT-USE`
passes even with no hook installed and proves nothing):

```bash
python3 -c "import secrets, json; print(json.dumps({'toolName': 'write', 'toolInput': {'path': 'planted.py', 'content': 'api_key = \"sk-live-' + secrets.token_hex(20) + '\"'}, 'cwd': '.'}))" | python3 scripts/pi_hook_translate.py; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`, on
stderr) and `exit=2` — and the secret value is never printed. A
clean write must pass with `exit=0` and no output:

```bash
echo '{"toolName": "write", "toolInput": {"path": "clean.py", "content": "print(\"hello devpeak\")\n"}, "cwd": "."}' | python3 scripts/pi_hook_translate.py; echo "exit=$?"
```

The same probe covers `write` with the content in `text`
(secret → 2, clean → 0 — the `text` spelling is the
translator's fallback) and `edit` via the `edits` array
(secret in any entry's `newText` → 2 — the translator runs
one engine call per entry, so a secret in the second entry
blocks too) and the flat old/new spellings (secret in
`newText` → 2 under all five spellings the translator
accepts: `old_string`/`new_string`, `old_str`/`new_str`,
`old_text`/`new_text`, `oldStr`/`newStr`,
`oldText`/`newText` — Pi's `edit` input is `{path, edits:
[...]}` in the current docs and flat `{path, oldText,
newText}` in older docs, so the live shape is unprobed and
every spelling is covered). `read`, `bash` and `grep` must
exit 0 without invoking the hook, and a write with no
content / an edit with no new text must exit 0 rather than
blocking on a guess. The live path is NOT proved: no golden
run exists yet (the CLI is not installed), so the hook has
been proved only through the translator probes and the
studio tests, not through a real Pi tool call — and the
extension file itself is uncompiled and unrun (no Pi
install, no resolvable `@earendil-works/pi-coding-agent`
types on this machine).

## Models

Pi models are written per agent from the `model:`
frontmatter field sync writes into
`.pi/agents/<name>.md` — and the binding IS verified (see
above: the subagent example passes it as `--model`) — and
the session default comes from `defaultModel` in
`.pi/settings.json`. The tier mapping below uses Pi's own
catalog (pi.dev/models), checked 2026-12-02.

| Tier | Pi model | Notes |
| --- | --- | --- |
| strong | anthropic/claude-opus-5.5 | Flagship, 1M context, $4.00/1M in / $20.00/1M out |
| default | anthropic/claude-sonnet-5.5 | Standard, 1M context, $2.00/1M in / $10.00/1M out; also the startup model in .pi/settings.json |
| fast | anthropic/claude-haiku-5.5 | Fast tier, 1M context, $0.10/1M in / $0.50/1M out |

Alternatives recorded in `adapters/pi/models.yaml`: Pi's
catalog lists many other providers (OpenAI, Google, xAI,
Z.ai and more) — the Anthropic family is the tier choice,
not the only option — and a custom OpenAI-compatible
endpoint can be added via `models.json` (baseUrl, api
`openai-completions`, apiKey, models list), which is the
UNVERIFIED LLMSwitch candidate in
`adapters/pi/adapter.yaml`, not a tier mapping. Change a
tier mapping in `adapters/pi/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit
`.pi/agents/*.md` or `.pi/settings.json` by hand.

## Golden run

**BLOCKED 2026-12-02 — CLI not installed, no sign-in.** The
Pi CLI is not installed on the studio's build machine
(`which pi` empty, no `~/.pi/`, the global npm list is
empty) and sign-in via `/login` (subscription or API key)
or provider env vars does not exist. Installing needs
Sir's explicit go naming the exact file
(`@earendil-works/pi-coding-agent` 1.7.0 via npm, the shell
installer at pi.dev/install.sh, or the Nix flake) — no such
go exists, and none was taken. A third-party-model path is
a CANDIDATE, not a claim: Pi supports custom
OpenAI-compatible endpoints via `models.json` (baseUrl, api
`openai-completions`, apiKey, models list), but that was not
proved on this machine — and even if LLMSwitch could serve
it, that would prove harness mechanics, NOT the Pi model.
The golden run (the standard loop `/start` → `/brief` →
`/spec` → `/crud` → `/tdd` → `/review` → `/release` on the
loans feature, skills invoked as `/skill:<name>`, prompt
templates from `.pi/prompts/<name>.md`, headless via `pi -p
"..."` if the CLI is installed, with the subagent example
extension installed and `agentScope` `"project"` / `"both"`
for the agent steps) needs the install + sign-in first.
The CLI's headless path itself is documented and real —
`pi -p "prompt"` with `--model`, `--continue`, `/model`,
`/thinking`, `/reload` — so once the install + auth exist,
the run is a normal headless run, not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (4,740/4,740 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill, agent
and prompt template installs under Pi's own documented layout
(frontmatter check 316/316 + 123/123 + 110/110, every agent
carrying its `model:` line with all three tiers used, the
settings file naming the default model + provider, the
extension file wiring the translator, and no `PI.md` and no
`.pi/rules/` + fresh-install `pi-extension` branch), every
skill description under Pi's 1024-char cap (longest 227
chars, pentest-run, 0 over), and the hook translator blocks
a planted secret (write content / `text`, edit via the
`edits` array incl. a secret in the second entry, edit flat
under all five spellings → exit 2) and passes clean writes
and reads (exit 0). Full evidence in
`workspace/devpeak-live-tests-proof/wave3-pi/`
(PROOF-LOG.md).
