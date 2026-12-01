# FAQ

## What is DevPeak?

An open-source AI development studio. One install turns the harness you
already use into a small software team that plans, builds, tests, reviews
and ships real development work — web apps, APIs, backends, mobile basics,
databases, auth, payments, testing, DevOps and docs.

## Is it a game studio?

No. Coding and development first. Game development is a separate studio
that may come later on the same skeleton — it is not part of v1.

## Which tools does it work in?

Claude Code, Codex and Google Antigravity in v1, plus Cursor and OpenCode
on the same core. One core is written once in `core/` and adapted per
harness; see [HARNESS-MAP.md](HARNESS-MAP.md).

## Is Bangla supported?

No — English only in v1. DevPeak targets developers worldwide, so every
agent, skill, rule, template and doc is written in English from day one.
Language packs (Bangla first, if demand appears) come after v1.0 as a
separate layer that does not touch the English core.

## Do I need to pay for a model or a backend?

No. DevPeak is a set of prompts, workflows and templates plus one small
check script. It runs on the models and accounts you already have in your
own harness. There is no hosted SaaS and no paid backend.

## What stack does the MVP prove?

Next.js + Node, PostgreSQL, pnpm. The proof run is one full loop —
`/start` to `/release` on a small CRUD feature — completed separately in
Claude Code, Codex and Antigravity. Other stacks (Python, Go and more)
slot into the same folders afterwards.

## How do I keep my harness views in sync?

You don't — the sync script does. Change `core/`, run
`python3 scripts/sync_harnesses.py`, and commit the regenerated views
with your change. Never hand-edit `.claude/`, `.agents/`,
`.codex-plugin/`, `AGENTS.md` or `CLAUDE.md`; CI fails the PR if a
generated file differs from the sync output.

## What does the hook actually do?

`core/hooks/studio-check.py` is the one check engine, wired into each
harness. In the MVP it does one thing: it blocks a write that contains a
secret-like string (API key, password, token pattern) and explains why.
It never prints the secret back. Later checks (forbidden patterns, module
boundaries, missing tests) follow the same pattern.

## Can I add my own agent or skill?

Yes — that is the point. One job per agent, numbered steps per skill, a
test for every addition. See `CONTRIBUTING.md` in the repo root.

## Where does the studio go after v1?

Design, content, marketing, business, data and video studios, each on
the same skeleton with its own roster and workflows. See
[FUTURE-STUDIOS.md](FUTURE-STUDIOS.md).
