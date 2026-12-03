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

Current: 123 agents, 316 skills, 35 rules, 110 commands, 180 templates.

## Quickstart

Five minutes from clone to your first run.

1. Clone the repo:

   ```bash
   git clone https://github.com/iamShimanto/devpeak.git
   ```

2. Copy your harness's view into your project — see the table below.
3. Open the project in your harness and run `/start` with a one-sentence
   goal, for example: "a task tracker with login, lists and due dates".
   Then follow the loop: `/brief` → `/spec` → `/crud` → `/tdd` →
   `/review` → `/release`.

## Install

Pick your harness. Copy the view folder(s) plus `AGENTS.md` into your
project root, then open the project in that harness. Full steps, sign-in
and model tiers are in the install guide linked per row.

| Harness | Copy into your project | Install guide | Live proof |
| --- | --- | --- | --- |
| Claude Code | `.claude/`, `AGENTS.md`, `CLAUDE.md` | [INSTALL-CLAUDE-CODE.md](docs/INSTALL-CLAUDE-CODE.md) | ⏳ Not yet |
| Codex | `.agents/`, `AGENTS.md` | [INSTALL-CODEX.md](docs/INSTALL-CODEX.md) | ✅ Verified |
| Google Antigravity | `.agents/`, `AGENTS.md` | [INSTALL-ANTIGRAVITY.md](docs/INSTALL-ANTIGRAVITY.md) | ⏳ Not yet |
| Gemini CLI | `.gemini/`, `.agents/`, `GEMINI.md`, `AGENTS.md` | [INSTALL-GEMINI-CLI.md](docs/INSTALL-GEMINI-CLI.md) | ✅ Verified |
| Qoder | `.qoder/`, `AGENTS.md` | [INSTALL-QODER.md](docs/INSTALL-QODER.md) | ⏳ Not yet |
| Kimi Code CLI | `.kimi-code/`, `AGENTS.md` | [INSTALL-KIMI-CODE.md](docs/INSTALL-KIMI-CODE.md) | 🔶 Relay only |
| Zed | `.zed/skills/*` → `~/.agents/skills/` | [INSTALL-ZED.md](docs/INSTALL-ZED.md) | ⏳ Not yet |
| VS Code / Copilot | `.github/`, `AGENTS.md` | [INSTALL-VS-CODE.md](docs/INSTALL-VS-CODE.md) | ⏳ Not yet |
| Qwen Code CLI | `.qwen/`, `AGENTS.md` | [INSTALL-QWEN-CODE.md](docs/INSTALL-QWEN-CODE.md) | 🔶 Relay only |
| Trae | `.trae/`, `AGENTS.md` | [INSTALL-TRAE.md](docs/INSTALL-TRAE.md) | ⏳ Not yet |
| Kiro | `.kiro/`, `AGENTS.md` | [INSTALL-KIRO-CODE.md](docs/INSTALL-KIRO-CODE.md) | ✅ Verified |
| CodeBuddy | `.codebuddy/`, `AGENTS.md` | [INSTALL-CODEBUDDY.md](docs/INSTALL-CODEBUDDY.md) | 🔶 Relay only |
| Grok | `.grok/`, `AGENTS.md` | [INSTALL-GROK.md](docs/INSTALL-GROK.md) | 🔶 Relay only |
| OpenClaw | `skills/`, `AGENTS.md` | [INSTALL-OPENCLAW.md](docs/INSTALL-OPENCLAW.md) | 🔶 Partial |
| Pi | `.pi/`, `AGENTS.md` | [INSTALL-PI.md](docs/INSTALL-PI.md) | ⏳ Not yet |
| Adal | `.adal/`, `AGENTS.md` | [INSTALL-ADAL.md](docs/INSTALL-ADAL.md) | ⏳ Not yet |
| Hermes | `.hermes/`, `AGENTS.md` | [INSTALL-HERMES.md](docs/INSTALL-HERMES.md) | ⏳ Not yet |
| Kilo Code | `.kilo/`, `AGENTS.md` | [INSTALL-KILOCODE.md](docs/INSTALL-KILOCODE.md) | 🔶 Partial |
| Cursor / OpenCode | `.agents/`, `AGENTS.md` | [INSTALL-CURSOR-OPENCODE.md](docs/INSTALL-CURSOR-OPENCODE.md) | ⏳ Not yet |

**Live proof — what the marks mean.** ✅ Verified: the full golden-run
loop passed on the real harness with its real model. 🔶 Relay only: the
loop passed, but through a relay model — it proves the harness mechanics,
not the vendor's model. 🔶 Partial: the loop is still incomplete.
⏳ Not yet: no live run yet — adapter plus simulated parity only
(316/316 skills reach every view intact). Live runs are labelled live
everywhere; simulated runs are labelled simulated, never presented as
live.

**Install notes.** Zed loads skills only from `~/.agents/skills/`, so its
skills go there, not into your project. OpenClaw is the opposite: the
project itself must be the agent's workspace
(`openclaw agents add main --workspace <your-project>`). Kilo Code,
OpenClaw, Trae, Zed and Codex have no tool-call hook, so the secret scan
runs as a git pre-commit check there — the install guide shows the two
copies it needs.

## The loop

Seven commands take a goal from a sentence to a release. Each one is a
chain of agents and skills, defined once in `core/commands/`.

| Command | What happens |
| --- | --- |
| `/start` | Say the goal in one sentence. The producer asks the stack and constraints, then writes the brief. |
| `/brief` | The goal becomes a one-page brief: milestones, task list, risks. |
| `/spec` | The technical director writes the spec: data model, API contract, tasks. |
| `/crud` | Developers build it module by module — route, service, repository, schema, test. |
| `/tdd` | Tests first: a failing test, then the smallest code that turns it green. |
| `/review` | The code reviewer checks correctness, security basics, readability and coverage — verdict APPROVED or NEEDS CHANGES. |
| `/release` | Changelog, version and deploy checklist. |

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
- `studio-tests/` — 4,906 checks, 0 fail. See
  [studio-tests/README.md](studio-tests/README.md).
- `docs/` — install guides, the harness map, workflows and FAQ.

Generated views are committed on purpose, so a clone works without
running anything — but nobody edits them by hand. Change `core/`, run
sync, commit both together.

## Docs

- [Getting started](docs/getting-started.md) — clone to a shipped
  feature in about five minutes.
- [Harness map](docs/HARNESS-MAP.md) — every harness, where its view
  lives, its models and its hooks.
- [Eval report](docs/EVAL-REPORT.md) — simulated parity 5,688/5,688 cells
  and studio tests 4,906/4,906. Generated, never hand-written.
- [Workflows](docs/WORKFLOWS.md) — how the studio runs a job end to end.
- [FAQ](docs/FAQ.md) — the questions every new user asks.
- [Coverage](docs/COVERAGE.md) — the roster against the plan targets.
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
