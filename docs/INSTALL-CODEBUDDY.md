# Install for CodeBuddy

CodeBuddy reads its own view: skills in `.codebuddy/skills/`,
subagents in `.codebuddy/agents/`, rules in `.codebuddy/rules/`,
commands in `.codebuddy/commands/`, the hook and model in
`.codebuddy/settings.json`, and the constitution in `AGENTS.md` —
CodeBuddy reads `AGENTS.md` natively from the project root when
no `CODEBUDDY.md` exists (the memory doc: "CODEBUDDY.md if
present, else AGENTS.md"), so there is no `CODEBUDDY.md`. Unlike
Kiro and Trae, CodeBuddy HAS a project-file command mechanism —
`.codebuddy/commands/<name>.md` is invoked as `/<name>`, with
nested directories as `/group:command`. The hook is a real
mechanism here (unlike Trae): one PreToolUse hook in
`.codebuddy/settings.json` (step 6).

Why its own copies: PROVED from CodeBuddy's own docs, not
assumed. The skills doc (codebuddy.cn/docs/cli/skills) shows
`.codebuddy/skills/<name>/SKILL.md` starting with `---`
frontmatter carrying `name:` and `description:` — and every
shared `.agents/skills/` copy starts with the HTML generated
header, so CodeBuddy's frontmatter parse fails on every one of
the 316. The `.codebuddy/skills/` copies are the core files with
the generated marker as a YAML comment inside the frontmatter
(the file still starts with `---`), exactly the
Gemini/Qoder/Kimi/Zed/Qwen/Trae/Kiro shape. The same holds for
subagents: the subagents doc
(tencentcloud.com/document/product/1316/84444) shows
`.codebuddy/agents/<name>.md` with frontmatter `name:`,
`description:`, `tools:`, `model:`, `permissionMode:`,
`skills:`, `mcpServers:`, `disallowedTools:`, `effort:`,
`maxTurns:`, `background:` and `memory:` — and `model:` BINDS
the model, so the tier resolution sync writes is a real binding
here, like Qwen, Trae and Kiro. Rules carry `alwaysApply:` +
`paths:` frontmatter; commands carry `description:` +
`argument-hint:` + `allowed-tools:` with `$ARGUMENTS` in the
body.

And the copies are an install source, not a live directory to
point CodeBuddy at for skills alone: CodeBuddy loads skills
from `.codebuddy/skills/` in the project, subagents from
`.codebuddy/agents/`, rules from `.codebuddy/rules/`, commands
from `.codebuddy/commands/` and the hook from
`.codebuddy/settings.json`. Copy the whole `.codebuddy/`
directory into your project (step 4).

One CodeBuddy-specific detail: sync does NOT inject a
`skills:` list into the generated subagents. A 316-name
comma-separated list per agent is unproven against the CLI's
parsing limits and no glob form is documented for that field —
the subagents doc lists `skills:` as names to auto-load, but
with no size or glob behaviour proved. The main session
auto-invokes skills by description match anyway, so the agents
run with the skills available without the list. Do not hand-add
a `skills:` list to a generated agent — if the CLI ever
documents a glob or a limit, change
`scripts/sync_views_wave3.py` and re-run sync.

## Steps

1. Install CodeBuddy CLI, from https://codebuddy.ai/ (Tencent
   Cloud's AI coding assistant — the CLI is `codebuddy`, alias
   `cbc`). The npm package is `@tencent-ai/codebuddy-code`
   (latest 2.188.1, checked 2026-12-02, Node 18.20+ required),
   or Homebrew `brew install
   Tencent-CodeBuddy/tap/codebuddy-code`, or the Beta native
   installer `curl -fsSL
   https://copilot.tencent.com/cli/install.sh | bash`. Sign in
   inside the CLI with `/login` (Tencent account). Headless:
   `codebuddy -p "prompt"` with `--output-format stream-json`,
   `--model`, `--agent`.

   On the studio's build machine CodeBuddy CLI **is NOT
   installed** (`which codebuddy` empty, `~/.local/bin` has no
   codebuddy, `npm ls -g` empty — checked 2026-12-02) and no
   sign-in exists, so the golden run is BLOCKED (see "Golden
   run" below). Installing needs Sir's explicit go naming the
   exact file — no such go exists.

2. Get a model. CodeBuddy's model list is DYNAMIC per account
   — it is read from the vendor `/v3/config` when signed in,
   and there is no single official model-list page. The tier
   mapping in `adapters/codebuddy/models.yaml` (strong
   `claude-opus-5.5`, default `claude-sonnet-5.5`, fast
   `deepseek-v4.1-flash`, checked 2026-12-02 — the China build
   answered all three on the Messages API route when asked
   2026-10-24, and `deepseek-v4.1-flash` served free on both
   builds) is what sync writes into each subagent's `model:`
   frontmatter and into `.codebuddy/settings.json` — that is
   where the model is actually picked. Re-pick from `/model`
   at build time: the China build and the international build
   (workbuddy.ai) list different models — the international
   build's fallback list has NO Claude (GPT-5.5, GPT-5.4,
   GPT-5.3-Codex, Gemini-3.1-Pro, Gemini-3.5-Flash, GLM-5.3 /
   5.2, Hy3, Kimi-K3, Kimi-K2.6, MiniMax-M3) — and no
   context/price table is published, so none is claimed here.
   Aliases the CLI accepts: `sonnet` / `opus`, `lite` /
   `reasoning`, `auto`, `inherit` / `default`.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the CodeBuddy view and the constitution into your project:

   ```bash
   cp -r .codebuddy <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316), subagents (123), rules (35),
   commands (110) and the settings file with the hook wiring.
   There is no `CODEBUDDY.md` to copy — CodeBuddy reads
   `AGENTS.md` natively when none exists.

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

6. Wire the secret-scan hook — it is a real CodeBuddy hook, not a
   pre-commit check. `.codebuddy/settings.json` is already in
   the copied view: `model` (the default tier) and one
   PreToolUse hook, matcher `Write|Edit`, running `python3
   "$CODEBUDDY_PROJECT_DIR"/scripts/codebuddy_hook_translate.py`
   with timeout 30 s. Keep the `scripts/` folder in the project
   (or copy the translator and the `core/hooks/` engine and
   point the settings file at them — the translator resolves
   the engine relative to its own location). CodeBuddy runs the
   command and feeds it the event JSON on stdin; an exit code
   of 2 blocks the write or edit, 0 allows it (other exits are
   non-blocking errors). The matcher is a regex over tool names
   — `Write` matches Write and NotebookWrite, `Edit` matches
   Edit and NotebookEdit — so the notebook tools are caught
   too. The settings file is generated by sync from
   `adapters/codebuddy/hooks-settings.json.tmpl` — never edit it
   by hand. One caveat, recorded in `adapters/codebuddy/
   adapter.yaml`: whether an unknown top-level key (the
   `$generated` marker sync writes first) fails settings.json
   validation is unverified — the settings doc shows no
   validation behaviour, and the CLI was not installed to
   probe it.

7. Open your project in CodeBuddy (`codebuddy` in the project
   root, or `codebuddy -p "..."` headless). Skills are
   discovered from `.codebuddy/skills/` and auto-invoked on
   description match or from the chat as `/<name>`; subagents
   are picked from the agent selector (each subagent's `model:`
   frontmatter binds its model); commands run as `/<name>`
   from `.codebuddy/commands/`; the rules in
   `.codebuddy/rules/` load with `alwaysApply: true` — the
   studio's rules are always on — and the constitution comes
   from `AGENTS.md`.

## 5-minute quickstart

1. Install for your harness (above) and open your project in
   CodeBuddy.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the skill (`/brief`, `/spec`, `/crud`,
   `/tdd`, `/review`, `/release`) or the command of the same
   name from `.codebuddy/commands/`. Each command names the
   skill it runs; the agent reads the skill from
   `.codebuddy/skills/` and follows it step by step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed, feed the
translator a CodeBuddy-shaped event directly (the hook is run
here exactly as CodeBuddy runs it: one JSON event on stdin,
exit 2 blocks). Generate a realistic-looking fake (the hook
allows placeholders by design — a value containing `example`
is treated as a stand-in, so `sk-live-EXAMPLE-DO-NOT-USE`
passes even with no hook installed and proves nothing):

```bash
python3 -c "import secrets, json; print(json.dumps({'hook_event_name': 'PreToolUse', 'cwd': '.', 'session_id': 'probe', 'tool_name': 'Write', 'tool_input': {'file_path': 'planted.py', 'content': 'api_key = \"sk-live-' + secrets.token_hex(20) + '\"'}}))" | python3 scripts/codebuddy_hook_translate.py; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`, on
stderr) and `exit=2` — and the secret value is never printed. A
clean write must pass with `exit=0` and no output:

```bash
echo '{"hook_event_name": "PreToolUse", "cwd": ".", "session_id": "probe", "tool_name": "Write", "tool_input": {"file_path": "clean.py", "content": "print(\"hello devpeak\")\n"}}' | python3 scripts/codebuddy_hook_translate.py; echo "exit=$?"
```

The same probe covers `Write` with the content in `text`
(secret → 2, clean → 0 — the `text` spelling is the
translator's fallback; the hooks reference's own PreToolUse
example shows Write's `tool_input` as `{file_path, content}`)
and `Edit` (secret in `new_string` → 2 under all five
spellings the translator accepts: `old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`,
`oldStr`/`newStr`, `oldText`/`newText` — CodeBuddy's hooks
reference does NOT name Edit's input fields, so the live shape
is unprobed and every spelling is covered). `NotebookWrite`
and `NotebookEdit` must block the same way when they carry
checkable content (the `Write|Edit` matcher catches them).
`Read` and `Bash` must exit 0 without invoking the hook. The
live path is NOT proved: no golden run exists yet (the CLI is
not installed), so the hook has been proved only through the
translator probes and the studio tests, not through a real
CodeBuddy tool call.

## Models

CodeBuddy models are bound per subagent from the `model:`
frontmatter field sync writes into
`.codebuddy/agents/<name>.md`, and the session default comes
from the `model` string in `.codebuddy/settings.json`. The tier
mapping below uses the China build's answered models, checked
2026-12-02 — the list is dynamic per account (read from the
vendor `/v3/config` when signed in), so re-pick from `/model`
at build time.

| Tier | CodeBuddy model | Notes |
| --- | --- | --- |
| strong | claude-opus-5.5 | Claude Opus 5.5, answered on the China build 2026-10-24 |
| default | claude-sonnet-5.5 | Claude Sonnet 5.5, answered on the China build 2026-10-24 |
| fast | deepseek-v4.1-flash | Served free (x0.00) on both builds, ~100M-token daily window |

Alternatives recorded in `adapters/codebuddy/models.yaml`:
Claude Opus 5, Claude Opus 4.8-1m (both answered on the China
build), and the international build's list — GPT-5.5, GPT-5.4,
GPT-5.3-Codex, Gemini-3.1-Pro, Gemini-3.5-Flash, GLM-5.3 /
5.2, Hy3, Kimi-K3, Kimi-K2.6, MiniMax-M3 (no Claude on that
build). No context/price table is published — none is claimed.
Change a tier mapping in `adapters/codebuddy/models.yaml` and
re-run `scripts/sync_harnesses.py` — never edit
`.codebuddy/agents/*.md` or `.codebuddy/settings.json` by hand.

## Golden run

**BLOCKED 2026-12-02 — CLI not installed, no sign-in.** The
CodeBuddy CLI is not installed on the studio's build machine
(`which codebuddy` empty, `~/.local/bin` has no codebuddy,
`npm ls -g` empty) and sign-in via `/login` (Tencent account)
does not exist. Installing needs Sir's explicit go naming the
exact file (`@tencent-ai/codebuddy-code` 2.188.1 via npm, the
Homebrew tap, or the Beta native installer) — no such go
exists, and none was taken. A third-party-model path is
UNVERIFIED on this machine: the official settings doc lists an
`apiKeyHelper`, and third-party guides use
`~/.codebuddy/models.json` + `CODEBUDDY_BASE_URL` /
`CODEBUDDY_API_KEY`, but that was not proved here — and even
if LLMSwitch could serve it, that would prove harness
mechanics, NOT the CodeBuddy model. The golden run (the
standard loop `/start` → `/brief` → `/spec` → `/crud` →
`/tdd` → `/review` → `/release` on the loans feature, skills
invoked as `/<name>`, commands from
`.codebuddy/commands/<name>.md`, headless via `codebuddy -p
"..." --output-format stream-json` if the CLI is installed)
needs the install + sign-in first. The CLI's headless path
itself is documented and real — `codebuddy -p "prompt"` with
`--output-format stream-json`, `--model`, `--agent` — so once
the install + auth exist, the run is a normal headless run,
not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (3,792/3,792 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill, subagent,
rule and command installs under CodeBuddy's own documented
layout (frontmatter check 316/316 + 123/123 + 35/35 + 110/110
+ fresh-install `codebuddy-settings` branch), every subagent
carries its `model:` binding, every rule carries
`alwaysApply: true`, the settings file wires the hook
(PreToolUse, matcher `Write|Edit`, translator, timeout 30) and
names the default model, and the hook translator blocks a
planted secret (Write / Edit under all five spellings,
NotebookWrite / NotebookEdit → exit 2) and passes clean writes
and reads (exit 0). Full evidence in
`workspace/devpeak-live-tests-proof/wave3-codebuddy/`
(PROOF-LOG.md).
