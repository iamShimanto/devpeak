# Install for Hermes

Hermes reads its own view: skills in `.hermes/skills/` — and
nothing else is copied, because Hermes has no other file
surface — and the constitution in `AGENTS.md`. Hermes reads
`AGENTS.md` at the workspace root at session start (one
project instructions file per session — first match wins:
`.hermes.md` -> `AGENTS.override.md` -> `AGENTS.md` ->
`CLAUDE.md` -> `.cursorrules`; the context-files doc), so
there is no `HERMES.md` — and a `.hermes.md` must NEVER be
generated: it outranks `AGENTS.md` and would shadow the
constitution. There is NO agents dir (no project agent-file
dir is documented — subagents are anonymous `delegate_task`
children, routed by ONE global `delegation.provider` /
`delegation.model`), NO commands dir (no custom slash-command
dir is documented — custom slash commands come from plugins;
every installed skill IS a slash command), NO rules dir
(rules reach Hermes only as the `AGENTS.md` roster, exactly
like OpenClaw, Pi and Adal), and NO project settings file
(all settings live in the user profile
`~/.hermes/config.yaml` + `~/.hermes/.env`). The hook is a
real mechanism here (unlike Trae): a `pre_tool_call` entry
in the USER's `~/.hermes/config.yaml` (step 7) — Hermes
loads shell hooks from the profile config.yaml only; there
is no project hook file.

Why its own copies: from Hermes's own docs, not assumed.
The skills doc (hermes-agent.nousresearch.com/docs/
user-guide/features/skills, "SKILL.md Format") shows
SKILL.md starting with `---` frontmatter carrying `name:` +
`description:` (the only two required fields), and the
loader's validator (tools/skill_manager_tool.py::
_validate_frontmatter) requires `---` as the first bytes —
while every shared `.agents/skills/` copy starts with the
HTML generated header, so Hermes's frontmatter parse would
fail on every one of the 316. The `.hermes/skills/` copies
are the core files with the generated marker as a YAML
comment inside the frontmatter (the file still starts with
`---`), exactly the Gemini/Qoder/Kimi/Zed/Qwen/Trae/Kiro/
CodeBuddy/Grok/Pi/Adal shape. Hermes loads project skills
from `.hermes/skills/` (Hermes-native location, highest
precedence: project > local `~/.hermes/skills/` >
`skills.create_dir` > `external_dirs`) and
`.agents/skills/` (cross-tool convention) — NOT from
`.agents/skills/` as a Hermes view, so its own copies are
required, not optional. The view is FLAT
(`.hermes/skills/<name>/SKILL.md`): the skills doc's
"Project-Local Skills" lists the project dirs with NO
required category level — skills are addressed by relative
path inside the skills dir, and a category folder is
optional nesting (the bundled catalog groups by category;
the core skills carry no category field, so none is
invented here).

One gate, recorded not hidden: project skills do NOT
auto-load from an arbitrary cloned repo. The first run in
a repo with project skills shows "run `hermes skills trust`
to enable them" — trust is stored in
`skills.trusted_project_dirs` in `~/.hermes/config.yaml`,
and cron / API / ACP surfaces never auto-trust — so the
view is only live after one `hermes skills trust` in the
repo (step 5). Without it the skills never load, silently.

Description cap: the validator ceiling is 1024 chars (the
≤60-char rule is the house authoring standard, NOT the
loader cap — the /learn section calls it "the house
authoring standards"); the longest core description was
measured at 227 chars during landing (pentest-run), 0 of
316 over 1024. Full SKILL.md size cap is 100,000 chars
enforced (MAX_SKILL_CONTENT_CHARS); the largest core skill
file was measured at 60,379 bytes during landing
(studio-help), 0 of 316 over the cap.

One Hermes-specific detail, and it is the opposite of Pi's
and CodeBuddy's: sync writes NO `model:` line anywhere.
There is no agent file to write one into (see above), and
whether a per-agent `model:` can be pinned is UNVERIFIED —
no agent-file surface is documented at all, so there is
nothing to verify a binding against. The tier resolution
lives only in `adapters/hermes/models.yaml` for the session
model (`model.default` in `~/.hermes/config.yaml`, `/model`
in-session, `-m`/`--model` headless) and the subagent route
(`delegation.model`). Do not hand-add a `model:` line to a
generated skill — skills carry no model field in Hermes; if
a later docs version (or a real-CLI probe) reveals a project
agent file, add the dir then — do not invent one now.

And the copies are an install source, not a live directory
to point Hermes at for skills alone: Hermes loads skills
from `.hermes/skills/` in the project. Copy the whole
`.hermes/` directory into your project (step 4).

## Name — read this before assuming which "Hermes" this is

The name is shared and three different things carry it:
(1) THIS harness — Nous Research's Hermes Agent, the agent
framework (docs hermes-agent.nousresearch.com, `hermes`
CLI, repo github.com/NousResearch/hermes-agent). (2)
Hermes-4 — Nous Research's own model family (Hermes-4-70B,
Hermes-4-405B), served through the Nous Portal — the SAME
org's chat/reasoning models, but the official docs warn
they are NOT recommended for use inside Hermes Agent
("chat/reasoning models, not tool-call-tuned ... for agent
work, pick a frontier agentic model") — so no tier below
maps to a Hermes-4 model, and a Hermes model must never be
assumed to be the harness's model. (3) Meta's Hermes — the
JavaScript engine for React Native — unrelated, no agent,
no CLI. This adapter targets (1).

## Steps

1. Install Hermes, from https://hermes-agent.nousresearch.com
   (Nous Research's open-source agent framework — the CLI is
   `hermes`, MIT-licensed; docs
   hermes-agent.nousresearch.com/docs/, repo
   github.com/NousResearch/hermes-agent). The install route
   is the POSIX source installer from the Hermes site:

   ```bash
   curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
   ```

   (Linux / macOS / WSL2 shell installer — the installer URL
   answers HTTP 200, checked 2026-12-02; there is also a
   Windows PowerShell installer, Desktop packages for macOS /
   Windows / Linux AppImage, the Docker image
   `nousresearch/hermes-agent:stable`, and Termux APT on
   aarch64 Android.) The installer clones the source to
   `~/.hermes/hermes-agent/`, puts the launcher at
   `~/.local/bin/hermes`, and lands on the latest stable
   release — v0.23.5 (27 Nov 2026), checked 2026-12-02 — so
   no version pin is needed. There is NO npm package and NO
   PyPI route in the official install guide — do not invent
   one. Sign in on first run: `hermes setup --portal` (one
   Nous Portal OAuth covers a model plus all four Tool
   Gateway tools) or provider API keys in `~/.hermes/.env`
   (`hermes auth`). Headless: `hermes chat -q "prompt"` /
   `--query` with `-m`/`--model`, `--provider`,
   `--toolsets`, `-s`/`--skills`, and `hermes -z <prompt>`
   is the scripted one-shot.

   On the studio's build machine Hermes **is NOT installed**
   (`which hermes` empty, no `~/.hermes/` — checked
   2026-12-02) and no sign-in exists, so the golden run is
   BLOCKED (see "Golden run" below). Installing needs Sir's
   explicit go naming the exact file — no such go exists.

2. Get a model. The run-with-Nous-Portal guide
   (hermes-agent.nousresearch.com/docs/guides/
   run-hermes-with-nous-portal, §5 "Pick the model you
   actually want", checked 2026-12-02) lists the picks as
   `provider/model` slugs — the tier mapping in
   `adapters/hermes/models.yaml` (strong
   `anthropic/claude-opus-4.6`, default
   `anthropic/claude-sonnet-4.6`, fast
   `deepseek/deepseek-v3.2`, checked 2026-12-02) is what
   `model.default` and `delegation.model` are pointed at at
   build time — that is where the model is actually picked.
   The session model is ONE value, `model.default` in
   `~/.hermes/config.yaml` — point it at the DEFAULT tier;
   the subagent route is ONE value, `delegation.model` —
   point it at the FAST tier (the documented cheap-worker
   example: "use a cheap/fast model for narrowly-scoped
   subtasks"); the STRONG tier is picked per session with
   `/model` when the work needs it. No context sizes and no
   per-model prices are claimed here: the Portal pages name
   no per-model context or price table (checked 2026-12-02),
   so none are invented. Re-pick from `/model` at build time
   — the catalog moves with provider releases (the 4.6
   family is current as of 2026-12-02, with Opus 4.7 already
   in the Portal catalog table). Two discrepancies, recorded
   in `adapters/hermes/models.yaml`: the Portal integration
   page names `deepseek/deepseek-v4-pro` as the
   cost-effective coder while the run guide names
   `deepseek/deepseek-v3.2` (v3.2 is the tier pick; v4-pro
   is the recorded alternative — re-probe before switching),
   and the catalog table lists Opus 4.7 while the guide's
   explicit heavyweight pick is `anthropic/claude-opus-4.6`
   (the slug `anthropic/claude-opus-4.7` is INFERRED from the
   table's family name, never quoted in the docs, so it is
   NOT used — re-probe before treating it as a tier
   mapping). And Hermes-4 is NOT a tier mapping (see "Name"
   above).

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Hermes view and the constitution into your project:

   ```bash
   cp -r .hermes <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316) — and nothing else, because
   Hermes has no other file surface. There is no `HERMES.md`
   to copy — Hermes reads `AGENTS.md` natively, at session
   start — and no agents / commands / rules / settings dirs:
   no project agent-file dir, no custom-command dir, no rules
   dir and no project settings file are documented for Hermes
   (the full rule text lives in `core/rules/` and the shared
   `.agents/rules/` view, read on demand — a recorded gap,
   not a hidden one). The hook template is copied separately
   in step 7 — it is a user-settings snippet, not part of the
   view. Do NOT create a `.hermes.md` in the project: it
   outranks `AGENTS.md` and would shadow the constitution.

5. Trust the project, then check the provenance record. From
   inside the project, run:

   ```bash
   hermes skills trust
   ```

   Project skills do NOT auto-load from an arbitrary cloned
   repo — without this step the 316 skills never load,
   silently, and no error is shown after the first-run
   notice. Trust is stored in `skills.trusted_project_dirs`
   in `~/.hermes/config.yaml`; cron / API / ACP surfaces
   never auto-trust. Then check the provenance record before
   installing: every skill lists its author, licence, golden
   run, static eval, and harness limits in
   `core/shield/PROVENANCE.md`, and the record must match the
   skills on disk:

   ```bash
   python3 scripts/peak_shield.py --check-provenance
   ```

   If the check fails, do not install — the record and the skills
   have drifted, and something in the copy is not what it claims to
   be.

6. Point the model tiers at the adapter table. In
   `~/.hermes/config.yaml`, set the session model to the
   DEFAULT tier and the subagent route to the FAST tier:

   ```yaml
   model:
     provider: anthropic
     default: anthropic/claude-sonnet-4.6
   delegation:
     provider: deepseek
     model: deepseek/deepseek-v3.2
   ```

   (`hermes config set model.default
   anthropic/claude-sonnet-4.6` does the same from the CLI;
   `hermes model` opens the picker; `/model <slug>` switches
   mid-session.) The STRONG tier (`anthropic/claude-opus-4.6`)
   is picked per session with `/model` when the work needs
   it. Change a tier mapping in
   `adapters/hermes/models.yaml` and re-run
   `scripts/sync_harnesses.py` — never edit
   `.hermes/skills/*.md` or `~/.hermes/config.yaml` by hand
   for a tier change.

7. Wire the secret-scan hook — it is a real Hermes hook, not a
   pre-commit check, but it is NOT a generated file. Hermes
   loads shell hooks from the `hooks:` block in the profile
   `~/.hermes/config.yaml` ONLY (the Event Hooks doc:
   "Declare shell-script hooks in your profile's
   `config.yaml`"). Merge the snippet from
   `adapters/hermes/hooks-config.yaml.tmpl` into
   `~/.hermes/config.yaml` (copy the file into your project
   first if you want it versioned — the fresh-install test
   copies it as `hooks-config.yaml.tmpl` — then merge its
   `hooks` object into the user settings file; do not paste
   the whole file over your settings, it is a fragment, not
   a full settings file), then restart / re-open a session.
   The hook is one `pre_tool_call` entry, matcher
   `write_file|patch` (a regex over tool names — the hooks
   doc's own worked example uses
   "terminal|write_file|patch"; `terminal` is NOT in the
   matcher here: a terminal call carries a shell command, not
   file content, and the studio's hook checks write/edit
   content only), running `python3
   scripts/hermes_hook_translate.py` (the hook command runs
   from the session's project directory, so the relative path
   resolves when the project is the DevPeak repo — see the
   open item below) with the event as JSON on stdin, timeout
   30 s. Keep the `scripts/` folder in the project (or copy
   the translator and the `core/hooks/` engine and point the
   hook at them — the translator resolves the engine relative
   to its own location). Hermes runs the hook and feeds it the
   event (`hook_event_name`, `tool_name`, `tool_input`,
   `session_id`, `cwd`, `profile`, `extra` — snake_case); an
   exit code of 2 from the translator blocks the write or
   edit (stderr, first 400 chars, becomes the reason), 0
   allows it. FAIL-OPEN, recorded in
   `adapters/hermes/adapter.yaml`: Hermes's docs say
   "malformed JSON, ordinary non-zero exit codes, and
   timeouts fail open by default" — so the translator caps
   its engine call at 25 s inside the 30 s hook timeout, and
   every failure path allows, preserving the studio's
   fail-open translator design. `fail_closed: true` is
   deliberately NOT set in the template: Hermes HAS the
   option (pre_tool_call only — it turns a crashed /
   timed-out hook into a block), but the studio's
   translators are fail-open by design, and setting it would
   turn a crashed checker into a blocked agent. Opt in by
   adding the one line if you want that policy. First use of
   the (event, command) pair prompts for consent, recorded in
   `~/.hermes/shell-hooks-allowlist.json` (or pre-approve with
   `hooks_auto_accept: true`, `--accept-hooks`, or
   `HERMES_ACCEPT_HOOKS=1`). Verify the hook fires with:

   ```bash
   hermes hooks test pre_tool_call --for-tool write_file
   hermes hooks doctor
   ```

   One caveat, recorded in `adapters/hermes/adapter.yaml`:
   the hook command's subprocess cwd is NOT stated in the
   official docs (the hooks doc says the subprocess runs with
   the profile's HERMES_HOME, which is env, not cwd) — the
   template's relative `python3
   scripts/hermes_hook_translate.py` assumes the hook runs
   from the session's project directory (the Adal precedent).
   If the real CLI runs hooks from another cwd, the relative
   path fails and the hook fails open (warn, proceed) —
   SILENTLY never running. Re-probe with the real CLI
   (`hermes hooks test` names the failure; `hermes hooks
   doctor` checks exec bit + allowlist + timing); until then
   use the absolute path to your checkout in the `command:`
   line if the relative path does not fire. Without the merge
   + consent the hook never runs, silently — the template is
   only live once it is in `~/.hermes/config.yaml`, the
   first-use consent is approved, and the session is
   restarted.

8. Open your project in Hermes (`hermes` in the project root,
   or `hermes chat -q "..."` headless). Skills are discovered
   from `.hermes/skills/` and auto-invoked on description
   match, or triggered directly as slash commands
   (`/skill-name`, up to 5 chained); the model comes from
   `model.default` (step 6) and subagents from
   `delegation.model`; the constitution comes from
   `AGENTS.md`, read at session start. There is no subagent
   file to dispatch and no custom command to invoke — the
   loop runs by following the chain in `AGENTS.md`: every
   core command is a chain (`agent:<name>` + `skill:<name>`
   steps) and every skill a chain names exists in
   `.hermes/skills/`. Bots are the named-agent surface, but
   their model pin lives in a user profile dir under
   `~/.hermes/profiles/<name>/`, created via the Desktop New
   Agent dialog — sync writes no bot profiles, and no tier
   is bound per bot here.

## 5-minute quickstart

1. Install for your harness (above) and open your project in
   Hermes.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by following the chain in `AGENTS.md` (the
   command names the skills it runs; the agent reads the skill
   from `.hermes/skills/` and follows it step by step, or
   trigger a skill directly with `/skill-name`). Each command names
   the skills it runs. (Command names do NOT match skill names
   1:1 — measured 94 of the 110 command names are not skill dir
   names, with the repo's own helpers, 2026-12-02 — the
   OpenClaw/Pi landings recorded 85, which does not reproduce
   under any of the three matching definitions tried, see the
   Adal proof log §7 — so the chain in `AGENTS.md`, not a name
   match, is what runs.)

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed, feed the
translator a Hermes-shaped event directly (the hook is run
here exactly as Hermes runs it: one JSON event on stdin,
exit 2 blocks). Generate a realistic-looking fake (the hook
allows placeholders by design — a value containing `example`
is treated as a stand-in, so `sk-live-EXAMPLE-DO-NOT-USE`
passes even with no hook installed and proves nothing):

```bash
python3 -c "import secrets, json; print(json.dumps({'hook_event_name': 'pre_tool_call', 'tool_name': 'write_file', 'tool_input': {'path': 'planted.py', 'content': 'api_key = \"sk-live-' + secrets.token_hex(20) + '\"'}}))" | python3 scripts/hermes_hook_translate.py; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`, on
stderr) and `exit=2` — and the secret value is never printed. A
clean write must pass with `exit=0` and no output:

```bash
echo '{"hook_event_name": "pre_tool_call", "tool_name": "write_file", "tool_input": {"path": "clean.py", "content": "print(\"hello devpeak\")\n"}}' | python3 scripts/hermes_hook_translate.py; echo "exit=$?"
```

The same probe covers `write_file` with the content in `text`
(secret → 2, clean → 0 — the `text` spelling is the
translator's fallback), `patch` under all six old/new spellings
(secret in `new_string` → 2 under `old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`, `oldStr`/`newStr`,
`oldText`/`newText`, `oldString`/`newString` — Hermes's
`tool_input` field names ARE documented (`write_file(path,
content)`, `patch(mode, path, old_string?, new_string?)`), but
patch also has multi-file / V4A forms whose exact arg shape is
NOT documented, so every spelling is covered and the live shape
is unprobed), and `patch` via the `edits` array (secret in any
entry's `newText` → 2 — the translator runs one engine call
per entry, so a secret in the second entry blocks too).
`read_file` and `terminal` must exit 0 without invoking the
hook, and a write with no content / an edit with no new text
must exit 0 rather than blocking on a guess. The live path is
NOT proved: no golden run exists yet (the CLI is not
installed), so the hook has been proved only through the
translator probes and the studio tests, not through a real
Hermes tool call — and the template itself is unmerged and
unrun (no Hermes install, no `~/.hermes/config.yaml` on this
machine).

## Models

Hermes models are picked per session from `/model` (or
`-m`/`--model` headless) — the tier mapping below uses the
official run-with-Nous-Portal guide §5
(hermes-agent.nousresearch.com/docs/guides/
run-hermes-with-nous-portal), checked 2026-12-02. There is
no per-agent `model:` line: no agent-file surface is
documented, so whether a per-agent model can be pinned is
UNVERIFIED (see above).

| Tier | Hermes model | Notes |
| --- | --- | --- |
| strong | anthropic/claude-opus-4.6 | Claude Opus 4.6, heavyweight, "heavyweight for hard problems" |
| default | anthropic/claude-sonnet-4.6 | Claude Sonnet 4.6, "best general-purpose agentic"; also the session default (`model.default`) |
| fast | deepseek/deepseek-v3.2 | DeepSeek V3.2, "cost-effective coder"; also the subagent route (`delegation.model`) |

No context sizes and no per-model prices are claimed here:
the Portal pages name no per-model context or price table
(checked 2026-12-02), so none are invented. Alternatives
recorded in `adapters/hermes/models.yaml`: the Portal
integration page names `deepseek/deepseek-v4-pro` as the
cost-effective coder (vs v3.2 in the run guide), the catalog
table lists Opus 4.7 (slug inferred, not quoted), and the
same pages name `openai/gpt-5.4`, `openai/gpt-5.5-pro`,
`google/gemini-3-pro-preview` and `google/gemini-2.5-pro`
as agent-work picks — recorded as alternatives, not tier
mappings. Hermes-4 (Hermes-4-70B, Hermes-4-405B) is NOT a
tier mapping: the official docs warn Hermes-4 models are
"chat/reasoning models, not tool-call-tuned" and "not
recommended for use inside Hermes Agent". A custom
OpenAI-compatible endpoint can be added via
`custom_providers` in config.yaml (and `delegation.base_url`
/ `api_key` / `model` sends subagents directly to one),
which is the UNVERIFIED LLMSwitch candidate in
`adapters/hermes/adapter.yaml`, not a tier mapping. Change a
tier mapping in `adapters/hermes/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit
`.hermes/skills/*.md` or `~/.hermes/config.yaml` by hand
for a tier change.

## Golden run

**BLOCKED 2026-12-02 — CLI not installed, no sign-in.** The
Hermes CLI is not installed on the studio's build machine
(`which hermes` empty, no `~/.hermes/` — checked
2026-12-02) and sign-in via Nous Portal OAuth (`hermes setup
--portal`) or provider API keys in `~/.hermes/.env` does not
exist. Installing needs Sir's explicit go naming the exact
file (the POSIX source installer from the Hermes site — there
is no npm package and no PyPI route in the official install
guide) — no such go exists, and none was taken. A
third-party-model path is a CANDIDATE, not a claim: Hermes
supports custom OpenAI-compatible endpoints via
`custom_providers` in config.yaml and `delegation.base_url` /
`api_key` / `model`, but that was not proved on this machine
— and even if LLMSwitch could serve it, that would prove
harness mechanics, NOT the Hermes model. The golden run (the
standard loop `/start` → `/brief` → `/spec` → `/crud` →
`/tdd` → `/review` → `/release` on the loans feature, skills
invoked from `.hermes/skills/` by following the chain in
`AGENTS.md`, headless via `hermes chat -q "..."` or `hermes
-z <prompt>` if the CLI is installed) needs the install +
sign-in first. The CLI's headless path itself is documented
and real — `hermes chat -q "prompt"` / `--query` with
`-m`/`--model`, `--provider`, `--toolsets`, `-s`/`--skills`,
and `hermes -z <prompt>` as the scripted one-shot — so once
the install + auth exist, the run is a normal headless run,
not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (5,372/5,372 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill
installs under Hermes's own documented layout (frontmatter
check 316/316, the tier table mapping three tiers to three
distinct `provider/model` slugs, the hook template wiring
the translator on pre_tool_call, and no `HERMES.md`, no
`.hermes.md`, no `.hermes/agents/`, no `.hermes/commands/`,
no `.hermes/rules/`, no `.hermes/settings.json` and no
`.hermes/config.yaml` + fresh-install `hermes-settings`
branch), every skill description measured (longest 227
chars, pentest-run — 0 of 316 over Hermes's 1024-char
validator ceiling; largest skill file 60,379 bytes, 0 of 316
over the 100,000-char cap), and the hook translator blocks a
planted secret (write_file content / `text`, patch under all
six spellings, patch via the `edits` array incl. a secret in
the second entry → exit 2) and passes clean writes and reads
(exit 0). Full evidence in
`workspace/devpeak-live-tests-proof/wave3-hermes/`
(PROOF-LOG.md).
