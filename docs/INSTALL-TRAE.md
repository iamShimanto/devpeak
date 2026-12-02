# Install for Trae

Trae reads its own view: skills in `.trae/skills/`, subagents in
`.trae/agents/`, rules in `.trae/rules/`, and the constitution in
`AGENTS.md` — Trae reads `AGENTS.md` natively from the project
root (the rules doc says "Trae automatically reads AGENTS.md",
and an Import Settings toggle imports it as a rule), so there is
no `TRAE.md`. There is no commands directory and no settings
file: Trae commands are created in IDE Settings → Commands and
stored in the IDE, not in a project file, so the loop runs by
asking Trae to follow the canonical command files in
`.agents/commands/`; and Trae has no documented hook mechanism
at all, so the secret-scan hook runs as a git pre-commit check
(step 7), not as a setting.

Why its own copies: PROVED from Trae's own docs, not assumed.
The skills doc (docs.trae.ai/ide/skills) shows
`.trae/skills/<name>/SKILL.md` starting with `---` frontmatter
carrying `name:` and `description:` — and every shared
`.agents/skills/` copy starts with the HTML generated header, so
Trae's frontmatter parse fails on every one of the 316. The
`.trae/skills/` copies are the core files with the generated
marker as a YAML comment inside the frontmatter (the file still
starts with `---`), exactly the Gemini/Qoder/Kimi/Zed/Qwen
shape. The same holds for subagents: the subagents doc shows
`.trae/agents/<name>.md` with frontmatter `name:`,
`description:`, `model:`, `tools:`, `disallowedTools:` and
`mcpServers:` — and `model:` binds the model, so the tier
resolution sync writes is a real binding here, like Qwen.
Trae also reads `.agents/skills/` when the "Read skills from
.agents" toggle is on, but `.trae/` wins on clash, and the
shared copies carry the HTML header Trae cannot parse — so the
toggle is not a substitute for the `.trae/` copies.

And the copies are an install source, not a live directory to
point Trae at for skills alone: Trae loads skills from
`.trae/skills/` in the project (and, with the toggle,
`.agents/skills/`), subagents from `.trae/agents/` — but only
when the Beta "Enable Subagents Directory" toggle is on — and
rules from `.trae/rules/` (nesting at most 3 levels). Copy the
whole `.trae/` directory into your project (step 4) and turn the
toggle on (step 5).

## Steps

1. Install Trae (macOS / Windows / Linux), from
   https://www.trae.ai/ — the download page offers the macOS
   installer, the Windows installer, and Linux `.deb` / `.rpm`
   packages. Sign in with a Trae account: the IDE requires a
   Trae account sign-in before the agent runs (the FAQ says
   "You need to sign in with your Trae account to access the
   full capabilities of Trae"; without sign-in the chat is
   limited). Trae is a VS Code-based IDE, so the layout, key
   bindings and extensions will feel familiar to VS Code users.

   On the studio's build machine Trae is **not installed** —
   installing it needs Sir's go (it is an installer, and the
   Trae download is a GUI package, not a headless binary). The
   golden run is blocked until this step happens; do not fake
   it.

2. Get a model. Trae's built-in models are chosen in IDE
   Settings and billed through the Trae plan — there is no API
   key slot for the built-ins and no project settings file that
   names a model. The tier mapping in
   `adapters/trae/models.yaml` (strong `gpt-5.4`, default
   `Dola-Seed-2.0-Code`, fast `gemini-3-flash-solo`, checked
   2026-12-02 from the subagents doc's "Trae Built-in Models"
   table) is what sync writes into each agent's `model:`
   frontmatter — that is where the model is actually picked per
   agent. Re-check the subagents doc's model table before a
   launch: Trae retires models regularly, and the same doc
   lists models that are no longer supported under "Deprecated
   Models". The models doc lists fewer built-in models than the
   subagents table; the adapter follows the subagents table
   and flags the discrepancy.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Trae view and the constitution into your project:

   ```bash
   cp -r .trae <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316), subagents (123) and rules
   (35). There is no commands directory to copy — commands are
   IDE-managed — and no settings file.

5. Turn on the subagents toggle. In Trae: Settings → the Beta
   section → enable "Enable Subagents Directory" (the
   subagents doc: "After enabling the Subagents Directory
   feature in Settings > Beta, you can click the Subagents
   icon in the sidebar to open the Subagents interface").
   Without the toggle, `.trae/agents/` does not load — skills
   and rules load without it. The "Read skills from .agents"
   toggle is not needed: `.trae/skills/` is read directly.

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

7. Wire the secret-scan hook — as a git pre-commit check. Trae
   has no hook mechanism, so there is no setting to write: copy
   the hook into your project's git hooks and make it executable:

   ```bash
   cp core/hooks/studio-check.py .git/hooks/pre-commit
   cp -r core/hooks/studio_check .git/hooks/studio_check
   chmod +x .git/hooks/pre-commit
   ```

   Git runs it with no arguments and stdin from /dev/null, and
   the hook falls back to the staged files in that mode. Keep the
   `core/` folder in the project (or copy the script and point
   the install at it). The installed shim must be byte-identical
   to the hook — check with `cmp .git/hooks/pre-commit
   core/hooks/studio-check.py` — and every .py file in the
   installed `studio_check/` package byte-identical to
   `core/hooks/studio_check/` (the shim imports the package from
   its own directory, so a shim alone cannot run).

8. Open your project in Trae. Skills are discovered from
   `.trae/skills/` and invoked from the chat as `/<name>`
   (the skills doc's invocation is the slash command); subagents
   are picked from the Subagents interface (each agent's
   `model:` frontmatter binds its model — the default agent is
   what the chat uses unless a subagent is picked). The rules in
   `.trae/rules/` apply with `alwaysApply: true` — the studio's
   rules are always on — and the constitution comes from
   `AGENTS.md`. If your project carries a `.trae/rules/` file
   that conflicts with a rule, the deeper/nested rule wins per
   the rules doc's priority (nesting at most 3 levels); do not
   stack a second rules file that contradicts the studio's.

## 5-minute quickstart

Trae has no custom slash commands of its own, so the loop runs
through skills and command files:

1. Install for your harness (above) and open your project in
   Trae.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by asking Trae to follow the command file:
   "follow `.agents/commands/brief.md`", then `spec.md`,
   `crud.md`, `tdd.md`, `review.md`, `release.md`, in order.
   Each command names the skill it runs; the agent reads the
   skill from `.trae/skills/` and follows it step by step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch git repo with the view installed and the
hook in `.git/hooks/pre-commit`, generate a realistic-looking
fake (the hook allows placeholders by design — a value
containing `example` is treated as a stand-in, so
`sk-live-EXAMPLE-DO-NOT-USE` passes even with no hook installed
and proves nothing):

```bash
python3 -c "import secrets; print('api_key = \"sk-live-' + secrets.token_hex(20) + '\"')" > planted.py
git add planted.py
./.git/hooks/pre-commit; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`) and
`exit=1` — and the secret value is never printed. A clean staged
file must pass with `exit=0`:

```bash
git reset -q
echo 'print("hello devpeak")' > clean.py
git add clean.py
./.git/hooks/pre-commit; echo "exit=$?"
```

The hook is run here exactly as git runs it: no arguments, stdin
from /dev/null (the proof run used `stdin` from `/dev/null`
explicitly). If the hook never fires, check that the installed
shim is byte-identical to `core/hooks/studio-check.py` (`cmp`),
that the `studio_check/` package sits next to it with every
.py file byte-identical to `core/hooks/studio_check/`, and
that the shim is executable. A real `git commit` firing the hook
is the final proof — this environment quarantines repo hooks in
temp repos, so the direct invocation above is the proof that
runs here; prove the commit path on a machine without that
quarantine.

## Models

Trae models are bound per agent from the `model:` frontmatter
field sync writes into `.trae/agents/<name>.md`. The tier
mapping below uses Trae Built-in Models (billed through the
Trae plan), checked 2026-12-02 from the subagents doc's model
table — the models doc lists fewer models and is the weaker
source, so re-check both before a launch.

| Tier | Trae model | Notes |
| --- | --- | --- |
| strong | gpt-5.4 | GPT-5.4, the flagship in the subagents table |
| default | Dola-Seed-2.0-Code | Trae's flagship coding model in the table |
| fast | gemini-3-flash-solo | Lightweight model in the table |

Alternatives from the same table: minimax-m3, minimax-m2.7,
kimi-k2.5, deepseek-v3.2, gemini-3.1-pro, gemini_2.5_flash.
There is no context-window or price table for Trae's built-in
models in the official docs — no context or price column is
claimed here. Change a tier mapping in
`adapters/trae/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.trae/agents/*.md`
by hand.

## Golden run

**BLOCKED, honestly recorded — no headless path and no install.**
Trae is a GUI IDE with no individual-plan CLI: the only CLI
Trae documents is Enterprise-only `traecli` (installed by
piping a download into a shell — needs Sir's go, and the
Enterprise plan is not what Sir has), and a third-party blog's "Solo CLI"
claim is unverified and contradicted by the official docs,
which never mention a Solo CLI. Trae is not installed on the
build machine (GUI package install needs Sir's go), and the
IDE requires a Trae account sign-in before the agent runs, so
even an installed IDE needs Sir's sign-in. The golden run
(the standard loop `/start` → `/brief` → `/spec` → `/crud` →
`/tdd` → `/review` → `/release` on the loans feature, skills
invoked as `/<name>`, command files followed by asking Trae to
follow `.agents/commands/<name>.md`) needs all three first.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (3,160/3,160 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill and agent
installs under Trae's own documented layout (frontmatter
check 316/316 + 123/123 + fresh-install `trae-precommit`
branch), every rule carries `alwaysApply: true`, and the
pre-commit hook blocks a staged secret and passes a clean file.

A candidate path, NOT proved: the separate open-source
`trae-agent` CLI (MIT, github.com/bytedance/trae-agent —
`trae-cli run`, YAML config, `base_url` supports
OpenAI-compatible endpoints, so Sir's LLMSwitch gateway could
in principle serve it). It needs `uv` (not installed here) +
git clone + `uv sync` + a provider key — the install needs
Sir's go — and whether it reads `.trae/skills/` or `AGENTS.md`
is unverified (its README does not mention skills discovery,
and no source search in its repo proved a `.trae/` lookup).
Until that is proved, it is not a golden-run path. Full
evidence in `workspace/devpeak-live-tests-proof/wave2-trae/`
(PROOF-LOG.md + `trae-agent-source-check.txt`,
`hook-trae-runs.log`, `models-check.txt`).
