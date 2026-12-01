# Install for VS Code / GitHub Copilot

VS Code, the GitHub Copilot app, and GitHub Copilot CLI share one
harness and one hook format — this adapter serves all three. The
view is `.github/`: skills in `.github/skills/`, agents in
`.github/agents/`, prompt files in `.github/prompts/`, rules as
targeted instructions in `.github/instructions/`, and the
secret-scan hook in `.github/hooks/devpeak.json`. Copilot reads
`AGENTS.md` natively from the project root, so there is no
`VSCODE.md`. Skills are invocable as `/start`, `/tdd`, … themselves,
so the loop also runs through skills directly.

Why its own copies: the shared `.agents/` copies start with the
HTML generated header, and a frontmatter parser anchored at the
start of the file would not parse past it. The `.github/` copies
are the core files with the generated marker as a YAML comment
inside the frontmatter (the file still starts with `---`), the
same safe treatment Gemini CLI, Qoder CLI and Kimi Code CLI
need. Whether VS Code's parser actually fails on a leading HTML
comment is UNTESTED directly — no VS Code or Copilot CLI is
installed on the build machine — so the copies carry the safe
treatment on the assumption the same anchored parsing applies
(the anchored pattern is the same one Gemini CLI uses). Every
`.github/` file is checked: 571 files, all starting with `---`,
marker on line 2, strict-YAML frontmatter, skill descriptions
10–1024 chars.

Prompt files are deprecated: prompt files run ONLY in Local
harness sessions, and the Local harness is deprecated and will be
removed by February 2027. Official guidance is to convert prompt
files to skills. The adapter generates prompt files anyway —
they are the only slash-command mechanism in VS Code today, and
the golden-run loop needs them — but the durable path is the
skills, which are slash commands themselves. When prompt files go
away, the loop keeps working through skills. The deprecation is
recorded in `adapters/vscode/adapter.yaml` and in
`docs/HARNESS-MAP.md` alongside the view.

## Steps

1. Install VS Code (from code.visualstudio.com) and the GitHub
   Copilot extension, or GitHub Copilot CLI for the terminal —
   the agentic CLI that superseded the `gh-copilot` extension
   (deprecated 2025-10-25); install it by the current official
   GitHub docs, as the install path changed with that
   deprecation. Neither VS Code nor the Copilot CLI is installed
   on the studio's build machine, and no installer was run there.

2. Authenticate. You need a GitHub account with an active
   Copilot subscription (Individual, Business, or Enterprise):
   sign in inside VS Code (the Copilot extension prompts you),
   or sign the CLI in by its own login step. Until you
   authenticate, no model runs — the view files alone do
   nothing.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the VS Code view and the constitution into your project:

   ```bash
   cp -r .github <your-project>/
   cp AGENTS.md <your-project>/
   ```

   Keep the `core/` and `scripts/` folders in the project too —
   the hook translator lives in `scripts/` and the check engine
   in `core/hooks/`.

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

6. The secret-scan hook is already wired — no step needed. The
   generated `.github/hooks/devpeak.json` carries exactly one
   `PreToolUse` entry, and it is FLAT — `type`, `matcher` and
   `command` on one object:

   ```json
   {
     "version": 1,
     "hooks": {
       "PreToolUse": [
         {
           "type": "command",
           "matcher": "Write|Edit",
           "command": "python3 scripts/vscode_hook_translate.py",
           "timeoutSec": 30
         }
       ]
     }
   }
   ```

   VS Code and the Copilot CLI both read workspace hook files
   from `.github/hooks/*.json`, so the same file serves both.
   (Hooks are in Preview — the format may change in future VS
   Code releases; re-check the hooks reference when you
   upgrade.) A nested `hooks` array under a matcher is NOT this
   format — it is Antigravity's `hooks.json` shape. The first
   draft of the template copied Antigravity's nesting and was
   corrected in the improve pass; the generated file is flat and
   is checked by a studio test that rejects a nested `hooks`
   key.

   The hook command is a translator, not the check engine
   itself: Copilot sends one JSON event on stdin (PascalCase
   `PreToolUse` with snake_case fields and Claude tool names, or
   camelCase `preToolUse` with runtime tool names and
   `filePath`), and the translator
   (`scripts/vscode_hook_translate.py`, stdlib only) normalises
   it into the hook's `--qoder-hook` shape — runtime names
   through the table (create → Write, edit → Edit, bash →
   Bash, view → Read, …), `file_path` / `path` / `filePath`
   all accepted — and translates the exit code back: exit 2
   becomes `{"permissionDecision": "deny",
   "permissionDecisionReason": <the hook's reason>}`, exit 0
   becomes `{}` (no decision). Only Write/Edit reach the hook;
   every other tool answers `{}` without calling it. Copilot
   hooks are fail-closed on errors, so the translator ALWAYS
   exits 0 and prints exactly one JSON object, failing open on
   engine errors, timeouts and malformed input; diagnostics go
   to stderr only. It needs `python3` on your PATH and the
   studio-check script at `core/hooks/studio-check.py` relative
   to the project root.

7. Open your project in VS Code (or run `copilot` in the project
   root). Skills are discovered from `.github/skills/`, agents
   from `.github/agents/`, prompt files from
   `.github/prompts/`. The model each agent runs is the `model:`
   in its `.agent.md` frontmatter, mapped from `model_tier` by
   `adapters/vscode/models.yaml` (11 agents on GPT-5.3-Codex,
   96 on GPT-6.1 Terra, 3 on GPT-5.6 Luna).

## 5-minute quickstart

VS Code has prompt files as its slash-command mechanism, so the
loop runs through them — with the skills as the durable path
underneath:

1. Install for your harness (above) and open your project.
2. `/start` — say the goal in one sentence, for example "a
   task tracker with login, lists and due dates". The producer
   asks the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by invoking the prompt file for each in order:
   `/brief`, `/spec`, `/crud`, `/tdd`, `/review`, `/release`.
   Each prompt file points at the canonical file under
   `.agents/commands/<name>.md` — the words stay in `core/`.
4. Every prompt file is one step of the loop, and the durable
   path is the skills: each skill is itself invocable as
   `/<name>`, so when prompt files go away with the Local
   harness in February 2027, the loop keeps working through
   skills — ask the model to follow the skill by name.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get blocked.
In a scratch project with the view installed, generate a
realistic-looking fake (the hook allows placeholders by design —
a value containing `example` is treated as a stand-in, so a
planted `EXAMPLE` value passes even with no hook installed and
proves nothing):

```bash
python3 -c "import secrets; print('api_key = \"sk-live-' + secrets.token_hex(20) + '\"')" > /tmp/planted.py
```

Then ask Copilot to write that line into a new file. The hook must
deny the write before anything lands, naming the check
(`generic-secret-assignment`) in the reason — and the secret value
is never printed. A clean write must go through untouched. If the
hook never fires, check that the file lives in `.github/hooks/`
with a `.json` extension, that its one entry is flat (no nested
`hooks` key), and that the translator runs by hand: it reads one
PreToolUse JSON event on stdin — Copilot-shaped — and always
exits 0 with exactly one JSON object on stdout. Build the event
with a runtime-generated fake, never a literal value:

```bash
python3 - <<'EOF'
import json, secrets, subprocess, sys
fake = 'api_key = "sk-live-' + secrets.token_hex(24) + '"\n'
event = {"session_id": "test", "cwd": "/tmp",
         "hook_event_name": "PreToolUse", "tool_name": "Write",
         "tool_input": {"file_path": "/tmp/planted.py",
                        "content": fake}}
proc = subprocess.run(
    [sys.executable, "scripts/vscode_hook_translate.py"],
    input=json.dumps(event), capture_output=True, text=True)
print(proc.stdout.strip())
print("exit=%d" % proc.returncode)
EOF
```

That must print a `deny` decision naming
`generic-secret-assignment` in the reason, with `exit=0`. The
same event with a clean `content` (for example
`print("hello devpeak")`) must print `{}`. (The probe generates
its fake at runtime on purpose: a literal secret-like value in
a doc file is itself scanned — the Gemini install doc once
carried a literal 41-character fake and tripped the check it
was documenting.)

## Models

The tier mapping below comes from the GitHub model comparison
page (docs.github.com/en/copilot/reference/ai-models/model-comparison),
checked 2026-12-01 — the page's own picks, not the studio's.

| Tier | VS Code / Copilot model | The page's words |
| --- | --- | --- |
| strong | GPT-5.3-Codex | Agentic software development |
| default | GPT-6.1 Terra | Balanced all-round choice for everyday agentic coding — the page's "start here" pick |
| fast | GPT-5.6 Luna | Lightweight, cost-efficient — the lowest-cost model in the GPT-5.6 family |

Alternatives on the same page: strong GPT-6.2 Sol / Claude Opus
5.5; default Claude Sonnet 5.5; fast Claude Haiku 5.5 / GPT-6
Luna. Availability rotates — re-check the page at build time
(the mapping carries a VERIFY AT BUILD TIME note). Retired from
Copilot 2026-11-16, recorded in `adapters/vscode/models.yaml`:
Claude Opus 5 and GPT-5.6 Terra. Change a tier mapping in
`adapters/vscode/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.github/agents/` by
hand.

## Golden run

**BLOCKED — honestly recorded, not faked.** Neither VS Code nor
the Copilot CLI is installed on the build machine (no installer
runs without Sir's go), and the run also needs a GitHub login
with a Copilot subscription — there is no such login there. What
was provable without them is proved in
`workspace/devpeak-live-tests-proof/wave2-vscode/` (PROOF-LOG.md
REBUILD section): the translator probe 7/7 (secret Write/Edit
denied in both event shapes, clean Write allowed, Bash allowed,
malformed input allowed, exit 0 every time, exactly one JSON
object on stdout), the frontmatter check 571/571 view files
clean, and the hook wiring (flat entry, matcher `Write|Edit`,
timeout 30 s). The eval matrix (316 × 7 harnesses = 2,212
simulated parity cells, all PASS) proves every skill reaches the
`.github/` view intact; it is a parity check, not a live run,
and is labelled simulated everywhere. Unblocking the golden run
needs VS Code + the Copilot extension (or Copilot CLI) installed
and a GitHub login with a Copilot subscription.
