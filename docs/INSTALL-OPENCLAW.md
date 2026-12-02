# Install for OpenClaw

OpenClaw reads its own view: skills in `skills/` (the
workspace skill root — see below) and the constitution in
`AGENTS.md` — OpenClaw reads `AGENTS.md` natively as the
first bootstrap file, injected in every session including
subagents, so there is no `OPENCLAW.md`. There are NO agent
files (agents are config roster entries, not files), NO
commands dir (OpenClaw has no project-file command
mechanism — skills ARE the slash commands), NO rules dir
(no rules directory exists — the rules reach the agent as
the `AGENTS.md` roster, see below), NO settings file and NO
`.openclaw/` dir (all configuration is global, in
`~/.openclaw/openclaw.json`), and NO hook file — OpenClaw
has no PreToolUse / tool-call hook mechanism (step 6), so
the secret-scan hook runs as a git pre-commit check, like
Trae, Zed and Codex. There is NO translator script: nothing
to translate, because no OpenClaw event carries a tool call.

Why its own copies: PROVED from OpenClaw's own docs, not
assumed. The skill docs (openclaw.cc/en/tools/skills,
clawdocs.org/guides/skill-development) show
`SKILL.md` starting with `---` frontmatter carrying `name:`
and `description:` — on line 1, with no blank lines before
the opening `---` (any YAML error silently prevents
loading), and the parser supports single-line frontmatter
keys only (`src/skills/loading/frontmatter.ts`) — and every
shared `.agents/skills/` copy starts with the HTML generated
header, so OpenClaw's frontmatter parse fails on every one
of the 316. The `skills/` copies are the core files with the
generated marker as a YAML comment inside the frontmatter
(the file still starts with `---`), exactly the
Gemini/Qoder/Kimi/Zed/Qwen/Trae/Kiro/CodeBuddy/Grok shape.
The copies live in the HIGHEST-precedence skill root,
`<workspace>/skills` — above `<workspace>/.agents/skills`
(precedence 2), `~/.agents/skills`, `~/.openclaw/skills`,
bundled skills and `skills.load.extraDirs` — so they win on
a name clash with the shared view anyway. (`.openclaw/skills/`
is NOT a documented root — one third-party article claims it
is project-scoped, but every docs mirror lists only the six
roots above, so no view is written there.)

One OpenClaw-specific detail: there is no agent file to
carry a `model:` line. OpenClaw agents are CONFIG roster
entries (`agents.entries.<id>` in
`~/.openclaw/openclaw.json`, created with `openclaw agents
add <id> --workspace <dir> --model <provider/model>`), and
the per-agent `model:` binding IS verified at config level —
the multi-agent docs show per-agent models binding in config
(alex → `anthropic/claude-opus-5-5`, mia →
`anthropic/claude-haiku-5-5`), and `sessions_spawn` accepts
a per-spawn `model` override — but there is no Markdown
agent file, so sync writes NO agent files and NO `model:`
line anywhere. The tier resolution lives in
`adapters/openclaw/models.yaml` (strong
`anthropic/claude-opus-5-5`, default
`anthropic/claude-sonnet-5-5`, fast
`anthropic/claude-haiku-5-5`, checked 2026-12-02) for the
roster setup in step 5. Do not invent an agent file to carry
it. The 123 core agents are roles the main agent delegates
to by name (the loop's chain names `agent:<name>`); in
OpenClaw that delegation is a `sessions_spawn` to a roster
entry of the same id, or a same-agent spawn following the
role in `AGENTS.md`.

Rules reach OpenClaw only as the `AGENTS.md` roster (all 35
names + one-liners under `## Rules`), NOT as full text —
there is no rules directory for OpenClaw, and no second
copy is generated (a file OpenClaw never reads would drift).
The full rule text lives in `core/rules/` (and the shared
`.agents/rules/` view); the agent reads a rule file from
the repo on demand when a task needs it. That is a recorded
gap, not a hidden one — see `adapters/openclaw/adapter.yaml`.

Commands have no file surface either, and command names do
NOT match skill names 1:1 (measured: 94 of the 110 command
names are not skill dir names — e.g. `/brief` runs
`agent:producer` + `skill:project-brief`). The loop runs by
following the chain: every core command is a chain
(`agent:<name>` + `skill:<name>` steps) recorded in the
generated `AGENTS.md` `## Commands` roster, and every skill
a chain names exists in `skills/` (the studio test proves
every `skill:` ref in every command chain resolves to a dir
in `skills/`). The agent follows the chain from `AGENTS.md`
and invokes the skills by name (`/<skill-name>`, or by
description match — user-invocable skills, the default, are
exposed as slash commands, and
`commands.nativeSkills: "auto"` registers them natively on
Discord/Telegram).

And the copies are an install source, not a live directory to
point OpenClaw at for skills alone: OpenClaw loads skills
from `<workspace>/skills` in the agent's workspace, and
`AGENTS.md` from the workspace root. Copy the whole `skills/`
directory and `AGENTS.md` into your project (step 4) and
make the project the agent's workspace.

## Steps

1. Install OpenClaw, from https://openclaw.ai/ (the
   open-source AI agent gateway — the `openclaw` CLI,
   Node, MIT, github.com/openclaw/openclaw). The npm
   package is `openclaw` (latest 2026.12.1, checked
   2026-12-02, Node 24 recommended, 22.14+ LTS), or the
   shell installer `curl -fsSL https://openclaw.ai/install.sh
   | bash` (it adds Node for you if it is missing), or the
   Windows Hub app / PowerShell installer. Then run the
   setup wizard:

   ```bash
   openclaw onboard --install-daemon
   ```

   The wizard asks for your provider and API key and
   installs the background service (the Gateway listens on
   port 18789; the Control UI is at
   http://127.0.0.1:18789/). Check it is alive with
   `openclaw gateway status` and `openclaw doctor`
   (flags config problems). Config lives at
   `~/.openclaw/openclaw.json` (JSON5 — comments allowed,
   trailing commas OK; the Gateway validates strictly on
   startup, so check a hand edit with `openclaw config
   validate` before restarting).

   On the studio's build machine OpenClaw **is NOT
   installed** (`which openclaw` empty, `~/.local/bin` has
   no openclaw, `npm ls -g` empty, no `~/.openclaw/` —
   checked 2026-12-02) and no sign-in exists, so the golden
   run is BLOCKED (see "Golden run" below). Installing
   needs Sir's explicit go naming the exact file — no such
   go exists.

2. Get a model. OpenClaw is provider-agnostic — a model ref
   is always `provider/model` — and the tiers in
   `adapters/openclaw/models.yaml` (strong
   `anthropic/claude-opus-5-5`, default
   `anthropic/claude-sonnet-5-5`, fast
   `anthropic/claude-haiku-5-5`, checked 2026-12-02) use
   the DEFAULT provider, Anthropic: a fresh Anthropic
   onboard picks `anthropic/claude-opus-5-5`, and with no
   model configured at all the built-in fallback is
   `openai/gpt-6-astra`. Put the key in `~/.openclaw/.env`
   (`ANTHROPIC_API_KEY=...`) — never in `openclaw.json`
   itself — or reuse an existing Claude Code login via the
   `claude-cli/*` route (same model ids under the
   `claude-cli/` prefix, billed through the Claude plan,
   not the API). Verify what is available with
   `openclaw models list --provider anthropic` and
   `openclaw models status`. Re-pick from the picker at
   build time: the catalog moves with the provider, and
   OpenClaw's own docs say "Model prices change often, so
   this page does not list them" — no prices are claimed
   here.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the OpenClaw view and the constitution into your
   project, and make the project the agent's workspace:

   ```bash
   cp -r skills <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316) — and nothing else, by
   design (no agents, commands, rules, settings or hook
   file; see the top of this page). There is no `OPENCLAW.md`
   to copy — OpenClaw reads `AGENTS.md` natively — and no
   `.openclaw/` dir: config is global, in
   `~/.openclaw/openclaw.json`. The project must be the
   agent's workspace for `skills/` + `AGENTS.md` to load:
   set the workspace when you create the agent
   (`openclaw agents add main --workspace <your-project>`
   — the default workspace is `~/.openclaw/workspace`), or
   point `agents.defaults.workspace` at the project. Skills
   are snapshotted when a session starts; `skills.load.watch`
   (on by default) refreshes the list on the next turn after
   a `SKILL.md` is added or changed, including in a running
   session.

5. Build the agent roster (the 123 core agents are roles,
   not files — create one roster entry per role you want
   the main agent to delegate to, with the model for its
   tier from `adapters/openclaw/models.yaml`):

   ```bash
   openclaw agents add studio-director --workspace <your-project> --model anthropic/claude-opus-5-5
   openclaw agents add producer --workspace <your-project> --model anthropic/claude-opus-5-5
   openclaw agents add backend-developer --workspace <your-project> --model anthropic/claude-sonnet-5-5
   openclaw agents add technical-writer --workspace <your-project> --model anthropic/claude-haiku-5-5
   openclaw agents list --bindings
   ```

   With more than one agent the roster needs
   `ownership: "explicit"` and a `systemAgent` for unbound
   traffic (`agents.defaults.systemAgent.agentId`); the
   wizard / `openclaw doctor --fix` writes those. A roster
   entry can also be written directly in
   `~/.openclaw/openclaw.json` under `agents.entries.<id>`
   (`model`, `workspace`, `tools`, `subagents` — per-agent
   `subagents` overrides are `model`, `thinking`,
   `allowAgents`, `delegationMode`, `requireAgentId`; the
   old `agents.list` array is retired and fails validation).
   Subagent caps live under `agents.defaults.subagents`
   (`maxSpawnDepth` 1–5, `maxChildrenPerAgent` 1–20,
   `maxConcurrent`, `runTimeoutSeconds`,
   `archiveAfterMinutes`; `model` defaults to the parent's).
   Verify the roster with `openclaw agents list
   --bindings` — a stale name in `allowAgents` breaks
   spawns, so delete the agent or the listing together.

   If you only need one agent, skip the roster: the
   default single agent (`main`, workspace
   `~/.openclaw/workspace`) runs the whole loop, delegating
   to same-agent spawns that follow the role in `AGENTS.md`.

6. Check the provenance record before installing: every skill lists
   its author, licence, golden run, static eval, and harness limits
   in `core/shield/PROVENANCE.md`, and the record must match the
   skills on disk:

   ```bash
   python3 scripts/peak_shield.py --check-provenance
   ```

   If the check fails, do not install — the record and the skills
   have drifted, and something in the copy is not what it claims to
   be.

7. Wire the secret-scan hook — it is a git pre-commit check,
   NOT an OpenClaw hook. OpenClaw's internal hooks are
   directories with `HOOK.md` + `handler.ts` under
   `<workspace>/hooks/` (or `~/.openclaw/hooks/`, or the
   bundled hooks), enabled explicitly with `openclaw hooks
   enable <name>` — and they fire ONLY on gateway lifecycle
   events (`command:new`, `command:reset`, `command:stop`,
   `message:received`, `message:sent`,
   `session:compact:before/after`, `agent:bootstrap`,
   `gateway:startup/shutdown`, and the rest). There is NO
   tool-call event in that list — no Write/Edit event to
   match against, no exit-code blocking protocol for a tool
   call — so there is no hook file to copy and no translator
   to wire. Blocking a tool call needs a typed plugin hook
   (`api.on(...)` in plugin code), which is a separate build,
   not a generated file. Until then, install the studio
   check as a pre-commit hook in your project (the same
   shape as Trae, Zed and Codex):

   ```bash
   cp core/hooks/studio-check.py .git/hooks/pre-commit
   cp -r core/hooks/studio_check .git/hooks/studio_check
   chmod +x .git/hooks/pre-commit
   ```

   (The shim imports the `studio_check` package from its own
   directory, so a shim alone cannot run — copy both.) Git
   runs it with no arguments and stdin from `/dev/null` on
   every commit; a staged secret blocks the commit (exit 1,
   check named, secret never printed) and a clean commit
   passes (exit 0). The fresh-install test proves exactly
   this install: shim + package byte-identical, staged
   secret blocked, clean file passed.

8. Talk to your agent. The Gateway serves every connected
   channel (Telegram, WhatsApp, Discord, …) from the one
   process, or run a turn from the terminal:

   ```bash
   openclaw agent --agent main --message "Run /start: a task tracker with login, lists and due dates"
   ```

   `--local` runs the embedded agent directly as a one-shot
   (no Gateway needed); `--model <provider/model>` overrides
   the model for the run; `--session-id <id>` keeps one
   conversation across turns; `--json` outputs JSON;
   `--timeout <seconds>` caps the wait (default 600). Skills
   are discovered from `skills/` and auto-invoked on
   description match or from the chat as `/<name>`; the
   agent follows the loop's chain from `AGENTS.md`
   (`## Commands` roster) and invokes the skills each step
   names; subagents are spawned with `sessions_spawn`
   (or `/subagents spawn` in chat) to a roster entry of the
   same id as the role, with its tier model. The rules in
   `AGENTS.md` load in full (the constitution is the first
   bootstrap file, in every session including subagents);
   the full rule text is in `core/rules/` on demand.

## 5-minute quickstart

1. Install for your harness (above) and make your project
   the agent's workspace.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief. (In
   OpenClaw the loop is invoked by naming the step — `/start`,
   `/brief`, `/spec`, `/crud`, `/tdd`, `/review`, `/release`
   — and the agent follows the chain in `AGENTS.md` to the
   skill each step names; there is no command file to run.)
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the skill (`/start`, `/tdd`,
   `/release` are skills themselves; `/brief` runs
   `agent:producer` + `skill:project-brief`, `/spec` runs
   `skill:spec-writer`, and so on down the chain). Each step
   hands its output to the next; do not skip a step, and do
   not merge before the chain's review step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed and the
pre-commit hook installed (step 7), stage a file carrying a
realistic-looking fake (the hook allows placeholders by
design — a value containing `example` is treated as a
stand-in, so `sk-live-EXAMPLE-DO-NOT-USE` passes even with
no hook installed and proves nothing):

```bash
python3 -c "import secrets; print('api_key = \"sk-live-' + secrets.token_hex(24) + '\"')" > planted-secret.py
git add planted-secret.py
git commit -m "probe" # must FAIL, naming generic-secret-assignment, secret never printed
```

That must fail the commit naming the check
(`generic-secret-assignment`) — and the secret value is
never printed. A clean file must commit with exit 0:

```bash
echo 'print("hello devpeak")' > clean.py
git add clean.py
git commit -m "clean" # must PASS
```

The live path is NOT proved: no golden run exists yet
(OpenClaw is not installed), so the hook has been proved
only through the pre-commit install the fresh-install test
runs (shim + package byte-identical, staged secret blocked,
clean file passed), not through a real OpenClaw session.
A typed plugin hook that blocks writes inside the Gateway
(`api.on(...)`) is a separate build, not a generated file —
if Sir wants the secret scan fail-closed inside the Gateway
instead of at pre-commit, that is the build to order.

## Models

OpenClaw models are picked per agent in config, not per
file: `agents.defaults.model` for the baseline, or
`agents.entries.<id>.model` per agent (a plain string, or
`{primary, fallbacks}` for failover), or per run with
`openclaw agent --model <id>` / the `/model` directive in
chat. The tier mapping below uses the OpenClaw docs,
checked 2026-12-02 (Anthropic is the default provider;
refs are always `provider/model`).

| Tier | OpenClaw model | Notes |
| --- | --- | --- |
| strong | anthropic/claude-opus-5-5 | Flagship reasoning model; a fresh Anthropic onboard picks it; directors, architect, security lead, code reviewer |
| default | anthropic/claude-sonnet-5-5 | Standard model; leads and most specialists |
| fast | anthropic/claude-haiku-5-5 | Cheap, fast model; docs, changelog, formatting, scaffolding |

Alternatives recorded in `adapters/openclaw/models.yaml`:
`anthropic/claude-fable-5-1` (a current Anthropic ref in
OpenClaw's docs, no tier assigned) and `openai/gpt-6-astra`
(the built-in fallback when no model is configured at all —
NOT a tier value); the `claude-cli/*` route reuses a Claude
Code login instead of an API key (same model ids under the
`claude-cli/` prefix, billed through the Claude plan). No
prices are listed: OpenClaw's own docs say "Model prices
change often, so this page does not list them". Change a
tier mapping in `adapters/openclaw/models.yaml` and re-run
`scripts/sync_harnesses.py` — then rebuild the roster
(`openclaw agents add` / config edit); never edit a
generated file by hand (there is no agent file to edit).

## Golden run

**BLOCKED 2026-12-02 — not installed, no sign-in.** OpenClaw
is not installed on the studio's build machine
(`which openclaw` empty, `~/.local/bin` has no openclaw,
`npm ls -g` empty, no `~/.openclaw/`) and sign-in via a
provider API key (`ANTHROPIC_API_KEY`) or a Claude CLI login
does not exist. Installing needs Sir's explicit go naming
the exact file (`openclaw` 2026.12.1 via npm, the shell
installer, or the Windows Hub app / PowerShell installer) —
no such go exists, and none was taken. A third-party-model
path is a CANDIDATE, not a claim: OpenClaw is
provider-agnostic by design (any provider with a base URL +
key, `models.providers.<id>` with an OpenAI-compatible
endpoint), so LLMSwitch could serve it — but that was not
proved on this machine, and even if it could, that would
prove harness mechanics, NOT the Claude model. The golden
run (the standard loop `/start` → `/brief` → `/spec` →
`/crud` → `/tdd` → `/review` → `/release` on the loans
feature, skills invoked as `/<name>`, chains followed from
`AGENTS.md`, headless via `openclaw agent --agent main
--message "..."` — `--local` for an embedded one-shot run,
`--session-id` to keep one conversation across turns) needs
the install + sign-in first. The headless path itself is
documented and real — `openclaw agent --agent <id>
--message "..."` with `--model`, `--thinking`, `--timeout`,
`--json`, `--local` — so once the install + auth exist, the
run is a normal CLI run, not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (4,424/4,424 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill
installs under OpenClaw's own documented layout (frontmatter
check 316/316 + fresh-install `openclaw-precommit` branch:
shim + package byte-identical, staged secret blocked, clean
file passed), every `skill:` ref in every command chain
resolves to a dir in `skills/` (so the loop runs without a
commands dir), and there is no `.openclaw/` dir, no
`openclaw.json`, no `OPENCLAW.md` and no translator script
in the view. Full evidence in
`workspace/devpeak-live-tests-proof/wave3-openclaw/`
(PROOF-LOG.md).
