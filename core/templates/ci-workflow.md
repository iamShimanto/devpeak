<!--
When to use: for a project's pipeline — copy it into the workflow file, fill in the project's commands, and prove a red step blocks the merge.
When not to use: for a pipeline with steps nobody can run locally; every step here must have the same command on a developer's machine.
-->

# CI workflow — <project>

```yaml
name: validate

on:
  push:
  pull_request:

# Least privilege: the jobs read the code and nothing else.
# Never grant write-all, and never grant contents write, to a job.
permissions:
  contents: read

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up runtime
        uses: actions/setup-node@v4
        with:
          node-version: "<version>"
          cache: npm

      - name: Install
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Typecheck
        run: npm run typecheck

      - name: Test
        run: npm test

      - name: Build
        run: npm run build

      # The studio checks: a change that breaks the studio's own
      # rules must not merge. Add the checks the project uses.
      - name: Studio checks
        run: python3 scripts/validate_core.py
```

## Required steps

Every step above is required: a red step blocks the merge, and no step
is optional in practice. The merge is allowed only when all of them are
green for the exact change being merged.

## Record

- **Pipeline file:** <path, e.g. .github/workflows/validate.yml>
- **Trigger events:** push, pull request
- **Red-run proof:** <date, scratch branch that went red and stayed blocked>

