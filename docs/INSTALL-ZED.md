# Install for Zed

Zed reads its own view: skills in `.zed/skills/`, and the
constitution in `AGENTS.md` — Zed reads `AGENTS.md` natively from
the project root (first match in its instructions priority list),
so there is no `ZED.md`. There are no agents, commands or rules
directories: Zed has none of those mechanisms — skills ARE the
slash commands (invoked as `/<name>` from the message editor),
and the loop runs by asking the Agent Panel to follow the
canonical command files in `.agents/commands/`. There is also no
hook wiring in the project: Zed has no hook mechanism at all, so
the secret-scan hook runs as a git pre-commit check (step 6), not
as a setting.

Why its own copies: PROVED from Zed's own source, not assumed.
`crates/agent_skills/agent_skills.rs`, `extract_frontmatter`
(read 2026-12-01 from zed-industries/zed main) trims leading
whitespace, then requires the file to start with `---`
("SKILL.md must start with YAML frontmatter (---)") — and every
shared `.agents/skills/` copy starts with the HTML generated
header, so Zed rejects every one of the 316 outright. The
`.zed/skills/` copies are the core files with the generated
marker as a YAML comment inside the frontmatter (the file still
starts with `---`).

And the copies are an install source, not a live directory: Zed
loads skills ONLY from `<worktree>/.agents/skills/` and
`~/.agents/skills/` (`AGENTS_DIR_NAME = ".agents"`;
`global_skills_dir()` joins the home dir + `.agents` + `skills`).
There is no `.zed/skills/` lookup — the install is
`cp -r .zed/skills/* ~/.agents/skills/` (step 4). Do NOT point
Zed at the project's `.agents/skills/` — those copies carry the
HTML header Zed rejects.

## The 50KB catalog budget — measured, not hidden

Zed caps the total size of skill descriptions at 50KB
(`MAX_SKILL_DESCRIPTIONS_SIZE = 50 * 1024`, same source file;
the docs say skills that do not fit are dropped from the catalog
with a warning in the UI). DevPeak's 316 descriptions total
**49,841 bytes — 1,359 bytes (2.7%) under** (trimmed
2026-12-02 from 60,968 — 9,768 bytes, 19.1% over; the original
proof recorded 61,816, the rebuild re-measured 60,968. The trim
rewrote all 316 descriptions, keeping meaning and trigger
clauses; the test suite asserts the cap is met). So the full
catalog fits in Zed's view and no skill is dropped. The per-file
limits are fine: 0 descriptions over the 1,024-char limit,
largest file 60,447 bytes (studio-help, under the 100KB
per-file limit), longest 717 lines (studio-help, over Zed's
500-line guidance).

## Steps

1. Install Zed (macOS / Linux / Windows), one of:

   ```bash
   brew install --cask zed
   ```

   ```bash
   winget install -e --id ZedIndustries.Zed
   ```

   ```bash
   curl -f https://zed.dev/install.sh | sh
   ```

   The Linux installer places Zed in `~/.local/zed.app` and
   `~/.local/bin/zed`, and needs a Vulkan-compatible GPU for the
   best experience (glibc >= 2.31 x86_64 / >= 2.35 aarch64).
   On the studio's build machine Zed **1.30.2** was installed
   2026-12-01 (Sir's go): the official install script downloaded
   fine, then `tar` failed on ownership ("Cannot change ownership
   to uid 1001, gid 1002: Operation not permitted" — the container
   lacks CAP_CHOWN), and a copy from 25 Nov was already on disk,
   so only the `~/.local/bin/zed` symlink was missing. Zed
   refuses to run as root without `ZED_ALLOW_ROOT=true`.
   Headless on that machine it runs under a persistent
   `Xvfb :99` + lavapipe (software Vulkan,
   `mesa-vulkan-drivers` 25.2.8) — see the launch recipe in the
   proof log (`workspace/devpeak-live-tests-proof/wave1-zed/PROOF-LOG.md`).

2. Get a model. Zed's Agent Panel runs `agent.default_model`
   from settings (`.zed/settings.json` names provider `zed.dev`,
   model `claude-sonnet-4-5`). Either sign in to a Zed plan that
   includes the hosted models (Pro and Business include all
   hosted models; the Student plan does not include Claude Fable
   or Claude Opus, and the Pro trial includes GPT-6 Luna only),
   or put your own Anthropic key in the system keychain (the
   same model IDs work under provider `"anthropic"`). Until a
   model is configured the editor runs but the agent has nothing
   to run on — on the build machine the log says "cannot fetch
   Anthropic models without an API key". The golden run is
   blocked until this step happens; do not fake it.

3. Clone the DevPeak repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   cd devpeak
   ```

4. Copy the Zed view and the constitution into your project,
   then install the skills where Zed looks for them:

   ```bash
   cp -r .zed <your-project>/
   cp AGENTS.md <your-project>/
   cp -r .zed/skills/* ~/.agents/skills/
   ```

   The last line is the install: Zed loads skills only from
   `<worktree>/.agents/skills/` and `~/.agents/skills/`, never
   from `.zed/skills/` itself. For project-local use instead,
   copy them into your project's `.agents/skills/` — but use the
   `.zed/` copies, never the shared `.agents/skills/` copies
   (leading HTML header — Zed rejects them).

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

6. Wire the secret-scan hook — as a git pre-commit check. Zed has
   no hook mechanism, so there is no setting to write: copy the
   hook into your project's git hooks and make it executable:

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

7. Open your project in Zed. Skills are discovered from
   `~/.agents/skills/` (global) or your project's
   `.agents/skills/` (project-local, once the project is marked
   trusted), and invoked from the message editor as `/<name>`.
   The model that runs is `agent.default_model` in
   `.zed/settings.json` — agent frontmatter cannot bind a model
   in Zed, because the view carries no agents at all. The
   instructions come from `AGENTS.md` — with one caveat: if your
   project carries a `.rules` file, Zed reads it and ignores
   `AGENTS.md` (its priority list puts `.rules` first).

## 5-minute quickstart

Zed has no custom slash commands of its own, so the loop runs
through skills and command files:

1. Install for your harness (above) and open your project in
   Zed's Agent Panel (Write profile).
2. `/start` — say the goal in one sentence, for example "a task
   tracker with login, lists and due dates". The producer asks
   the stack and constraints, then writes the brief.
3. The rest of the loop — brief, spec, CRUD, TDD, review,
   release — by asking the panel to follow the command file:
   "follow `.agents/commands/brief.md`", then `spec.md`,
   `crud.md`, `tdd.md`, `review.md`, `release.md`, in order.
   Each command names the skill it runs; the agent reads the
   skill from `~/.agents/skills/` and follows it step by step.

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

Zed models are picked in settings as `agent.default_model`
`{provider, model}`. The tier mapping below uses Zed-hosted
models (provider `zed.dev`, billed through Zed), checked
2026-12-01 from Zed's own docs and re-checked 2026-12-02
against the zed-hosted-models page (all three display names
still listed with the same provider prices).

| Tier | Zed model | Context | Price per 1M tokens (provider) |
| --- | --- | --- | --- |
| strong | claude-opus-5.5 | 1,000,000 tokens | $4.00 in / $20.00 out |
| default | claude-sonnet-4-5 | 200,000 tokens | $3.00 in / $15.00 out |
| fast | claude-haiku-5.5 | 100,000 tokens | $0.10 in / $0.50 out |

The IDs are the kebab-case form Zed itself uses in its settings
examples: the agent-profiles doc shows `{"provider": "zed.dev",
"model": "claude-sonnet-4-5"}` verbatim — only the default ID is
seen verbatim in a settings example, so re-check all three
against the installed Zed's model picker before launch. Zed
retires hosted models regularly (the same page lists Claude
Sonnet 4 → Sonnet 5.5, Gemini 2.5 Pro → 3.1 Pro and the xAI
retirements). Plan caveat: Zed Pro and Zed Business include all
hosted models; the Student plan does not include Claude Fable or
Claude Opus, and the Pro trial includes GPT-6 Luna only — on a
trial/Student plan the Claude tiers below are not available
hosted, so bring your own Anthropic key instead (the same model
IDs under provider `"anthropic"`). Change a tier mapping in
`adapters/zed/models.yaml` and re-run
`scripts/sync_harnesses.py` — never edit `.zed/settings.json`
by hand.

## Golden run

**BLOCKED ON A MODEL, honestly recorded.** Zed 1.30.2 is
installed on the build machine and runs headless (persistent
`Xvfb :99`, lavapipe, log proves `llvmpipe (LLVM 20.1.2)`), but
no model is configured — the log says "cannot fetch Anthropic
models without an API key", and there is no Zed plan login or
Anthropic key on the machine. The golden run (the standard loop
`/start` → `/brief` → `/spec` → `/crud` → `/tdd` → `/review` →
`/release` on the loans feature, in the Agent Panel on the Write
profile, skills invoked as `/<name>`, command files followed by
asking the panel to follow `.agents/commands/<name>.md`) needs
that model first. What was provable without a model IS proved:
the view generates from core/ (sync drift zero), every skill
reaches the view intact (2,212/2,212 simulated cells — a parity
check, not a live run, labelled simulated everywhere), every
skill installs under Zed's own loader rules (frontmatter check
316/316 + fresh-install `zed-precommit` branch), the settings
file names the right model, and the pre-commit hook blocks a
staged secret and passes a clean file. Full evidence in
`workspace/devpeak-live-tests-proof/wave1-zed/` (PROOF-LOG.md +
`frontmatter-check.txt`, `hook-zed-runs.log`,
`config-check.txt`, `models-check.txt`,
`zed-source-quotes.txt`, `discovery-note.txt`).
