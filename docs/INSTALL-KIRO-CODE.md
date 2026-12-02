# Install for Kiro

Kiro reads its own view: skills in `.kiro/skills/`, custom agents
in `.kiro/agents/`, steering in `.kiro/steering/`, the hook in
`.kiro/hooks/devpeak.json`, and the constitution in `AGENTS.md` —
Kiro reads `AGENTS.md` natively from the project root (the steering
doc: "AGENTS.md files are always included" with no inclusion
modes, in the workspace root or `~/.kiro/steering/`), so there is
no `KIRO.md`. There is no commands directory and no project
settings file: Kiro has no project-file command mechanism — the
`/` menu pulls from steering files, agents and skills, so skills
ARE the slash commands — and Kiro CLI settings live in
`~/.kiro/settings/cli.json`. The hook is a real mechanism here
(unlike Trae): one PreToolUse hook in `.kiro/hooks/devpeak.json`
(step 7).

Why its own copies: PROVED from Kiro's own docs, not assumed.
The skills doc (kiro.dev/docs/skills/) shows
`.kiro/skills/<name>/SKILL.md` starting with `---` frontmatter
carrying `name:` and `description:` — and every shared
`.agents/skills/` copy starts with the HTML generated header, so
Kiro's frontmatter parse fails on every one of the 316. The
`.kiro/skills/` copies are the core files with the generated
marker as a YAML comment inside the frontmatter (the file still
starts with `---`), exactly the Gemini/Qoder/Kimi/Zed/Qwen/Trae
shape. The same holds for custom agents: the custom-agents doc
shows `.kiro/agents/<name>.md` with frontmatter `name:`,
`description:`, `model:`, `tools:`, `permissions:` and
`resources:` — and `model:` binds the model, so the tier
resolution sync writes is a real binding here, like Qwen and
Trae. Kiro CLI 3.7.1+ also reads `.agents/skills/`, but
`.kiro/skills/` wins on clash, and the shared copies carry the
HTML header Kiro cannot parse — so the toggle is not a
substitute for the `.kiro/` copies.

And the copies are an install source, not a live directory to
point Kiro at for skills alone: Kiro loads skills from
`.kiro/skills/` in the project, custom agents from
`.kiro/agents/`, steering from `.kiro/steering/` and hooks from
`.kiro/hooks/`. Copy the whole `.kiro/` directory into your
project (step 4).

One Kiro-specific detail: custom agents do NOT auto-include
steering files or skills — the agent docs say so plainly ("Custom
agents do not automatically include steering files or skills").
Sync therefore injects a `resources:` block into every generated
agent (`file://.kiro/steering/**/*.md` +
`skill://.kiro/skills/**/SKILL.md` — the exact URIs from Kiro's
own agent docs), or the agents would run with neither the rules
nor the skills. Known limit: Kiro stops loading resources at 32
files / 100,000 characters (agent configuration reference) — with
35 steering files the glob may stop short; the exact runtime
cutoff is unverified here, and the default agent (which
auto-includes steering) is unaffected. Do not remove the
`resources:` block from a generated agent by hand — change
`scripts/sync_harnesses.py` and re-run sync.

## Steps

1. Install Kiro (IDE or CLI), from https://kiro.dev/ — the IDE
   is Code OSS-based (macOS / Windows / Linux), and the CLI
   installs by piping the installer download into a shell (the
   official command is on cli.kiro.dev/install), or from the zip
   on `desktop-release.q.us-east-1.amazonaws.com`, a `.deb`, or
   Homebrew. Sign in: the IDE and CLI take a
   Builder ID, IAM Identity Center, Google, GitHub or IdP
   sign-in (the CLI's device flow is `kiro-cli login
   --use-device-flow`); a Kiro API key (`ksk_...`, Pro/Pro+/
   Pro Max/Power only, enabled by an admin) works for the CLI
   via the `KIRO_API_KEY` env var. Kiro is a closed AWS
   subscription billed in credits — there is no API-key slot
   for a third-party model and no base-URL setting, so
   LLMSwitch or any other OpenAI-compatible gateway cannot
   serve it (the auth doc lists sign-in only).

   On the studio's build machine Kiro CLI **is installed**
   (3.8.1, `~/.local/bin/kiro-cli`, official installer
   `https://cli.kiro.dev/install`, 2026-12-02 on Sir's go) and
   signed in with Builder ID — the golden run completed
   2026-12-02 (loop complete, release NOT green; see
   "Golden run" below).

2. Get a model. Kiro's models are chosen per agent from the
   `model:` frontmatter sync writes, or from the chat's model
   picker, and billed in credits through the Kiro plan — there
   is no API key slot for the models themselves. The tier
   mapping in `adapters/kiro/models.yaml` (strong
   `claude-opus-5.5`, default `claude-sonnet-5.5`, fast
   `claude-haiku-5.5`, checked 2026-12-02 from
   kiro.dev/docs/models/) is what sync writes into each agent's
   `model:` frontmatter — that is where the model is actually
   picked per agent. Re-check the models doc before a launch:
   Kiro's model table changes, and the same page lists Preview
   and Enterprise-only models (Claude Fable 5.2, GPT 6.2 Astra)
   that are not on a normal plan. The 5.5 model IDs are the
   kebab-case of the display names, proved by Kiro's own docs
   (`model: claude-sonnet-4.6` in the custom-agent docs, and
   `kiro-cli settings chat.defaultModel claude-opus-4.6` in the
   headless doc).

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Kiro view and the constitution into your project:

   ```bash
   cp -r .kiro <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316), custom agents (123),
   steering (35) and the hook file. There is no commands
   directory to copy — skills are the slash commands — and no
   settings file.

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

6. Wire the secret-scan hook — it is a real Kiro hook, not a
   pre-commit check. `.kiro/hooks/devpeak.json` (schema v1) is
   already in the copied view: one PreToolUse hook, matcher
   `write`, running `python3 scripts/kiro_hook_translate.py`
   with timeout 30 s. Keep the `scripts/` folder in the project
   (or copy the translator and the `core/hooks/` engine and
   point the hook file at them — the translator resolves the
   engine relative to its own location). Kiro runs the command
   in the project root and feeds it the event JSON on stdin; an
   exit code of 2 blocks the write or edit, 0 allows it. The
   hook file is generated by sync from
   `adapters/kiro/hooks.json.tmpl` — never edit it by hand.

7. Open your project in Kiro (IDE) or run the CLI in it
   (`kiro-cli chat --v3`). Skills are discovered from
   `.kiro/skills/` and invoked from the chat as `/<name>` (the
   skills doc's invocation is the slash command); custom agents
   are picked from the agent selector (each agent's `model:`
   frontmatter binds its model — the default agent is what the
   chat uses unless a custom agent is picked, and a custom agent
   loads the steering + skills only through its `resources:`
   block). The steering in `.kiro/steering/` applies with
   `inclusion: always` — the studio's rules are always on — and
   the constitution comes from `AGENTS.md`. If your project
   carries a `.kiro/steering/` file that conflicts with a rule,
   the more specific file wins per the steering doc's priority
   (nested directories win over root); do not stack a second
   steering file that contradicts the studio's.

## 5-minute quickstart

Kiro has no custom slash commands of its own, so the loop runs
through skills and command files:

1. Install for your harness (above) and open your project in
   Kiro.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the skill (`/brief`, `/spec`, `/crud`,
   `/tdd`, `/review`, `/release`) or by asking Kiro to follow
   the command file: "follow `.agents/commands/brief.md`", then
   `spec.md`, `crud.md`, `tdd.md`, `review.md`, `release.md`,
   in order. Each command names the skill it runs; the agent
   reads the skill from `.kiro/skills/` and follows it step by
   step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get
blocked. In a scratch project with the view installed, feed the
translator a Kiro-shaped event directly (the hook is run here
exactly as Kiro runs it: one JSON event on stdin, exit 2
blocks). Generate a realistic-looking fake (the hook allows
placeholders by design — a value containing `example` is
treated as a stand-in, so `sk-live-EXAMPLE-DO-NOT-USE` passes
even with no hook installed and proves nothing):

```bash
python3 -c "import secrets, json; print(json.dumps({'hook_event_name': 'PreToolUse', 'cwd': '.', 'session_id': 'probe', 'tool_name': 'fs_write', 'tool_input': {'path': 'planted.py', 'text': 'api_key = \"sk-live-' + secrets.token_hex(20) + '\"'}}))" | python3 scripts/kiro_hook_translate.py; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`, on
stderr) and `exit=2` — and the secret value is never printed. A
clean write must pass with `exit=0` and no output:

```bash
echo '{"hook_event_name": "PreToolUse", "cwd": ".", "session_id": "probe", "tool_name": "fs_write", "tool_input": {"path": "clean.py", "text": "print(\"hello devpeak\")\n"}}' | python3 scripts/kiro_hook_translate.py; echo "exit=$?"
```

The same probe covers `fs_append` (secret → 2, clean → 0) and
`str_replace` (secret in `new_string` → 2 under all five
spellings the translator accepts: `old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`,
`oldStr`/`newStr`, `oldText`/`newText` — Kiro's tools doc does
not name str_replace's input fields; the camelCase spellings
were proved live in the 2026-12-02 golden run, which also
proved fs_write/fs_append carry the content in `text`, not
`content`).
`read_file` and `delete_file` must exit 0 without invoking the
hook. The live path is proved: the 2026-12-02 golden run fired
the hook through real Kiro tool calls (PROOF-LOG §9 in
`workspace/devpeak-live-tests-proof/wave2-kiro/`, transcripts
probe-hook-a/b.jsonl) and the translator-fix re-probe after it
— the hook now blocks both write paths live.

## Models

Kiro models are bound per agent from the `model:` frontmatter
field sync writes into `.kiro/agents/<name>.md`. The tier
mapping below uses Kiro's model table (billed in credits through
the Kiro plan), checked 2026-12-02 from kiro.dev/docs/models/ —
all three are the current Claude generation, 1M context.

| Tier | Kiro model | Notes |
| --- | --- | --- |
| strong | claude-opus-5.5 | Claude Opus 5.5, 2.0x credits, Pro+ and up |
| default | claude-sonnet-5.5 | Claude Sonnet 5.5, 1.3x credits, Pro+ and up |
| fast | claude-haiku-5.5 | Claude Haiku 5.5, 0.06x for shorter requests, Pro+ and up |

Alternatives from the same table: Claude Opus 5 / Sonnet 5
(1M, 2.2x / 1.3x), Claude Sonnet 4.6 / 4.5 (1M / 200K, 1.3x —
Sonnet 4.5 is on the Free tier), Claude Haiku 4.5 (200K, 0.4x),
GPT-5.6 Sol / Terra / Luna (1M, 4.4x / 2.2x / 0.6x), Grok 4.7,
Kimi K3, DeepSeek 3.2, Qwen3 Coder Next (256K, 0.05x — Free
tier), MiniMax M2.5, GLM-5. "Auto" (1.0x) routes per task.
Change a tier mapping in `adapters/kiro/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.kiro/agents/*.md`
by hand.

## Golden run

**LOOP COMPLETE 2026-12-02, RELEASE NOT GREEN.** Kiro CLI
3.8.1 installed (`~/.local/bin/kiro-cli`, official installer
`https://cli.kiro.dev/install`) and Sir signed in with Builder
ID (device code, completed within the window); the loop ran in
the real CLI with the real Kiro model **claude-sonnet-4.5**
(the adapter's 5.5 IDs are Pro+-only — the free Builder ID
plan offers sonnet-4.5 and below). All 7 steps done, 32/32
tests green, live server smoke 5/5 — but the review returned
NEEDS CHANGES (2 blocking: money-rule double-rounding, spec
wording) and the CHANGELOG records the gate NOT READY; a fix
loop is owed (B1 needs exact BigInt math, NOT the review's
naive snippet — see the proof log). Full record: PROOF-LOG §9
in `workspace/devpeak-live-tests-proof/wave2-kiro/`.
LLMSwitch cannot serve Kiro CLI: Kiro documents no base-URL,
provider or third-party-key setting — its auth page lists
GitHub, Google, Builder ID, IAM Identity Center and IdP
sign-in only, and its model list is locked to Kiro's backend
(the Kunavo comparison reviewed 2026-11-23 says the same).
The golden run (the standard loop `/start` → `/brief` →
`/spec` → `/crud` → `/tdd` → `/review` → `/release` on the
loans feature, skills invoked as `/<name>`, command files
followed by asking Kiro to follow
`.agents/commands/<name>.md`, headless via `kiro-cli chat --v3
--no-interactive --trust-all-tools` if the CLI is installed)
needs all three first. The CLI's headless path itself is
documented and real — `kiro-cli chat --v3 --no-interactive`,
prompt as an argument or piped stdin, `--output-format
stream-json`, `--agent` / `--model` / `--effort`, exit codes
0/1/3/4 — so once the install + auth exist, the run is a
normal headless run, not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (3,476/3,476 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill, agent
and steering file installs under Kiro's own documented layout
(frontmatter check 316/316 + 123/123 + 35/35 + fresh-install
`kiro-hooks` branch), every agent carries its `model:` binding
and its `resources:` block, every steering file carries
`inclusion: always`, and the hook translator blocks a planted
secret (fs_write / fs_append / str_replace under all three
spellings → exit 2) and passes clean writes and reads
(exit 0). Full evidence in
`workspace/devpeak-live-tests-proof/wave2-kiro/`
(PROOF-LOG.md + `hook-kiro-runs.log`, `models-check.txt`,
`kiro-source-check.txt`).
