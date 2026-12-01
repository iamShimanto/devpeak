# Context Engine policy

The Context Engine is the studio's token discipline: load less, keep
what matters, measure everything. A run that loads the whole studio
for a one-line fix is a run that pays for context it never uses — and
a run that pastes whole files to answer one question is a run that
will run out of room halfway through the answer. This policy is the
rule that stops both.

The policy lives in `core/context/` and applies to every harness the
same way, because it is about what the agent loads, not about which
harness runs it. Packs live in the user's own project, as plain files
under `.devpeak/context/` — never a hosted backend, never a hidden
store. See [PACK-FORMAT.md](PACK-FORMAT.md) for the pack file format,
and [docs/CONTEXT-ENGINE.md](../../docs/CONTEXT-ENGINE.md) for the
user guide.

## The three rules

1. **Load less.** Agents load skill descriptions first and full skills
   only on a match. Files are summarised into context-packs instead of
   pasted whole. A description is roughly 40–60 tokens; a full skill
   is roughly 700–2,000. Loading the description first is the whole
   saving: the run pays for the catalogue, not for every skill in it.
2. **Keep what matters.** Decisions, contracts, and test results stay
   pinned. Exploration output is filed and retrieved on demand — it is
   kept, not deleted, but it does not sit in context while the run
   works. A pinned item is named in the pack's pin list; anything not
   pinned is filed.
3. **Measure it.** Every golden run records the context it used, so a
   bloated skill is visible in CI and gets pruned. What is not
   measured grows quietly; what is measured gets a budget, a report,
   and a prune.

## Layout

```text
.devpeak/context/
  packs/<slug>.md        # one pack per run or job, from core/templates/context-pack.md
  filed/<name>.md        # exploration output filed for retrieval on demand
  metrics/runs.jsonl     # one line per run: skill, context used, mode, result
```

The studio's own live measurement lives in
`scripts/context-metrics.json`, written by
`scripts/peak_context.py measure` and checked by `run_evals.py`. A
user project keeps its own `metrics/runs.jsonl`; the studio repo keeps
the per-skill table so CI can report the top context users.

## Budgets

- **A full skill has a 2,000-token budget for its load.** The number is an
  estimate (characters divided by 4, the same estimate the script
  uses). A skill over budget is not deleted on the spot — it is listed
  in the CI report as over budget, and the context-prune skill owns
  the fix: split the skill, or move its long examples into a pack and
  retrieve them on demand. The one honest exception is `studio-help`:
  it lists the whole roster, so its size is the roster itself; it
  stays over budget with the reason recorded in its golden run, and
  its sections are loaded through context-retrieve instead of whole.
- **A pack has a budget set when it is built** (default 4,000 tokens).
  `peak_context.py pack build` refuses a pack over its budget and
  names the biggest items, so the builder prunes before the run
  starts instead of halfway through it.
- **A golden run records its context.** Every skill's golden run
  carries a `Context:` line: the tokens to load the full skill and
  the tokens descriptions-first. The line is a snapshot taken when
  the skill was written; `scripts/context-metrics.json` is the live
  measurement. The hook warns when a skill's golden run has no
  `Context:` line — a skill that does not say what it costs is a
  skill whose cost nobody is watching.

## Pinning

Pin what the run must not lose: decisions (with their reasons),
contracts (the API shapes and status codes the build must match),
and test results (what passed, what failed, and the numbers). A pin
is recorded in the pack under `## Pinned`, with its source file and
line, so a later reader can check it instead of trusting the pack.

Do not pin exploration output: a search result, a list of files
touched, a draft that was superseded. Exploration is filed under
`## Filed` with its path in `filed/`, and retrieved by
context-retrieve only when a later step asks for that exact item.

The pin list is decided by the context-pin skill and owned by the
context-engineer. A run that pins everything has pinned nothing —
the pin list is short on purpose, and a pack with more pinned items
than filed ones is a pack that was not pruned.

## Pruning

Prune on a schedule and before every long run: drop the filed
exploration output from the pack, keep every pinned item intact, and
record the prune in the pack's `## History` with the reason and the
date. Pruning never deletes a filed file — it removes the entry from
the pack, so the filed output is still on disk for retrieval. A
prune that removes a pinned item is a bug, not a prune: the
context-prune skill checks the pinned list before and after, and the
proof for a prune is that the pinned items are unchanged.

A skill over its token budget is pruned the same way: split it into
two skills, or move its long examples into a pack the skill
retrieves on demand. Pruning is a fix with a record, not a silent
trim — the CHANGELOG entry says which skill was pruned and why.

## Metrics

Every run records one line in `metrics/runs.jsonl`: the skill, the
context used in tokens, the mode (`full` or `packed`), and the
result (`pass` or `fail`). The context-measure skill owns the record;
`peak_context.py record` writes it; `peak_context.py report` reads
it back as the top context users, with over-budget skills flagged.

The studio's CI reports the top context users on every pull request
from the committed table, and the eval harness fails if that table is
stale — it re-runs `measure` into a temp file and compares. A skill
that jumps sharply in size after a change is reviewed before it merges,
the same as a failing test would be — size is part of quality, and the
eval-standards rule says so.

## Guardrails

- A pack never holds a secret, a credential, or personal data. The
  hook blocks secrets in memory and context files alike, and the
  context scripts refuse secret-like values the same way
  `peak_memory.py` does.
- A pack is a summary, not a copy: it records where the full file
  lives, so a reader can always go back to the source. A pack that
  disagrees with its source is wrong, and the source wins.
- Packs never leave the user's machine. They are plain files in the
  user's project, like memory files, and the user can open, edit, or
  delete any of them.
