# Context Engine

The Context Engine is DevPeak's token discipline: load less, keep
what matters, measure everything. A run that loads the whole studio
for a one-line fix pays for context it never uses; a run that pastes
whole files to answer one question runs out of room halfway through
the answer. This guide is the user side of the system. The policy
behind it is in `core/context/POLICY.md`; the pack format is in
`core/context/PACK-FORMAT.md`.

## The three rules

1. **Load less.** Agents load skill descriptions first (roughly
   40–60 tokens each) and full skills only on a match (roughly
   700–2,000 tokens). Files are summarised into context-packs
   instead of pasted whole.
2. **Keep what matters.** Decisions, contracts, and test results
   stay pinned. Exploration output is filed and retrieved on demand
   — kept, not deleted, but not sitting in context while the run
   works.
3. **Measure it.** Every golden run records the context it used, so
   a bloated skill is visible in CI and gets pruned.

## Packs

A pack is one run's working context, as a plain file under
`.devpeak/context/packs/`. Build one with `/context`, or with the
tool directly:

```bash
python3 scripts/peak_context.py pack build \
  --files design/spec.md src/loans/service.ts \
  --pin-text "Decision: deploys go through git pull only" \
  --pin-file design/spec.md \
  --filed search-results.md \
  --left-out node_modules/ \
  --budget 4000 --slug loans
```

The pack has five sections: **Pinned** (decisions, contracts, test
results, each with its source), **Summaries** (one per file: headings
+ first lines + token count), **Filed** (exploration output, with its
path in `filed/`), **Left out** (what was deliberately not included,
and where it lives), and **History** (every prune, with reason and
date).

A pack has a budget (default 4,000 tokens). A pack over budget is
refused at build time, with the biggest items named — drop a file or
a summary, do not raise the budget to fit the pack.

Token counts are an estimate: characters divided by 4, the same rule
everywhere in the studio. The estimate is honest about being an
estimate.

## Pinning

Pin what the run must not lose: decisions (with reasons), contracts
(API shapes and status codes), test results (what passed, what
failed, the numbers). The context-pin skill decides the pin list;
the pack records it under `## Pinned`, with each item's source.

Do not pin exploration output. A run that pins everything has
pinned nothing — the pin list is short on purpose, and a pack with
more pinned items than filed ones is a pack that was not pruned.

## Pruning

Prune on a schedule and before every long run:

```bash
python3 scripts/peak_context.py prune --pack pack-20261201-loans \
  --reason "search is two sessions old"
```

Pruning drops the filed entries from the pack, keeps every pinned
item intact, and records the prune in the pack's History. It never
deletes a filed file — the filed output stays on disk for retrieval.
A prune that removes a pinned item is a bug, not a prune: the tool
checks the pinned list before and after, and refuses a prune that
moved one.

## Retrieval

When a later step needs something the pack filed, fetch that one
item — never the whole filing cabinet:

```bash
python3 scripts/peak_context.py retrieve search.md --pack pack-20261201-loans
```

## Metrics

Every run records one line in `.devpeak/context/metrics/runs.jsonl`
(skill, context used, mode `full` or `packed`, result). The
studio's own per-skill table lives in `scripts/context-metrics.json`,
written by `measure` and checked by the eval harness:

```bash
python3 scripts/peak_context.py measure --out scripts/context-metrics.json
python3 scripts/peak_context.py report --metrics scripts/context-metrics.json
```

The report lists the top context users and flags every skill over
the 2,000-token budget for a full skill load. A skill over budget is
not deleted on the spot — it is listed, and the context-prune skill
owns the fix: split it, or move its long examples into a pack it
retrieves on demand. The one honest exception is `studio-help`: it
lists the whole roster, so its size is the roster itself; it stays
over budget with the reason recorded, and its sections are loaded
through context-retrieve instead of whole.

## Comparing old way vs packed way

```bash
python3 scripts/peak_context.py compare \
  --skills research-first docs-check evidence-pack \
  --files design/spec.md src/loans/service.ts
```

This prints both numbers side by side: the old way (full skills +
whole files pasted) and the new way (descriptions + pack), with the
saving. The result is the same in both cases — the static eval for
those skills passes either way; the context is what changes.

## Commands and skills

- `/context` — pack the context a run needs (context-engineer,
  context-pin, context-pack, context-prune, context-measure).
- `/golden` — run a skill's golden run and record the result,
  including the context used.
- Skills: `context-pack`, `context-prune`, `context-measure`,
  `context-pin`, `context-retrieve`. Agent: `context-engineer`.

## Guardrails

- A pack never holds a secret, a credential, or personal data. The
  hook blocks secrets in context files, and the tool refuses
  secret-like values the same way `peak_memory.py` does.
- A pack is a summary, not a copy: it records where the full file
  lives, so a reader can always go back to the source. A pack that
  disagrees with its source is wrong, and the source wins.
- Packs never leave your machine. They are plain files in your
  project, like memory files, and you can open, edit, or delete any
  of them.
