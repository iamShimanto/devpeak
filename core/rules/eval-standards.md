# Eval standards

A skill is a claim: "this does the job well." An eval is the proof. Every skill earns its place by passing a golden run, and keeps it by passing again.

## Every skill needs a golden run

- Every skill ships with at least one golden run: a fixed input, the expected output, and the criteria the output is judged against. The golden run lives with the skill and runs in CI.
- Why: without a fixed example of good output, nobody can tell whether a change to the skill made it better or quietly made it worse.
- The golden run uses realistic input, not a toy case. If the skill only passes on a three-word prompt, it has not been tested.

## Cost is recorded

- Every eval run records what it cost: time taken and tokens used. The cost is written down with the result, not guessed afterwards.
- Why: a skill that works but costs ten times what it should is a different decision from a skill that works cheaply. Cost is part of quality.
- If a skill's cost jumps sharply after a change, that change is reviewed before it merges, the same as a failing test would be.

## Context is recorded

- Every golden run records the context it used: the tokens to load
  the full skill and the tokens descriptions-first, in the skill's
  golden run as a `Context:` line, and in
  `scripts/context-metrics.json` as the live measurement. The
  estimate is characters divided by 4, the same rule everywhere.
- Why: a skill that works but loads 7,000 tokens to do it is a
  different decision from a skill that loads 1,200. Context is part
  of quality, and what is not measured grows quietly.
- A full skill loads for at most 2,000 tokens. Since Phase 13 the
  budget is a gate, not a report: a skill over budget FAILS the
  eval run, unless it is listed in
  `scripts/context-budget-exceptions.json` with its reason and its
  measured token count — and an exception for a skill that is no
  longer over budget, or whose recorded tokens no longer match the
  measurement, fails too. The budget is not raised to fit the
  bloat; an over-budget skill is pruned — split, or its long
  examples moved into a pack it retrieves on demand. The one honest
  exception is `studio-help`: it lists the whole roster, so its
  size is the roster itself; it stays over budget with the reason
  recorded, and its sections are loaded through context-retrieve
  instead of whole.
- The hook warns when a skill's golden run has no `Context:` line.
  A skill that does not say what it costs is a skill whose cost
  nobody is watching.

## Losing an eval twice

- A skill that loses its eval twice — fails its golden run on two separate runs after a fair fix attempt — is deleted or rewritten from scratch. It is not patched a third time.
- Why: a skill that keeps failing after two honest attempts is telling you the approach is wrong. Patching it again spends more effort to keep a bad design alive.
- Eval losses are published, not hidden. The loss, the input, and the wrong output go into the skill's notes so the next person does not repeat the same mistake. A deletion or rewrite is recorded in `core/shield/REMOVAL-LOG.md` with the two losing evals and the reason.
- Why: a hidden failure gets repeated. A published one is a lesson the whole project can learn from once.
