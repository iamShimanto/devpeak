# Session 2026-12-01 — Deploy fix

## Goal

Fix the deploy so the live site serves the new build. Reached: yes.

## Decisions

- Deploys go through git pull on the server only (reason: a hand copy
  landed files in the wrong directory and the old build kept serving).
- No file is ever copied to the server by hand again.

## Files changed

- `scripts/deploy.sh` — pull-only deploy, hand copy removed.

## Tests

- Deploy run twice from a clean checkout: both served the new build.
- Hook check on the repo: 0 warnings.

## Open risks

- None open. The old hand-copy path is gone from the script.

## Lessons

- A deploy that cannot be read from the server's history cannot be
  trusted. (Proposed as instinct `inst-20261201-001`.)
