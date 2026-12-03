# DevPeak

[![Validate](https://github.com/iamShimanto/devpeak/actions/workflows/validate.yml/badge.svg)](https://github.com/iamShimanto/devpeak/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

DevPeak is an open-source AI development studio: one install turns the
harness you already use into a small software team that plans, builds,
tests, reviews and ships real development work.

You describe a goal in plain language. The studio breaks it into a plan,
writes the code, tests it, reviews it and prepares the release — following
your rules at every step. It works in 18 harnesses, from one shared core:
agents and skills are written once in `core/` and adapted per harness,
never rewritten per harness.

## Install and use

Five minutes from clone to your first run.

**Install — pick one:**

- Easiest, no clone — download the installer and run it (it only
  copies files; read it first if you like — it is
  [install.sh](install.sh)):

  ```bash
  curl -fsSL https://raw.githubusercontent.com/iamShimanto/devpeak/main/install.sh \
    -o /tmp/devpeak-install.sh
  bash /tmp/devpeak-install.sh --harness pi --project ~/my-project
  ```

- From a clone:

  ```bash
  git clone https://github.com/iamShimanto/devpeak.git
  ./install.sh --harness pi --project ~/my-project
  ```

  Leave the flags out and it asks which harness and which project.
  Any of the 18 harnesses works — `--harness` takes the id from the
  table below.

- Global, every project: install once and it works in every project —
  only Claude Code, Kilo Code, OpenClaw and Zed so far (their global
  locations are proved; the rest stay per-project):

  ```bash
  ./install.sh --global --harness claude-code
  ```

  It merges into your own global folders — your own skills and
  settings are left alone.

- Manual, no script: copy your harness's files into your project
  yourself — the table below says what to copy. Example — Claude
  Code: copy `.claude/` and `AGENTS.md` into your project folder.

Then open your project in that harness. Done — the studio is ready.

**Use — 3 steps:**

1. Type `/start` and write your goal in one sentence, for example:
   "a task tracker with login, lists and due dates".
2. Answer its questions about stack and constraints. It writes the brief.
3. Then run the commands in order: `/brief` → `/spec` → `/crud` →
   `/tdd` → `/review` → `/release`. Each one does its job and hands
   over to the next — you just read, answer, and approve.

## All harnesses

Pick your harness. Copy the view folder(s) plus `AGENTS.md` into your
project root, then open the project in that harness. Full steps, sign-in
and model tiers are in the install guide linked per row.

| Harness | Copy into your project | Install guide |
| --- | --- | --- |
| Claude Code | `.claude/`, `AGENTS.md`, `CLAUDE.md` | [INSTALL-CLAUDE-CODE.md](docs/INSTALL-CLAUDE-CODE.md) |
| Codex | `.agents/`, `AGENTS.md` | [INSTALL-CODEX.md](docs/INSTALL-CODEX.md) |
| Google Antigravity | `.agents/`, `AGENTS.md` | [INSTALL-ANTIGRAVITY.md](docs/INSTALL-ANTIGRAVITY.md) |
| Gemini CLI | `.gemini/`, `.agents/`, `GEMINI.md`, `AGENTS.md` | [INSTALL-GEMINI-CLI.md](docs/INSTALL-GEMINI-CLI.md) |
| Qoder | `.qoder/`, `AGENTS.md` | [INSTALL-QODER.md](docs/INSTALL-QODER.md) |
| Kimi Code CLI | `.kimi-code/`, `AGENTS.md` | [INSTALL-KIMI-CODE.md](docs/INSTALL-KIMI-CODE.md) |
| Zed | `.zed/skills/*` → `~/.agents/skills/` | [INSTALL-ZED.md](docs/INSTALL-ZED.md) |
| VS Code / Copilot | `.github/`, `AGENTS.md` | [INSTALL-VS-CODE.md](docs/INSTALL-VS-CODE.md) |
| Qwen Code CLI | `.qwen/`, `AGENTS.md` | [INSTALL-QWEN-CODE.md](docs/INSTALL-QWEN-CODE.md) |
| Trae | `.trae/`, `AGENTS.md` | [INSTALL-TRAE.md](docs/INSTALL-TRAE.md) |
| Kiro | `.kiro/`, `AGENTS.md` | [INSTALL-KIRO-CODE.md](docs/INSTALL-KIRO-CODE.md) |
| CodeBuddy | `.codebuddy/`, `AGENTS.md` | [INSTALL-CODEBUDDY.md](docs/INSTALL-CODEBUDDY.md) |
| Grok | `.grok/`, `AGENTS.md` | [INSTALL-GROK.md](docs/INSTALL-GROK.md) |
| OpenClaw | `skills/`, `AGENTS.md` | [INSTALL-OPENCLAW.md](docs/INSTALL-OPENCLAW.md) |
| Pi | `.pi/`, `AGENTS.md` | [INSTALL-PI.md](docs/INSTALL-PI.md) |
| Adal | `.adal/`, `AGENTS.md` | [INSTALL-ADAL.md](docs/INSTALL-ADAL.md) |
| Hermes | `.hermes/`, `AGENTS.md` | [INSTALL-HERMES.md](docs/INSTALL-HERMES.md) |
| Kilo Code | `.kilo/`, `AGENTS.md` | [INSTALL-KILOCODE.md](docs/INSTALL-KILOCODE.md) |
| Cursor / OpenCode | `.agents/`, `AGENTS.md` | [INSTALL-CURSOR-OPENCODE.md](docs/INSTALL-CURSOR-OPENCODE.md) |

**Install notes.** Zed loads skills only from `~/.agents/skills/`, so its
skills go there, not into your project. OpenClaw is the opposite: the
project itself must be the agent's workspace
(`openclaw agents add main --workspace <your-project>`). Kilo Code,
OpenClaw, Trae, Zed and Codex have no tool-call hook, so the secret scan
runs as a git pre-commit check there — the install guide shows the two
copies it needs.

## The loop

Seven commands take a goal from a sentence to a release.

| Command | What it does |
| --- | --- |
| `/start` | You tell it your goal in one sentence. |
| `/brief` | It turns the goal into a one-page plan: milestones, tasks, risks. |
| `/spec` | It writes the technical spec: data, API, tasks. |
| `/crud` | It builds the feature, module by module, with tests. |
| `/tdd` | It writes the failing test first, then the code that turns it green. |
| `/review` | It reviews the code and says APPROVED or NEEDS CHANGES. |
| `/release` | It writes the changelog, version and deploy checklist. |

## What you get

- **One core, every harness.** Agents, skills, rules and commands are
  written once in `core/` and generated into every view by
  `scripts/sync_harnesses.py`. Fix once, and all 18 harnesses improve.
- **Model tiers, not model names.** Core files name only `strong`,
  `default` or `fast`. Each adapter translates the tier into that
  harness's models — a model change is a one-line adapter edit.
- **PeakShield.** A secret scan that blocks secrets before they are
  written — wired as a hook where the harness supports one, as a git
  pre-commit check where it does not. See [docs/SHIELD.md](docs/SHIELD.md).
- **Peak Memory and the Context Engine.** The studio remembers decisions
  and works inside a token budget instead of drowning in context. See
  [docs/MEMORY.md](docs/MEMORY.md) and
  [docs/CONTEXT-ENGINE.md](docs/CONTEXT-ENGINE.md).
- **Worked examples.** Twelve small, real examples in
  [examples/](examples/) — a SaaS backend, a JSON-only API, ecommerce,
  realtime chat and more. Each one is code plus a README, a threat model
  and its own tests.

## How it is organised

- `core/` — the source of truth, hand-written only: agents (one file
  each, `model_tier` only, never a harness model name), skills (one
  folder each with `SKILL.md`), commands (one file each, chaining named
  agents and skills), rules, hooks and templates.
- `adapters/` — one thin folder per harness: folder mapping, model names
  and hook wiring. The only place a harness model name may appear.
- `scripts/sync_harnesses.py` — reads `core/` + `adapters/` and generates
  the views for all 19 harnesses (18 named harnesses plus Cursor /
  OpenCode, which share the `.agents/` view with Codex and Antigravity).
- `scripts/validate_core.py` — checks frontmatter, sections, links,
  naming and the no-model-names rule in `core/`.
- `studio-tests/` — the test suite. See
  [studio-tests/README.md](studio-tests/README.md).
- `docs/` — install guides, the harness map, workflows and FAQ.

## Docs

- [Getting started](docs/getting-started.md) — clone to a shipped
  feature in about five minutes.
- [Harness map](docs/HARNESS-MAP.md) — every harness, where its view
  lives, its models and its hooks.
- [Eval report](docs/EVAL-REPORT.md) — how the views are checked for
  parity. Generated, never hand-written.
- [Workflows](docs/WORKFLOWS.md) — how the studio runs a job end to end.
- [FAQ](docs/FAQ.md) — the questions every new user asks.
- [Coverage](docs/COVERAGE.md) — the full roster of agents, skills,
  rules and commands.
- [Fresh install](docs/FRESH-INSTALL.md) — what a clean install proves.
- [Security](docs/SECURITY.md) — the security model, in one page.

Every harness has its own install guide in `docs/INSTALL-<HARNESS>.md`,
linked from the table above.

## Contributing

One job per agent, numbered steps per skill, a test for every addition,
and never hand-edit a generated file. Run sync and validate before every
pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

Never commit secrets — the hook blocks them, and the rule is absolute.
To report a vulnerability, see [SECURITY.md](SECURITY.md).

## Licence

MIT. See [LICENSE](LICENSE).
