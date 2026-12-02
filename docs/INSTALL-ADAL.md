# Install for Adal

Adal reads its own view: skills in `.adal/skills/` — and
nothing else is copied, because Adal has no other file
surface — and the constitution in `AGENTS.md`. Adal reads
`AGENTS.md` at the workspace root on EVERY turn (the
skills doc's AGENTS.md comparison; `/init` analyzes the
codebase and creates one), so there is no `ADAL.md`.
There is NO agents dir (no project agent-file dir is
documented — subagents are built-in delegation,
configured with the interactive `/subagent` command), NO
commands dir (the slash-commands doc lists built-ins only
— no custom-command directory is documented), NO rules
dir (rules reach Adal only as the `AGENTS.md` roster,
exactly like OpenClaw and Pi), and NO project settings
file (the model and permission mode persist per project
under that folder's entry in `~/.adal/settings.json`).
The hook is a real mechanism here (unlike Trae): a
PreToolUse entry in the USER's `~/.adal/settings.json`
(step 6) — Adal loads hooks from user settings only;
project and plugin hook scopes are not available.

Why its own copies: from AdaL's own docs, not assumed.
The skills doc (docs.sylph.ai/customize/plugins-and-skills)
says "Skills are reusable, filesystem-based resources"
and "AdaL skills are compatible with Claude Code skills.
You can use any Claude Code skill repository with AdaL" —
and every Claude Code skill file starts with `---`
frontmatter carrying `name:` + `description:`, while every
shared `.agents/skills/` copy starts with the HTML
generated header, so AdaL's frontmatter parse would fail
on every one of the 316. The `.adal/skills/` copies are the
core files with the generated marker as a YAML comment
inside the frontmatter (the file still starts with `---`),
exactly the Gemini/Qoder/Kimi/Zed/Qwen/Trae/Kiro/CodeBuddy/
Grok/Pi shape. AdaL loads skills from `~/.adal/skills/`
(personal, highest priority), `.adal/skills/` (project,
shared via git) and `~/.adal/plugin-cache/` (plugins,
lowest priority — first-loaded wins on a name clash) —
NOT from `.agents/skills/` — so its own copies are
required, not optional.

OPEN ITEM, recorded in `adapters/adal/adapter.yaml`: the
skills doc's own SKILL.md example shows the `name:`/
`description:` lines with NO `---` fences around them,
while the Claude Code compatibility line implies `---`
frontmatter parses (every Claude Code skill file carries
it). The view uses the `---` + marker shape on the
compatibility evidence; if the real CLI rejects it, the
view must be rebuilt to the doc's bare shape. No
description length cap is documented for AdaL skills; the
longest core description was measured at 227 chars during
landing (pentest-run), 0 of 316 over any cap Pi's 1024-char
cap would impose.

One Adal-specific detail, and it is the opposite of Pi's
and CodeBuddy's: sync writes NO `model:` line anywhere.
There is no agent file to write one into (see above), and
whether a subagent's model can be pinned per agent is
UNVERIFIED — no agent-file surface is documented at all,
so there is nothing to verify a binding against. The tier
resolution lives only in `adapters/adal/models.yaml` for
the session model (`/model` in-session, `-m`/`--model`
headless). Do not hand-add a `model:` line to a generated
skill — skills carry no model field in AdaL; if a later
docs version (or a real-CLI probe) reveals a project agent
file, add the dir then — do not invent one now.

And the copies are an install source, not a live directory
to point Adal at for skills alone: Adal loads skills from
`.adal/skills/` in the project. Copy the whole `.adal/`
directory into your project (step 4).

## Steps

1. Install Adal, from https://adal.sylph.ai (SylphAI's
   terminal coding agent — the CLI is `adal`, commercial,
   named after Ada Lovelace; docs docs.sylph.ai, community
   repo github.com/SylphAI-Inc/adal-cli). The ONLY live
   install route is the native installer: the shell
   installer `curl -fsSL https://adal.sylph.ai/install.sh | bash`
   (macOS / Linux / WSL — the installer URL answers HTTP
   200, checked 2026-12-02) or the Windows PowerShell
   installer from the site; there is also a Desktop app.
   Do NOT use npm: the `@sylphai/adal-cli` package still
   lists 1.11.18 as latest (checked 2026-12-02 via `npm
   view`; 732 published versions, first 0.1.0-beta.19), but
   its own description says "AdaL is no longer
   distributed through npm" — the blog-era `npm install -g
   @sylphai/adal-cli` route (v0.8.0 / v0.9.1 posts) is
   stale. The native installer manages the runtime and
   updates — no other prerequisites. Sign in on first run:
   `adal` opens the browser once (credentials cached in
   `~/.adal/adal_oauth_creds.json`), or bring your own API
   keys with `/byoak` (Pro + BYOAK, optionally with your
   own endpoint). Headless: `adal -q "prompt"` / `--prompt`
   with `--output text|json|stream-json`, `-m`/`--model`,
   `--permission-mode`, `--yolo`, `--system-prompt-file`,
   `--resume`, and `adal --agent-mode engineer` for the
   experimental Engineer mode (multiple specialist workers
   in parallel in git worktrees — "expect rough edges —
   the default coding agent is the recommended way to
   work").

   On the studio's build machine Adal **is NOT installed**
   (`which adal` empty, no `~/.adal/`, the global npm list
   is empty — checked 2026-12-02) and no sign-in exists, so
   the golden run is BLOCKED (see "Golden run" below).
   Installing needs Sir's explicit go naming the exact
   file — no such go exists.

2. Get a model. AdaL's own models page
   (docs.sylph.ai/getting-started/models/, checked
   2026-12-02) lists the Recommended picks as
   `provider-model` slugs — the tier mapping in
   `adapters/adal/models.yaml` (strong
   `anthropic-claude-opus-5-5`, default
   `anthropic-claude-sonnet-5-5`, fast
   `openai-gpt-6-luna`, checked 2026-12-02) is what
   `/model` and `-m`/`--model` are pointed at at build
   time — that is where the model is actually picked.
   Strong is 1,000,000-token context, default 1,000,000,
   fast 1,100,000. No per-model prices are listed on the
   models page (the page says pay-per-token with 50–90%
   prompt-caching savings, no per-model table), so none are
   claimed here. Re-pick from `/model` at build time —
   the catalog moves with provider releases (the 5.5
   family is current as of 2026-12-02). One warning,
   recorded in `adapters/adal/models.yaml`: three different
   id forms appear across AdaL's own official docs — the
   `/model` picker slugs used here
   (`anthropic-claude-sonnet-5-5`), the SDK's short form
   (`claude-sonnet-4-6` in `AdalAgentOptions`), and the
   headless doc's `-m` example (`claude-sonnet-4-20250514`,
   a dated Anthropic id) — and which form `-m` accepts is
   UNVERIFIED on this machine; re-probe with the real CLI
   before treating either as the headless form.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Adal view and the constitution into your project:

   ```bash
   cp -r .adal <your-project>/
   cp AGENTS.md <your-project>/
   ```

   The view carries skills (316) — and nothing else, because
   Adal has no other file surface. There is no `ADAL.md` to
   copy — Adal reads `AGENTS.md` natively, on every turn —
   and no agents / commands / rules / settings dirs: no
   project agent-file dir, no custom-command dir, no rules
   dir and no project settings file are documented for AdaL
   (the full rule text lives in `core/rules/` and the shared
   `.agents/rules/` view, read on demand — a recorded gap,
   not a hidden one). The hook template is copied separately
   in step 6 — it is a user-settings snippet, not part of the
   view.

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

6. Wire the secret-scan hook — it is a real Adal hook, not a
   pre-commit check, but it is NOT a generated file. Adal loads
   hooks from `~/.adal/settings.json` ONLY (the lifecycle-hooks
   doc: "AdaL currently loads hooks from user settings at
   `~/.adal/settings.json`; project and plugin hook scopes are
   not available"). Merge the snippet from
   `adapters/adal/hooks-settings.json.tmpl` into
   `~/.adal/settings.json` (copy the file into your project first
   if you want it versioned — the fresh-install test copies it as
   `hooks-settings.json.tmpl` — then merge its `hooks` object
   into the user settings file; do not paste the whole file over
   your settings, it is a fragment, not a full settings file),
   then restart Adal — the hooks doc says to restart after
   changing the file, and unknown event names / invalid shapes
   are rejected at startup, so a typo cannot silently disable
   the guardrail. The hook is one PreToolUse entry, matcher
   `create_file|replace_by_string|rewrite_file|edit_file`
   (exact tool-name matches, case-insensitive per the hooks
   doc — plain and pipe-separated matchers are exact, not
   substrings; `re:` prefix for regex), running `python3
   scripts/adal_hook_translate.py` (found by walking up from
   the session cwd — the hook command runs with the agent
   working directory as its current directory, so the relative
   path resolves when the project is the DevPeak repo) with
   the event as JSON on stdin, timeout 30 s. Keep the
   `scripts/` folder in the project (or copy the translator
   and the `core/hooks/` engine and point the hook at them —
   the translator resolves the engine relative to its own
   location). Adal runs the hook and feeds it the event
   (`session_id`, `cwd`, `hook_event_name`, `transcript_path`,
   `tool_name`, `tool_input` — snake_case); an exit code of 2
   from the translator blocks the write or edit (stderr
   becomes the reason), 0 allows it. FAIL-OPEN, recorded in
   `adapters/adal/adapter.yaml`: AdaL's docs say "Script
   failures and timeouts are intentionally fail-open: they do
   not block the agent" — so the translator caps its engine
   call at 25 s inside the 30 s hook timeout, and every
   failure path allows, preserving the studio's fail-open
   translator design. There is NO failClosed equivalent
   documented for AdaL (unlike Grok's `"failClosed": true`),
   so there is nothing to set and nothing to flag as
   deliberately unset. `delete_lines` is deliberately NOT in
   the matcher: a deletion carries no new content, so no secret
   can be introduced by it. One caveat, recorded in
   `adapters/adal/adapter.yaml`: the write/edit tools'
   `tool_input` field names are NOT documented by AdaL (the
   hooks doc names no Write example at all), so the translator
   accepts the Claude shapes (`content` / `text` for Write;
   old/new under all five spellings for Edit) plus an `edits`
   array (one engine call per entry — the Pi lesson) — the
   live shape is unprobed; re-probe with the real CLI.
   Without the merge the hook never runs, silently — the
   template is only live once it is in `~/.adal/settings.json`
   and Adal has been restarted.

7. Open your project in Adal (`adal` in the project root, or
   `adal -q "..."` headless). Skills are discovered from
   `.adal/skills/` and auto-invoked on description match, or
   listed and triggered with `/skills`; the model comes from
   `/model` (the tier mapping in `adapters/adal/models.yaml`
   — strong `anthropic-claude-opus-5-5`, default
   `anthropic-claude-sonnet-5-5`, fast `openai-gpt-6-luna`)
   and persists per project in `~/.adal/settings.json`; the
   constitution comes from `AGENTS.md`, read every turn.
   There is no subagent file to dispatch and no custom
   command to invoke — the loop runs by following the chain
   in `AGENTS.md`: every core command is a chain
   (`agent:<name>` + `skill:<name>` steps) and every skill a
   chain names exists in `.adal/skills/`.

## 5-minute quickstart

1. Install for your harness (above) and open your project in
   Adal.
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by following the chain in `AGENTS.md` (the
   command names the skills it runs; the agent reads the skill
   from `.adal/skills/` and follows it step by step, or
   trigger a skill directly with `/skills`). Each command names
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
translator an Adal-shaped event directly (the hook is run
here exactly as Adal runs it: one JSON event on stdin,
exit 2 blocks). Generate a realistic-looking fake (the hook
allows placeholders by design — a value containing `example`
is treated as a stand-in, so `sk-live-EXAMPLE-DO-NOT-USE`
passes even with no hook installed and proves nothing):

```bash
python3 -c "import secrets, json; print(json.dumps({'session_id': 'probe', 'cwd': '.', 'hook_event_name': 'PreToolUse', 'tool_name': 'create_file', 'tool_input': {'path': 'planted.py', 'content': 'api_key = \"sk-live-' + secrets.token_hex(20) + '\"'}}))" | python3 scripts/adal_hook_translate.py; echo "exit=$?"
```

That must print the check name (`generic-secret-assignment`, on
stderr) and `exit=2` — and the secret value is never printed. A
clean write must pass with `exit=0` and no output:

```bash
echo '{"session_id": "probe", "cwd": ".", "hook_event_name": "PreToolUse", "tool_name": "create_file", "tool_input": {"path": "clean.py", "content": "print(\"hello devpeak\")\n"}}' | python3 scripts/adal_hook_translate.py; echo "exit=$?"
```

The same probe covers `create_file` with the content in `text`
(secret → 2, clean → 0 — the `text` spelling is the
translator's fallback), `rewrite_file` (secret → 2),
`replace_by_string` under all five old/new spellings (secret
in `new_string` → 2 under `old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`, `oldStr`/`newStr`,
`oldText`/`newText` — AdaL's `tool_input` field names are
undocumented, so the live shape is unprobed and every
spelling is covered), `edit_file` (secret → 2), and
`replace_by_string` via the `edits` array (secret in any
entry's `newText` → 2 — the translator runs one engine call
per entry, so a secret in the second entry blocks too).
`read_file`, `bash` and `delete_lines` must exit 0 without
invoking the hook, and a write with no content / an edit with
no new text must exit 0 rather than blocking on a guess. The
live path is NOT proved: no golden run exists yet (the CLI is
not installed), so the hook has been proved only through the
translator probes and the studio tests, not through a real
Adal tool call — and the template itself is unmerged and
unrun (no Adal install, no `~/.adal/settings.json` on this
machine).

## Models

Adal models are picked per session from `/model` (or
`-m`/`--model` headless) — the tier mapping below uses
AdaL's own models page (docs.sylph.ai/getting-started/
models/), checked 2026-12-02. There is no per-agent
`model:` line: no agent-file surface is documented, so
whether a subagent's model can be pinned per agent is
UNVERIFIED (see above).

| Tier | Adal model | Notes |
| --- | --- | --- |
| strong | anthropic-claude-opus-5-5 | Claude Opus 5.5, flagship, 1M context, "Best for visual work · motion graphics, video & design · long-running agentic coding" |
| default | anthropic-claude-sonnet-5-5 | Claude Sonnet 5.5, standard, 1M context, "Fast agentic coding & review"; also the session default |
| fast | openai-gpt-6-luna | GPT-6 Luna, 1.1M context, "Focused, high-volume tasks at the lowest cost", recommended |

No per-model prices are listed on the models page (checked
2026-12-02 — the page says pay-per-token with 50–90%
prompt-caching savings, no per-model table), so none are
claimed here. Alternatives recorded in
`adapters/adal/models.yaml`: the other Recommended picks on
the models page — `openai-gpt-6.2-sol`
("Near-Astra coding and agentic work at a lower cost"),
`google-gemini-4-argon` ("Google's flagship reasoning model
· 1M context") and `zai-glm-5.3-flash` ("Native multimodal ·
flash-cost coding") — plus `minimax-MiniMax-M2.7`
("Lightweight agentic coding") and
`deepseek-deepseek-v4-flash` ("Fast reasoning · 1M
context"). The Anthropic flagship family is the tier choice
for strong/default; GPT-6 Luna is the fast choice because
the models page itself calls it the lowest-cost recommended
model — not the only option — and a custom OpenAI-compatible
endpoint can be added via `/byoak` (Pro + BYOAK), which is
the UNVERIFIED LLMSwitch candidate in
`adapters/adal/adapter.yaml`, not a tier mapping. Change a
tier mapping in `adapters/adal/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit
`.adal/skills/*.md` or `~/.adal/settings.json` by hand.

## Golden run

**BLOCKED 2026-12-02 — CLI not installed, no sign-in.** The
Adal CLI is not installed on the studio's build machine
(`which adal` empty, no `~/.adal/`, the global npm list is
empty) and sign-in via browser OAuth on first run (or
`/byoak` keys) does not exist. Installing needs Sir's
explicit go naming the exact file (the native installer
from the AdaL site — the npm package is NOT a live route,
its own description says AdaL is no longer distributed
through npm) — no such go exists, and none was taken. A
third-party-model path is a CANDIDATE, not a claim: AdaL
supports BYOAK via `/byoak` ("Bring your own API keys,
optionally with your own endpoint", Pro + BYOAK), but that
was not proved on this machine — and even if LLMSwitch
could serve it, that would prove harness mechanics, NOT the
Adal model. The golden run (the standard loop `/start` →
`/brief` → `/spec` → `/crud` → `/tdd` → `/review` →
`/release` on the loans feature, skills invoked from
`.adal/skills/` by following the chain in `AGENTS.md`,
headless via `adal -q "..."` if the CLI is installed)
needs the install + sign-in first. The CLI's headless path
itself is documented and real — `adal -q "prompt"` /
`--prompt` with `--output`, `-m`/`--model`,
`--permission-mode`, `--yolo`, `--system-prompt-file`,
`--resume` — so once the install + auth exist, the run is
a normal headless run, not a GUI drive.

What was provable without a run IS proved: the view generates
from core/ (sync drift zero), every skill reaches the view
intact (5,056/5,056 simulated cells — a parity check, not a
live run, labelled simulated everywhere), every skill
installs under AdaL's own documented layout (frontmatter
check 316/316, the tier table mapping three tiers to three
distinct provider-model slugs, the hook template wiring the
translator on PreToolUse, and no `ADAL.md`, no
`.adal/agents/`, no `.adal/commands/`, no `.adal/rules/`, no
`.adal/settings.json` and no `.adal/tools.py` + fresh-install
`adal-settings` branch), every skill description measured
(longest 227 chars, pentest-run — no AdaL cap is documented,
so none is asserted), and the hook translator blocks a
planted secret (create_file content / `text`, rewrite_file,
replace_by_string under all five spellings, edit_file, edit
via the `edits` array incl. a secret in the second entry →
exit 2) and passes clean writes and reads (exit 0). Full
evidence in `workspace/devpeak-live-tests-proof/wave3-adal/`
(PROOF-LOG.md).
