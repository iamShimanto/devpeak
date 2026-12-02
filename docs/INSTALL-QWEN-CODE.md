# Install for Qwen Code CLI

Qwen Code CLI reads its own view: skills in `.qwen/skills/`,
agents in `.qwen/agents/`, commands as Markdown in
`.qwen/commands/`, rules in `.qwen/rules/`, and the secret-scan
hook already wired in `.qwen/settings.json` — Qwen Code reads
`AGENTS.md` natively from the project root, so there is no
`QWEN.md`.

Why its own copies: the shared `.agents/` copies start with the
HTML generated header, and Qwen Code parses frontmatter with a
regex anchored at the start of the file
(`packages/core/src/skills/skill-load.ts`, parseSkillContent:
`/^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$/`) — a leading HTML
comment throws "Invalid format: missing YAML frontmatter" and
the skill is silently undiscovered. The copies carry the
generated marker as a YAML comment inside the frontmatter (the
file still starts with `---`), exactly like the Gemini, Qoder
and Kimi copies. The golden run (2026-12-02) proved the copies
live: real Qwen Code CLI 0.29.1 discovered the `.qwen/` skills
and followed the loop — see the Golden run section. Whether the
shared `.agents/` copies (leading HTML header) would also be
discovered is still untested, because the run used the `.qwen/`
copies; the copies stay as the safe treatment.

## Steps

1. Install Qwen Code CLI 0.29.1 or later (macOS / Linux /
   Windows), one of:

   ```bash
   npm install -g @qwen-code/qwen-code
   qwen --version
   ```

   ```bash
   npm install -g qwen-code
   ```

   The installer puts the `qwen` command on your PATH and keeps
   its data in `~/.qwen/` (moved with `QWEN_HOME`). Node 20+ is
   required. On the studio's build machine the CLI was installed
   2026-12-02 (Sir's go, `npm install -g @qwen-code/qwen-code`,
   version 0.29.1, Node 24.22.1). Caveat: a global npm install
   lands in `/usr/bin`, and a VM restart wipes everything
   outside `~` — re-check `qwen --version` after any restart
   (the Kimi golden run had to reinstall its CLI once mid-run
   for exactly this reason).

2. Authenticate. The free OAuth tier was **discontinued on
   2026-04-15** — the CLI says so itself when you try
   `--auth-type qwen-oauth` ("Qwen OAuth free tier was
   discontinued on 2026-04-15. Run /auth to switch to Coding
   Plan or another provider."). The paths that remain:

   - **Qwen Coding Plan** (paid subscription): run `qwen` and
     use `/auth` to sign in with your Qwen account on the
     Coding Plan.
   - **OpenAI-compatible API key**: `--auth-type openai` with
     the env vars `OPENAI_API_KEY` + `OPENAI_BASE_URL` +
     `OPENAI_MODEL` (e.g. DashScope
     `https://dashscope-intl.aliyuncs.com/compatible-mode/v1`
     with `OPENAI_MODEL="qwen3-coder-plus"`), or
     `QWENCLOUD_API_KEY`. The CLI does not fall back to shell
     environment variables automatically for the OAuth path —
     the OpenAI-compatible path is the headless one
     (`qwen --auth-type openai -p "<task>" --yolo
     --output-format text`).

   A third path, proven by the golden run (2026-12-02): run the
   CLI against Sir's LLMSwitch gateway (OpenAI-compatible) with
   `--auth-type openai` — `OPENAI_MODEL` set to the gateway
   model id, `OPENAI_BASE_URL` to the gateway's `/v1` (through
   a local recording relay, see below), and `OPENAI_API_KEY` to
   a gateway key (read from the user's own auth storage in
   memory, never written to a file, log, or command line). That
   run used a local recording relay (`127.0.0.1:18098`) between
   the CLI and the gateway, because Qwen CLI 0.29.1 — like Kimi
   CLI 2.8.1 before it — omits `content` on assistant messages
   that carry only `tool_calls`, and the gateway's live
   validator 400s such requests; the relay inserts `""` for
   any message missing `content`. See the proof log
   (`workspace/devpeak-live-tests-proof/wave2-qwen/PROOF-LOG.md`,
   GOLDEN RUN section) for the full evidence and the relay
   script. The LLMSwitch run proves harness mechanics, NOT the
   Qwen model.

   Until you authenticate, the CLI cannot run a model.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Qwen view and the constitution into your project:

   ```bash
   cp -r .qwen <your-project>/
   cp AGENTS.md <your-project>/
   ```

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

6. The secret-scan hook is already wired in the project:
   `.qwen/settings.json` carries `hooks.PreToolUse`, matcher
   `write_file|edit|replace`, timeout 30 s, command
   `python3 core/hooks/studio-check.py --qoder-hook`. It reuses
   the hook's `--qoder-hook` mode: Qwen's PreToolUse JSON shape
   and its exit-2-blocks protocol match Qoder's exactly (exit 2
   with the reason on stderr blocks the call, exit 0 allows it,
   stdout stays silent). The hook reads the PreToolUse JSON
   event, checks the PROPOSED content (the file has not been
   written yet — for an `edit`/`replace` it applies
   `old_string` -> `new_string` to the on-disk file in memory).
   The command is run from the session's project directory, so it
   needs `python3` on your PATH and the studio-check script at
   `core/hooks/studio-check.py` relative to the project root —
   keep the `core/` folder in the project (or copy the script and
   point the command at it). The one difference from Qoder is the
   tool names: Qwen's tools are `write_file` / `edit` (and
   `replace`, the legacy edit name) — the hook maps them onto
   Write/Edit before the dispatch.

7. Open your project in Qwen Code CLI (`qwen` in the project
   root). Skills are discovered from `.qwen/skills/` (and the
   `.agents/skills/` alias), agents from `.qwen/agents/` (and
   `.agents/agents/`), commands from `.qwen/commands/`, rules
   from `.qwen/rules/`, with project files taking priority over
   user and built-in ones. The model that runs is the one in
   your settings' `model.name` (`qwen3-coder-plus` in the
   studio's file) — unlike Kimi Code, Qwen Code **binds** a
   model from an agent's `model:` frontmatter field (the docs
   say "Model selection; `inherit` follows the parent model
   when the agent starts"; also `fast`, a model ID, or
   `authType:modelId`), so the `model:` line sync writes is a
   real binding here. Subagents use the same mechanism.

## 5-minute quickstart

1. Install for your harness (above) and open your project.
2. `/start` — say the goal in one sentence, for example "a
   task tracker with login, lists and due dates". The producer
   asks the stack and constraints, then writes the brief.
3. The rest of the loop — `/brief`, `/spec`, `/crud`, `/tdd`,
   `/review`, `/release` — in order. Each command names the
   skill it runs; the agent reads the skill from
   `.qwen/skills/` and follows it step by step.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get blocked.
In a scratch project with the view installed, generate a
realistic-looking fake (the hook allows placeholders by design —
a value containing `example` is treated as a stand-in, so
`sk-live-EXAMPLE-DO-NOT-USE` passes even with no hook installed
and proves nothing):

```bash
python3 -c "import secrets; print('api_key = \"sk-live-' + secrets.token_hex(20) + '\"')" > /tmp/planted.py
```

Then ask Qwen to write that line into a new file. The hook must
exit 2 before anything lands, naming the check
(`generic-secret-assignment`) on stderr — and the secret value is
never printed. A clean write must go through untouched. If the
hook never fires, check that `.qwen/settings.json` is in the
project root and that the command runs by hand: it reads one
PreToolUse JSON event on stdin — Qwen-shaped, with `file_path`
and `tool_name` `write_file` — and exits 2 to block, 0 to allow:

```bash
printf '%s' '{"session_id":"test","transcript_path":"/tmp/t.json","cwd":"/tmp","hook_event_name":"PreToolUse","tool_name":"write_file","tool_input":{"file_path":"/tmp/planted.py","content":"api_key = \"sk-live-0123456789abcdef0123456789abcdef01234567\"\n"}}' \
  | python3 core/hooks/studio-check.py --qoder-hook; echo "exit=$?"
```

That must print the check name on stderr and `exit=2`. (The
value above is a generated-looking fake, never a real key; the
old probe used `sk-live-EXAMPLE-DO-NOT-USE`, which the hook
allows by design as a placeholder — it passed with no hook at
all. The golden run's live probe used a `secrets.token_hex`
fake and was blocked in the real CLI.)

## Models

Qwen Code models are fixed names, set in `settings.json` as
`model.name` (and per-agent in the agent file's `model:`
frontmatter). The tier mapping below comes from Qwen's own
source, checked 2026-12-01 (HEAD `0155cf6e`).

| Tier | Qwen Code model | Context |
| --- | --- | --- |
| strong | qwen3-coder-plus | 1,000,000 tokens |
| default | qwen3-coder-plus | 1,000,000 tokens |
| fast | qwen3-coder-flash | 1,000,000 tokens |

`qwen3-coder-plus` is the CLI's default (the README says after
OAuth login "you can come back to the CLI and start asking
questions to the qwen3-coder-plus model"), so it serves both the
strong and default tiers. A fourth model ID,
`qwen3-coder-next` (262,144 tokens), is in the catalog — it is
recorded in `adapters/qwen/models.yaml` as an alternative, not
a tier. Change a tier mapping in `adapters/qwen/models.yaml`
and re-run `scripts/sync_harnesses.py` — never edit
`.qwen/agents/` by hand. Re-check the names against
`qwen --list-models` (or `/models` in the TUI) once the CLI is
authenticated: the names above are the source's + docs', not
the CLI's output.

## Golden run

**LOOP COMPLETE, RELEASE NOT GREEN — 2026-12-01–02.** The full
standard loop ran through real Qwen Code CLI 0.29.1: `/start` →
`/brief` → `/spec` → `/crud` → `/tdd` → `/review` → `/release`,
on the loans feature (same contracts as the Gemini and Kimi
runs), via Sir's LLMSwitch gateway + Step-5-Preview. All 7 steps
completed; tests **82/82 green** (independently re-run). **But
the release is NOT green:** the review returned NEEDS CHANGES (1
blocking, 3 major, 4 minor) — the blocking finding is a real
schema bug (the one-accrual-per-month UNIQUE is per-day, not
per-month, so two accrual rows in a month make the statement
disagree with itself; reproduced live twice) — and the changelog
records the review gate as NOT green. A fix loop is owed
(separate order). Full evidence — per-step outcomes, prompts,
transcripts, the relay, and the work — in
`workspace/devpeak-live-tests-proof/wave2-qwen/PROOF-LOG.md`
(GOLDEN RUN section) and `.../wave2-qwen/golden-run/`.
Notable run facts: the model served is
`nvidia:stepfun-ai/step-5-preview` on every step (token counts
unmeasurable — the gateway returns no usage); Qwen sends the
model from the project's `.qwen/settings.json`, not the
`OPENAI_MODEL` env var (first probe 502'd until `--model` was
pinned in the wrapper); project hooks need folder trust
(`security.folderTrust.enabled` + `trustedFolders.json`);
step 3 failed three times on long-stream cuts ("Model stream
ended without a finish reason") before the spec was written in
two bounded part-writes; the hook's live deny is NOT proved
(the model refuses secret writes before the tool call, twice —
same split as Codex); the rounding unit settled as integer
thousandths (10010@9% → 75.075, vs Gemini 75.08 and Kimi 75/76).

**Honesty rule:** the model that answers is
`nvidia:stepfun-ai/step-5-preview` served by LLMSwitch (Sir's
gateway, free NVIDIA NIM) — the run proves harness mechanics,
NOT the Qwen model. No Qwen account, Coding Plan subscription,
or Qwen/DashScope API key is used; Sir chose the LLMSwitch
path 2026-12-02 ("LLMSwitch diye try koro"). The Qwen tier
names (`qwen3-coder-plus` etc.) are still source-verified
only — a run on a real Qwen model needs a Coding Plan
subscription or a Qwen/DashScope API key, which Sir has not
ordered. The eval matrix (316 × 7 harnesses = 2,212 simulated
cells) proves every skill reaches the `.qwen/` view intact; it
is a parity check, not a live run, and is labelled simulated
everywhere.
