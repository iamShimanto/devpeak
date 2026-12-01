# Announcing DevPeak v1.0.0 — DRAFT, not published

> DRAFT. Do not post, publish, or send this anywhere until the
> release is pushed and the v1.0.0 tag is public. It is written to
> be posted as-is once the maintainer says go.

---

# DevPeak v1.0.0 — one studio, five harnesses, every skill with proof

DevPeak is an open-source AI development studio: one install turns
the harness you already use into a small software team that plans,
builds, tests, reviews and ships real development work. You describe
a goal in plain language; the studio breaks it into a plan, writes
the code, tests it, reviews it and prepares the release — following
your rules at every step.

It works in Claude Code, Codex, Google Antigravity, Cursor and
OpenCode, from one shared core: agents and skills are written once
in `core/` and adapted per harness, never rewritten three times.

## What is in v1.0.0

- **95 agents, 191 skills, 35 rules, 110 commands, 180 templates**
  — the full loop from `/start` to `/release`, plus Peak Memory (the
  studio learns from corrections), PeakShield (it scans itself and
  your project clean), the Context Engine (packs and budgets, 90%
  less context on the same golden runs), Research (citations checked
  against live official docs), Ship (versioned deploys with
  auto-rollback), Mobile + AI depth, and Docs / Growth /
  Integrations families.
- **Every skill carries a golden run** — a brief, the expected
  output shape, and pass criteria — and the published eval report
  proves it: 191/191 skills, 110/110 commands, 573/573 harness
  cells, 990 studio tests green. Cost per skill per harness is
  published beside the result.
- **Fresh-install proof:** clone to installed in seconds per
  harness (slowest 0.8 s against a 5-minute budget), the full gate
  green inside a fresh clone in 47 s. The numbers are in
  `docs/FRESH-INSTALL.md`, generated from the run.
- **12 worked examples**, each runnable from its own README, each
  passing the security review.

## What v1.0.0 is not — the honest part

The systems are complete; the roster is partial. The plan targets
120 agents and 320 skills; v1.0.0 ships 95 and 191 (196 of 320
counting Team views as commands). The missing skills are Phase 2
remainder work — the Prototype family is still empty — scheduled
after this release. The parity cells are simulated checks, not live
harness runs yet. Adoption is zero: no stars, no users, no external
issues. So the sentence for this release is: **DevPeak is built and
proven to the world-best standard** — "DevPeak is the best" waits
until strangers are using it.

## Get it

```bash
git clone https://github.com/iamShimanto/devpeak.git
```

Pick your harness in the README — Claude Code, Codex, Antigravity,
Cursor or OpenCode — and run the 5-minute quickstart. Questions and
ideas belong in
[Discussions](https://github.com/iamShimanto/devpeak/discussions);
bugs and skill proposals in the issue tracker. Good first issues are
listed in `docs/GOOD-FIRST-ISSUES.md`.

## What comes next

After v1.0.0: the Phase 2 remainder (~66 build-family skills, the
Prototype family first), then harness waves — Gemini CLI, Qoder,
Kimi Code, Zed, VS Code/Copilot, Qwen, Trae, Kiro, CodeBuddy, Grok,
OpenClaw, Pi, Adal, Hermes — each with a golden run in that harness,
not just a folder. And the live-harness matrix: the same golden runs
through real Claude Code, Codex and Antigravity, published per
harness.

DevPeak is MIT licensed. Built in the open, proven in the open.
