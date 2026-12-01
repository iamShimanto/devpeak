# Good first issues

Small, real issues a first contributor can close. Each one names the
files involved and what "done" means. If an issue turns out bigger
than it looks, say so in the PR — a smaller honest fix beats a big
half-finished one.

New here? Read `CONTRIBUTING.md` first, and ask in
[Discussions](https://github.com/iamShimanto/devpeak/discussions) if
anything is unclear. The test gate for every change is the four
commands in `CONTRIBUTING.md` ("Before every pull request").

## 1. The secret check misses bare `FOO_KEY = "..."`

**The gap:** `core/hooks/studio-check.py` catches a secret assignment
only when the variable name looks like `api_key`, `token`, `secret`
or `password`. A line like `FOO_KEY = "sk-live-..."` sails through
— the scanner never looks at the `_KEY` suffix on its own. This is a
known gap, listed in `docs/EVAL-REPORT.md` under Honest limits.

**Done means:** a fixture with a bare `*_KEY = "<random-looking
value>"` is BLOCKED by the hook (without the hook ever printing the
value back), the existing 15 Shield fixtures still pass, and a plain
`FOO_KEY = "test"` placeholder still passes — the fix must not turn
every config key into a false positive.

**Files:** `core/hooks/studio-check.py`,
`scripts/peak_shield.py --test-fixtures`, `studio-tests/test_hooks.py`.

## 2. Verify the Antigravity `hooks.json` shape

**The gap:** `adapters/antigravity/hooks.json.tmpl` is a template
whose shape is unverified — nobody has run it against a real
Antigravity install. The generated `.agents/hooks.json` is what the
harness reads, and if the shape is wrong the hook silently never
runs.

**Done means:** either the shape is verified against Antigravity's
real hook contract (with the source cited and dated in the template
comment), or the template gains a comment stating exactly how a user
verifies it, and `docs/HARNESS-MAP.md` says the same. No guessing
presented as fact.

**Files:** `adapters/antigravity/hooks.json.tmpl`,
`docs/HARNESS-MAP.md`, `docs/INSTALL-ANTIGRAVITY.md`.

## 3. Verify the Codex model names

**The gap:** `adapters/codex/models.yaml` carries placeholder model
names marked VERIFY AT BUILD TIME. The adapter is the only place a
harness model name may appear, so a wrong name here ships a broken
mapping to every Codex user.

**Done means:** the names are checked against Codex's current model
list (source cited and dated in the file), placeholders are replaced
or removed, and `scripts/validate_core.py` still passes — it forbids
model names in `core/` but must keep allowing them in `adapters/`.

**Files:** `adapters/codex/models.yaml`.

## 4. Decide the rules cap: 35 vs the plan's 32

**The gap:** the studio has 35 rules; the Grand Plan targets 32.
Three extra rules arrived across Phases 8–11 and nobody has decided
whether 32 is a hard cap. This is a decision issue, not just a code
issue.

**Done means:** a short note in `docs/COVERAGE.md` (or the plan's
roster section) records the decision — either 32 is a hard cap and
three rules are merged or removed with reasons, or the cap is raised
to 35 with the reason stated. Either outcome is fine; an undecided
count is not.

**Files:** `docs/COVERAGE.md`, `core/rules/`.

## 5. Rename `laravel-framework-specialist` to its roster name

**The gap:** the agent on disk is `laravel-framework-specialist`,
but the plan's roster names the seat
`php-laravel-framework-specialist`. The coverage audit counts it as
an extra holding a plan-named seat. One name should win.

**Done means:** the agent is renamed (file, frontmatter, every
reference in `core/` and docs, plus the generated views re-synced),
or the roster is updated to the on-disk name with the reason
recorded — and `scripts/coverage.py --check` still passes.

**Files:** `core/agents/laravel-framework-specialist.md`,
`scripts/validate_data.py`, `docs/COVERAGE.md`.

## 6. Make the RAG eval robust to new docs

**The gap:** twice now (Phases 12 and 13), a new doc outranked the
intended source for a RAG eval question, and the eval had to be
fixed by editing a doc or a question. The retriever is fine; the
eval set is fragile to ordinary doc growth.

**Done means:** a regression check — in `studio-tests/` or in the
RAG eval itself — that fails loudly when a new doc changes which
source tops a question, or a documented rule for how eval questions
are worded so they stay anchored to one source. The eval set itself
must still be 10/10.

**Files:** `core/ai/rag-eval-set.json`, `scripts/peak_rag.py`,
`studio-tests/test_context.py`.

## 7. Shrink `studio-help` under the context budget

**The gap:** `studio-help` is the one skill over the 2,000-token
full-load budget (11,109 tokens — it lists the whole roster) and
lives on the single named exception in
`scripts/context-budget-exceptions.json`. The exception is honest,
but it is still a debt.

**Done means:** the skill loads its roster sections through
`context-retrieve` instead of listing them whole, the measured
tokens drop under 2,000, the exception entry is removed, and the
eval harness still passes. If the roster cannot be cut without
losing the help a new user needs, say so in the PR and close this
issue as "won't fix, by design" with the reason.

**Files:** `core/skills/studio-help/SKILL.md`,
`scripts/context-budget-exceptions.json`,
`scripts/context-metrics.json`.

## 8. Re-measure the fresh install over a real network clone

**The gap:** `docs/FRESH-INSTALL.md` is measured from a local clone
(a stranger cloning over the network waits on their connection, not
on those seconds), and the report says so. The number is true for
what it measures, and incomplete for what a stranger experiences.

**Done means:** a fresh-install run from a real network clone
(`git clone https://github.com/iamShimanto/devpeak.git`), with the
clone seconds recorded separately from the gate seconds, and the
report updated to carry both numbers. Needs network access and a
pushed repo — do not attempt it until the release is pushed.

**Files:** `scripts/fresh_install_test.py`, `docs/FRESH-INSTALL.md`.

## 9. Build the first Build frontend skill

**The gap:** the Build frontend family is 5/28 — the least-built
family left in the studio after the Prototype (12/12) and Build
backend (30/30) slices, and the next Phase 2 remainder work. Its
7 plan-named skills still missing are `a11y-check`,
`animation-pass`, `design-system`, `design-to-code`, `i18n-ready`,
`seo-page`, `theme-setup`, plus 16 unnamed slots.

**Done means:** pick ONE Build frontend skill named in the plan,
build it to the v6 anatomy (frontmatter, numbered steps, inputs,
outputs, skip-excuses, red flags, golden run, done-checklist),
state its distinction from its near neighbour in its own file, wire
it to an existing agent (do not invent a new agent for one skill),
and pass `validate_core.py` + `run_evals.py`. The family moves to
6/28 — honest progress, not a padded count.

**Files:** `core/skills/<new-skill>/SKILL.md`,
`scripts/validate_data.py` (family roster).

## 10. Decide the installed-hook layout for Claude Code / Antigravity

**The gap:** `.claude/settings.json` and `.agents/hooks.json` wire the
hook as `python3 core/hooks/studio-check.py`, which resolves only when
the studio repo is the project root (or `core/` was copied with the
views). A user who copies only `.claude/` + `AGENTS.md` + `CLAUDE.md`
into another project gets a hook command that points at nothing — and
the failure is silent. The fresh-install test checks the wiring names
the hook, not that the path resolves in an installed project.

**Done means:** a decided, documented layout — either the hook script
is copied into the installed view by sync (and the wiring points at
the copy), or the install docs state plainly that the hook runs from
the studio repo and the user must copy `core/hooks/studio-check.py`
into their project and point the command at it. Either outcome is
fine; a silently dead hook is not.

**Files:** `scripts/sync_harnesses.py`, `adapters/claude/`,
`adapters/antigravity/`, `docs/INSTALL-CLAUDE-CODE.md`,
`docs/INSTALL-ANTIGRAVITY.md`.

## 11. Verify the Cursor install end to end

**The gap:** the Cursor / OpenCode install shares the `.agents/`
view with Antigravity and is documented in one short section of the
README. Nobody has walked the Cursor install from a fresh clone in
a real Cursor project and confirmed the skills actually appear.

**Done means:** a stranger's-eye walkthrough (fresh clone, copy
`.agents/` + `AGENTS.md` into a test project, open in Cursor, confirm
a skill and a command are visible and runnable), with every gap
found fixed in `docs/INSTALL-CURSOR-OPENCODE.md` or the README. If
you have no Cursor licence, verify OpenCode instead and say which
one you used.

**Files:** `docs/INSTALL-CURSOR-OPENCODE.md`, `README.md`.
