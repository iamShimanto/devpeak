# Install for Kimi Code CLI

Kimi Code CLI reads its own view: skills in `.kimi-code/skills/`,
agents in `.kimi-code/agents/`, rules in `.kimi-code/rules/`, and
the constitution in `AGENTS.md` — Kimi Code reads `AGENTS.md`
natively from the project root, so there is no `KIMI.md`. There is
no commands directory — Kimi Code has no custom slash-command
mechanism, so skills take on the command role (see the quickstart).
There is also no project settings file: Kimi Code hooks live only
in the user's config file, so the secret-scan hook is wired by a
snippet you append to `~/.kimi-code/config.toml` (step 6), not by
a file in the project.

Why its own copies: the shared `.agents/` copies start with the
HTML generated header, and a frontmatter parser anchored at the
start of the file would not parse past it. The copies below were
proved live by the golden run (2026-12-01): real Kimi Code CLI
2.8.1 discovered `.kimi-code/skills/`, invoked `/skill:start`,
and read `.kimi-code/skills/project-brief/SKILL.md` — the safe
treatment works. Whether the shared `.agents/` copies (leading
HTML header) would also be discovered is still untested, because
the run used the `.kimi-code/` copies; the copies stay as the
safe treatment. The model in that run was Step-5-Preview via
LLMSwitch, not a Kimi model — see the Golden run section.

## Steps

1. Install Kimi Code CLI 2.7.2 or later (macOS / Linux / Windows),
   one of:

   ```bash
   curl -fsSL https://code.kimi.com/kimi-code/install.sh | bash
   kimi --version
   ```

   ```bash
   npm install -g @moonshot-ai/kimi-code
   ```

   ```bash
   brew install kimi-code
   ```

   The installer puts the `kimi` command on your PATH and keeps
   its data in `~/.kimi-code/` (moved with `KIMI_CODE_HOME`).
   On the studio's build machine the CLI was installed 2026-12-01
   (Sir's go, `npm install -g @moonshot-ai/kimi-code`, version
   2.8.1 — the docs said 2.7.2, npm has newer). Caveat: a global
   npm install lands in `/usr/bin`, and a VM restart wipes
   everything outside `~` — the golden run had to reinstall it
   once mid-run (`npm install -g @moonshot-ai/kimi-code` again,
   6 s). Re-check `kimi --version` after any restart.

2. Authenticate. Run `kimi` and use `/login` to sign in with your
   Kimi account (OAuth), or generate an API key in the Kimi Code
   console and put it in `~/.kimi-code/config.toml` under the
   `kimi-code` provider (`api_key`, or `api_key_env` naming a
   variable that holds it). The CLI does NOT fall back to shell
   environment variables automatically — the key must be written
   in the config or pointed at by `api_key_env`. The env vars
   `KIMI_MODEL_NAME` / `KIMI_MODEL_API_KEY` /
   `KIMI_MODEL_BASE_URL` synthesise a temporary in-memory
   provider instead, for one-off runs.

   A third path, proven by the golden run (2026-12-01): run the
   CLI against Sir's LLMSwitch gateway (OpenAI-compatible) with
   those three env vars — `KIMI_MODEL_NAME` set to the gateway
   model id, `KIMI_MODEL_BASE_URL` to the gateway's `/v1`, and
   `KIMI_MODEL_API_KEY` to a gateway key (read from the user's
   own auth storage in memory, never written to a file, log, or
   command line). That run used a local recording relay
   (`127.0.0.1:18099`) between the CLI and the gateway, because
   Kimi CLI 2.8.1 omits `content` on assistant messages that
   carry only `tool_calls`, and the gateway's live validator
   400s such requests — the relay inserts `""` for any message
   missing `content`. See the proof log
   (`workspace/devpeak-live-tests-proof/wave1-kimi/PROOF-LOG.md`,
   GOLDEN RUN section) for the full evidence, the 400 response,
   and the relay script. The LLMSwitch run proves harness
   mechanics, NOT the Kimi model.

   Until you authenticate, the CLI cannot run a model. A Google
   sign-in is not involved here — Kimi Code has its own account
   and its own console keys.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Kimi view and the constitution into your project:

   ```bash
   cp -r .kimi-code <your-project>/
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

6. Wire the secret-scan hook — by hand, in your USER config.
   Kimi Code has NO project-level hook file: `[[hooks]]` live only
   in `~/.kimi-code/config.toml`, so a checked-out project can
   never inject hook definitions. Append the snippet from
   `adapters/kimi/hooks-config.toml.tmpl` to that file:

   ```toml
   [[hooks]]
   event = "PreToolUse"
   matcher = "Write|Edit"
   command = "python3 core/hooks/studio-check.py --qoder-hook"
   timeout = 30
   ```

   It reuses the hook's `--qoder-hook` mode verbatim: Kimi's
   PreToolUse JSON shape and its exit-2-blocks protocol match
   Qoder's exactly (exit 2 with the reason on stderr blocks the
   call, exit 0 allows it, stdout stays silent). The hook reads
   the PreToolUse JSON event, checks the PROPOSED content (the
   file has not been written yet — for an Edit it applies
   `old_string` -> `new_string` to the on-disk file in memory).
   The command is run from the session's project directory, so it
   needs `python3` on your PATH and the studio-check script at
   `core/hooks/studio-check.py` relative to the project root —
   keep the `core/` folder in the project (or copy the script and
   point the command at it). The one difference from Qoder is the
   target field: Kimi's Write takes `path`, not `file_path`, and
   its Edit takes `path`, `old_string`, `new_string` — the hook
   reader accepts both.

7. Open your project in Kimi Code CLI (`kimi` in the project
   root). Skills are discovered from `.kimi-code/skills/` (and
   the `.agents/skills/` alias), agents from
   `.kimi-code/agents/` (and `.agents/agents/`), with project
   files taking priority over user and built-in ones. The model
   that runs is the one in your config's `default_model`
   (`kimi-code/k3` in the studio's snippet) — agent frontmatter
   cannot bind a model in Kimi: unknown frontmatter fields are
   ignored, and the docs name Claude Code's `model` as an
   example. Subagents use `[secondary_model]` in the same
   config file.

## 5-minute quickstart

Kimi Code has no custom slash commands, so the loop runs through
skills and command files instead of `/start` … `/release`:

1. Install for your harness (above) and open your project.
2. `/skill:start` — say the goal in one sentence, for example "a
   task tracker with login, lists and due dates". The producer
   asks the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by asking the model to follow the command file:
   "follow `.agents/commands/brief.md`", then `spec.md`,
   `crud.md`, `tdd.md`, `review.md`, `release.md`, in order.
   Each command names the skill it runs; the agent reads the
   skill from `.kimi-code/skills/` and follows it step by step.
   The 16 commands whose names match a skill (`start`, `tdd`,
   `release`, `brainstorm`, `estimate`, `roadmap`, `refactor`,
   `deploy`, `changelog`, `migration`, `readme`, `remember`,
   `api-docs`, `security-review`, `pentest-prep`, `postmortem`)
   can also be invoked directly as `/skill:<name>`.

## Prove the hook works

Before trusting the hook, plant a secret and watch it get blocked.
In a scratch project with the view installed and the snippet in
`~/.kimi-code/config.toml`, generate a realistic-looking fake
(the hook allows placeholders by design — a value containing
`example` is treated as a stand-in, so
`sk-live-EXAMPLE-DO-NOT-USE` passes even with no hook installed
and proves nothing):

```bash
python3 -c "import secrets; print('api_key = \"sk-live-' + secrets.token_hex(20) + '\"')" > /tmp/planted.py
```

Then ask Kimi to write that line into a new file. The hook must
exit 2 before anything lands, naming the check
(`generic-secret-assignment`) on stderr — and the secret value is
never printed. A clean write must go through untouched. If the
hook never fires, check that the `[[hooks]]` snippet is in your
user config (not in the project — Kimi Code reads no project
hook file) and that the command runs by hand: it reads one
PreToolUse JSON event on stdin — Kimi-shaped, with `path`, not
`file_path` — and exits 2 to block, 0 to allow:

```bash
printf '%s' '{"session_id":"test","client_type":"cli","cwd":"/tmp","hook_event_name":"PreToolUse","tool_name":"Write","tool_input":{"path":"/tmp/planted.py","content":"api_key = \"sk-live-0123456789abcdef0123456789abcdef01234567\"\n"}}' \
  | python3 core/hooks/studio-check.py --qoder-hook; echo "exit=$?"
```

That must print the check name on stderr and `exit=2`. (The
value above is a generated-looking fake, never a real key; the
old probe used `sk-live-EXAMPLE-DO-NOT-USE`, which the hook
allows by design as a placeholder — it passed with no hook at
all. The golden run's live probe used a `secrets.token_hex`
fake and was blocked in the real CLI.)

## Models

Kimi Code models are fixed names, set in `config.toml` as
`default_model` (and `[secondary_model]` `default_model` for
subagents). The tier mapping below comes from the official
config example, checked 2026-12-01.

| Tier | Kimi Code model | Context |
| --- | --- | --- |
| strong | kimi-code/k3 | 1,048,576 tokens |
| default | kimi-code/kimi-for-coding | 262,144 tokens |
| fast | kimi-code/kimi-for-coding-highspeed | 262,144 tokens |

A fourth model ID, `k3-256k`, is listed in Moonshot's own
model-surface note as a 256K-context variant of K3 — it is not
in the config example, so it is recorded in
`adapters/kimi/models.yaml` as an alternative, not a tier.
Change a tier mapping in `adapters/kimi/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.kimi-code/agents/`
by hand. Re-check the names against `kimi --list-models` (or
`/models` in the TUI) once the CLI is installed: the names above
are the docs', not the CLI's output.

## Golden run

**PASS, 2026-12-01** — the full standard loop ran through real
Kimi Code CLI 2.8.1: `/skill:start` → brief → spec → crud →
tdd → review → release, on the loans feature (list + create +
money module, M1). Final `node --test`: **43/43 pass, 0 fail**
(35 from crud, +7 from tdd, +1 from review). The review found
the loop honest: verdict NEEDS CHANGES as found (dead export
deleted, id sort past `L-999` fixed with a test, one defect
carried to M3). Full evidence — per-step outcomes, prompts,
transcripts, the relay, and the work — in
`workspace/devpeak-live-tests-proof/wave1-kimi/PROOF-LOG.md`
(GOLDEN RUN section) and `.../wave1-kimi/golden-run/`.

**Honesty rule:** the model that answered was
`nvidia:stepfun-ai/step-5-preview` served by LLMSwitch (Sir's
gateway, free NVIDIA NIM) — the run proves harness mechanics,
NOT the Kimi model. No Kimi account, device-code login, or Kimi
API key was used; Sir chose the LLMSwitch path. The Kimi tier
names (`kimi-code/k3` etc.) are still docs-verified only — a
run on the real Kimi model needs `/login` or a Kimi API key,
which Sir has not ordered. The eval matrix (316 × 6 harnesses =
1,896 simulated cells) proves every skill reaches the
`.kimi-code/` view intact; it is a parity check, not a live run,
and is labelled simulated everywhere.
