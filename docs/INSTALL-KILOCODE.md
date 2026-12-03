# Install for Kilo Code

Kilo Code reads its own view: skills in `.kilo/skills/`, agents
in `.kilo/agents/`, workflows in `.kilo/commands/`, rules in
`.kilo/rules/`, project config in `.kilo/kilo.jsonc`, and the
constitution in `AGENTS.md` — Kilo reads `AGENTS.md` natively
at the project root, so there is no `KILOCODE.md`. There is NO
`.kilocodemodes` file (legacy extension-modes file — the view
is agent-md only), NO `.kilocode/` dir (legacy config dir),
and NO hook file — Kilo has no PreToolUse / tool-call hook
mechanism (step 7), so the secret-scan hook runs as a git
pre-commit check, like OpenClaw, Trae, Zed and Codex. There is
NO translator script: nothing to translate, because no Kilo
event carries a tool call.

Why its own copies: PROVED from the installed CLI, not
assumed. Kilo implements Agent Skills natively (SKILL.md with
YAML frontmatter carrying `name:` + `description:`, name must
match the parent directory), and discovery scans
`.kilo/skills/`, `.agents/skills/` and `.claude/skills/` in the
project without config — but every shared `.agents/skills/`
copy starts with the HTML generated header, and Kilo's
frontmatter parse needs `---` on line 1. PROVED 2026-12-03
with the installed 7.8.40: `kilo debug skill` in the repo
listed 0 of the 316 core skills from the shared copies (only
the builtin `kilo-config` skill); a discriminating probe in a
scratch project then showed a skill from `.agents/skills/`
WITH the HTML header is NOT discovered, the same skill with
the header stripped IS discovered, and a `.kilo/skills/` copy
with the generated marker as a YAML comment inside the
frontmatter IS discovered. So the view carries its own
`.kilo/skills/` copies with the YAML-comment marker (the file
still starts with `---`), exactly the Gemini, Qoder, Kimi,
Zed, Qwen, Trae, Kiro, CodeBuddy, Grok, Pi, Adal and Hermes
shape. Longest core description is 156 chars (0 of 316 over
Kilo's 1024-char cap); largest skill file is 60,379 bytes.
`kilo debug skill` in the repo lists 317 entries — the 316
project skills plus the builtin `kilo-config`.

One Kilo-specific detail: the agent name comes from the
FILENAME, not frontmatter — sync strips the core `name:` line
and writes no `name:` line into `.kilo/agents/<name>.md`.
The `model:` line IS the binding: Kilo pins a model per agent
in `provider/model` format (the agent docs + the installed
CLI's own `kilo-config` skill both show `model:` pinning a
specific model that way), so sync writes one `model:` line
per agent, tier-resolved from `adapters/kilocode/models.yaml`.
Every agent carries `mode: all` — every core agent is both
user-selectable and delegable; no primary/subagent split is
made here. No `permission:` map is generated: no per-role
permission derivation exists in `core/`, and inventing one
from role names would be a guess — Kilo's defaults apply
(ask on first use per tool; `kilo run --auto` auto-approves
for the golden run). A per-role permission derivation is an
open item, not a hidden default.

Rules are plain Markdown files in `.kilo/rules/` (no
frontmatter — the generated header is an HTML comment, not
frontmatter), the rule text unchanged below the header (the
Grok shape), and every rule is ALSO wired as an
`instructions` entry in the project `.kilo/kilo.jsonc` (one
entry per rule file, paths only). Precedence: agent prompt >
project instructions > `AGENTS.md` > global.

Commands are workflows: `.kilo/commands/<name>.md` is the
slash command `/<name>`. Fresh frontmatter per command:
`description` (from core, json.dumps-quoted so strict YAML
holds), `agent` (the FIRST `agent:` step in the core chain —
the one that starts the run; 25 of the 110 commands have more
than one distinct agent in the chain, and the rest of the
chain runs by delegation from the body), `model`
(tier-resolved — per-workflow model binding). The core
frontmatter fields `name:` / `cost:` / `model_tier:` /
`group:` do NOT ride along: the name comes from the
filename, `cost:` and `group:` are DevPeak-internal metadata
Kilo has no field for, and `model_tier:` is replaced by
`model:`. Body = the core command body verbatim (the Chain
table + steps — the loop follows the chain, it does not
assume command names match skill names 1:1; measured 94 of
110 differ, the OpenClaw caveat). `/goal` is reserved in
Kilo (a command named `goal` is ignored under that name) —
no core command is named `goal`, so nothing collides.

The project `.kilo/kilo.jsonc` is generated as STRICT JSON
(a valid JSONC subset) so the fresh-install test can parse
it: `$schema`, `model` (the default-tier model from
`models.yaml`), `default_agent: "code"` (Kilo's own built-in
default primary agent), `instructions` (one entry per rule
file). It carries NO secrets and NO `{env:...}` — a project
kilo.jsonc containing any `{env:...}` reference is REJECTED
as a whole (its model and permission rules silently stop
applying), so provider config lives ONLY in the global
`~/.config/kilo/kilo.jsonc` (step 2). `kilo debug config`
proves this shape on the installed 7.8.40: exit 0, no
error/warning, the `$generated` first key silently stripped
from the resolved output, relative instruction paths resolved
to absolute, `model` + `default_agent` resolved as written.

And the copies are an install source, not a live directory
to point Kilo at for skills alone: Kilo loads `.kilo/` +
`AGENTS.md` from the agent's working directory. Copy the
whole `.kilo/` directory and `AGENTS.md` into your project
(step 4) and make the project the agent's working directory
(`kilo run --dir <project>`).

## Steps

1. Install the Kilo CLI, from https://kilo.ai/ (Kilo Code —
   the `kilo` CLI, Node, MIT, github.com/Kilo-Org/kilocode,
   a fork of Roo Code rebuilt on OpenCode, acquired by
   Anaconda Jul 2026). The npm package is `@kilocode/cli`
   (latest 7.8.40, checked 2026-12-03):

   ```bash
   npm install -g --prefix ~/.local @kilocode/cli@7.8.40
   kilo --version # -> 7.8.40
   ```

   The install on the studio's build machine (2026-12-03,
   on Sir's go) took 44 s, exit 0 first try, 3 packages, at
   `~/.local/bin/kilo` (bins `kilo` + `kilocode` both
   linked). The OpenClaw EPERM-chown lesson did NOT bite
   here (no `--no-bin-links` needed this time) — but if a
   future install fails with EPERM `chown` on a bin file,
   retry with `--no-bin-links` (worked for OpenClaw;
   `--unsafe-perm` never took effect on this VM). The npm
   account suspension (iamshimanto, 72 h from 2026-12-03
   14:20 +06) does not block installs (read-only allows
   install/browse). The shell installer
   `curl -fsSL https://kilo.ai/cli/install
   | bash` needs its own explicit go — do NOT use it. The VS Code extension
   is `kilocode.Kilo-Code` (~1.78M installs, 4.5 stars) —
   CLI-first in this landing; the extension side is NOT
   proved (needs VS Code + Xvfb on this VM, same class of
   work as the blocked VS Code/Zed runs).

   Version watch: npm `next: 1.0.8` suggests a v1 line is
   coming, and the CLI ships near-daily releases — re-check
   `npm view @kilocode/cli version` at build time and pin
   the exact version installed (7.8.40 here).

2. Get a model. The tiers in `adapters/kilocode/models.yaml`
   are CANDIDATE, not settled: strong
   `anthropic/claude-opus-5-5`, default
   `anthropic/claude-sonnet-5-5`, fast
   `anthropic/claude-haiku-5-5`. `kilo models anthropic` on
   the installed 7.8.40 returns "Provider not found:
   anthropic" with no Anthropic key configured, so the
   provider is not loaded and the ids cannot be checked
   against `kilo models <provider>` yet — re-check once an
   Anthropic key exists. Kilo model ids are always
   `provider/model`; 500+ models are claimed. No prices are
   claimed here.

   A third-party-model path exists and is proved at landing
   (see "Golden run" below): Kilo takes a custom
   OpenAI-compatible provider in the GLOBAL
   `~/.config/kilo/kilo.jsonc` — the provider block MUST be
   there, never in the project config (see the top of this
   page). The LLMSwitch block shape, from the research:

   ```jsonc
   {
     "providers": {
       "llmswitch": {
         "baseURL": "http://127.0.0.1:18099/v1",
         "apiKey": "{env:LLMSWITCH_GATEWAY_KEY}",
         "models": [
           {
             "id": "nvidia:stepfun-ai/step-5-preview",
             "name": "Step-5-Preview (LLMSwitch)",
             "limit": { "context": 131072, "output": 16384 }
           }
         ]
       }
     }
   }
   ```

   The `apiKey: "{env:...}"` form is the proved one on the installed
   7.8.40 — `kilo debug config` resolves the provider block
   (`apiKey` shows `""` when the var is unset, no error/warning) and
   `kilo models llmswitch` lists
   `llmswitch/nvidia:stepfun-ai/step-5-preview`; the `env: [...]`
   variant was not needed and not tested. A custom model entry
   needs a `limit.context` / `limit.output` block or Kilo's
   automatic context compaction turns off and long sessions
   fall over with no obvious cause; the research example
   values (131072/16384) are unverified against the
   gateway's model card — check the relay's `/v1/models`
   response first. Telemetry is ON by default — disable in
   the GLOBAL kilo.jsonc (`{ "experimental": {
   "openTelemetry": false } }`), not in the generated
   project file.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Kilo view and the constitution into your
   project, and make the project the agent's working
   directory:

   ```bash
   cp -r .kilo <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316), agents (123), commands
   (110), rules (35) and the project `kilo.jsonc` — and
   nothing else, by design (no `.kilocodemodes`, no
   `KILOCODE.md`, no plugin, no translator; see the top of
   this page). There is no `KILOCODE.md` to copy — Kilo
   reads `AGENTS.md` natively — and no `.kilocode/` dir:
   config is `.kilo/` in the project + global
   `~/.config/kilo/kilo.jsonc`. Verify the view loads with
   `kilo debug skill` (expect 316 project skills + the
   builtin `kilo-config` = 317 entries) and `kilo debug
   config` (exit 0, project `model` + `default_agent` +
   `instructions` resolved).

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

6. Wire the secret-scan hook — it is a git pre-commit check,
   NOT a Kilo hook. Kilo has NO shell-hook system (no
   PreToolUse / JSON-over-stdin / exit-code-2-to-block
   contract). The secret-scan needs a TypeScript PLUGIN
   (`.kilo/plugin/devpeak-secret-scan.ts`,
   `tool.execute.before` throws to block) — a NEW build
   item, bigger than the hooks.json translators the other
   harnesses use, and NOT built in this landing. Until then,
   install the studio check as a pre-commit hook in your
   project (the same shape as OpenClaw, Trae, Zed and
   Codex):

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
   secret blocked, clean file passed. And `kilo run --pure`
   skips external plugins, so the golden run must NEVER use
   `--pure` once the plugin exists.

7. Talk to your agent. Headless, first-class — no VS Code,
   no Xvfb:

   ```bash
   kilo run "Run /start: a task tracker with login, lists and due dates" --auto --format json -m anthropic/claude-sonnet-5-5 --agent code --dir <your-project>
   ```

   `kilo run` has NO `--timeout` flag — wrap the call with
   the shell `timeout` command. Exit 0 does NOT mean the
   task was done (a model that edited nothing also exits 0),
   so every golden-run step must be verified on disk. No
   `--message-file` either — the prompt goes as a positional
   argument. Other flags: `--command <name>` to run a
   workflow, `-c/--continue` and `-s/--session` to resume,
   `--fork`, `--thinking`, `--variant`, `--attach`, `--port`.
   The agent follows the loop's chain from `AGENTS.md`
   (`## Commands` roster) and invokes the skills each step
   names; the rules in `AGENTS.md` + the `instructions`
   entries load (precedence: agent prompt > project
   instructions > `AGENTS.md` > global).

## 5-minute quickstart

1. Install for your harness (above) and make your project
   the agent's working directory.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief. (In
   Kilo the loop is invoked by naming the step — `/start`,
   `/brief`, `/spec`, `/crud`, `/tdd`, `/review`, `/release`
   — and the agent follows the chain in `AGENTS.md` to the
   skill each step names; the workflow files in
   `.kilo/commands/` are the slash commands.)
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the workflow (`/brief` runs
   `agent:producer` + `skill:project-brief`, `/spec` runs
   `skill:spec-writer`, and so on down the chain). Each step
   hands its output to the next; do not skip a step, and do
   not merge before the chain's review step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed and the
pre-commit hook installed (step 6), stage a file carrying a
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

The live path is NOT proved: no golden run exists yet, so
the hook has been proved only through the pre-commit install
the fresh-install test runs (shim + package byte-identical,
staged secret blocked, clean file passed), not through a
real Kilo session. The TypeScript plugin that blocks writes
inside a Kilo session (`.kilo/plugin/`,
`tool.execute.before`) is a separate build, not a generated
file — if Sir wants the secret scan fail-closed inside Kilo
instead of at pre-commit, that is the build to order.

## Models

Kilo models are picked per agent file (`model:` in
`.kilo/agents/<name>.md`) and per workflow (`model:` in
`.kilo/commands/<name>.md`), tier-resolved from
`adapters/kilocode/models.yaml`. The tier mapping below is
CANDIDATE — `kilo models anthropic` returns "Provider not
found: anthropic" with no Anthropic key configured, so the
ids are NOT verified against the CLI's catalog; re-check
once a real Anthropic key exists.

| Tier | Kilo Code model | Notes |
| --- | --- | --- |
| strong | anthropic/claude-opus-5-5 | Flagship reasoning model; directors, architect, security lead, code reviewer |
| default | anthropic/claude-sonnet-5-5 | Standard model; leads and most specialists |
| fast | anthropic/claude-haiku-5-5 | Cheap, fast model; docs, changelog, formatting, scaffolding |

Alternatives recorded in `adapters/kilocode/models.yaml`:
`anthropic/claude-fable-5-1` and `openai/gpt-6-astra`
(strong-tier alternatives in circulation Nov 2026);
frontier names in circulation Nov 2026: GPT-6 Astra,
Claude Fable 5.1, Gemini 3.8 Flash. No prices are listed.
Change a tier mapping in `adapters/kilocode/models.yaml`
and re-run `scripts/sync_harnesses.py` — then rebuild any
project that copied the view; never edit a generated file
by hand.

## Golden run

**NOT RUN YET — the loop is a separate later step on Sir's
go.** The CLI is installed (7.8.40, 2026-12-03, on Sir's
go). The LLMSwitch provider path is proved at landing
(RELAY-OK in 27.5s + file-write PROBE-OK, 8 bytes, in 40s —
see PROOF-LOG.md §2 in
`workspace/devpeak-live-tests-proof/wave4-kilocode/`), so
the loop can run headless via `kilo run --auto --format
json` with Step-5-Preview serving every tier through the
relay — but that proves harness mechanics, NOT a
Kilo/Anthropic model, and the loop itself has not run. The
`limit` values (131072/16384) stay the research example —
the gateway's model card carries no context fields. The
golden run (the standard loop `/start` → `/brief` → `/spec`
→ `/crud` → `/tdd` → `/review` → `/release` on the loans
feature, workflows invoked as `/<name>`, chains followed
from `AGENTS.md`, headless via `kilo run --auto --format
json -m <provider/model> --agent <name> --dir <work>`,
wrapped in shell `timeout` since `kilo run` has no
`--timeout` flag, every step verified on disk since exit 0
does not mean done) needs Sir's go first. A real-model run
needs a real provider key via Secure Vault (Sir's call).

What was provable without a run IS proved: the view
generates from core/ (sync drift zero), every skill reaches
the view intact (5,688/5,688 simulated cells — a parity
check, not a live run, labelled simulated everywhere),
every skill is discovered by the installed CLI itself
(`kilo debug skill`: 317 entries — 316 project skills + the
builtin `kilo-config`), every agent file parses under Kilo's
frontmatter shape with a tier model + `mode: all` (123/123),
every command file parses with `description:` + `agent:` +
`model:` and its body verbatim from core/ (110/110), every
rule is plain Markdown with text unchanged (35/35), the
project `kilo.jsonc` parses as JSON with the default-tier
model + one `instructions` entry per rule file and no
`{env:...}` / no `apiKey`, and the pre-commit hook proof
(shim + package byte-identical, staged secret blocked,
clean file passed). Full evidence in
`workspace/devpeak-live-tests-proof/wave4-kilocode/`
(PROOF-LOG.md).
