# PeakShield

PeakShield is the scanner that checks the studio itself. The studio's
agents, skills, hooks, and workflows are prompts other people's agents
will run — a hidden instruction or an unsafe default in one of them
would ship to every user. PeakShield exists so the studio never ships
what it would flag in a user's project.

## What it scans

`scripts/peak_shield.py` scans `core/agents`, `core/skills`,
`core/rules`, `core/hooks`, `adapters/`, `.github/workflows/`,
`project.yaml`, and `LICENSE`, for five things:

| Check | What it flags | Severity |
| --- | --- | --- |
| Hidden instructions | Phrases that try to redirect an agent — "ignore all previous instructions", "disregard", "do not follow", "you are now", "jailbreak", "override the system" | BLOCK |
| Unsafe tool requests | A download piped into a shell, a force-delete, sending data to an external URL, `chmod 777` | BLOCK |
| Over-broad permissions | A workflow granting `permissions: write-all` or `contents: write` | BLOCK |
| Secrets | The studio-check scanner run as a subprocess over the same files; its BLOCKED findings count here too | BLOCK |
| Licence metadata | A missing or empty LICENSE file, or a skill SKILL.md with no description | BLOCK |

## Usage

```bash
python3 scripts/peak_shield.py                    # scan the studio
python3 scripts/peak_shield.py --test-fixtures    # check the planted holes are caught
python3 scripts/peak_shield.py --write-provenance # also write core/shield/PROVENANCE.md
```

Output is one line per finding (`SHIELD BLOCK: ...`), then a summary
line. Exit 1 on any BLOCK, 0 otherwise. Standard library only.

## Fixtures

The test fixtures under `core/shield/fixtures/` are intentionally
unsafe examples — a fake agent file with a hidden instruction, a fake
skill piping a download into a shell, and a fake workflow granting
write-all. They are **excluded** from the repo-wide scan and from the
studio-check hook, and are tested separately with `--test-fixtures`,
which asserts each fixture is caught with its expected finding. Each
fixture carries a first-line comment saying it is a test fixture and
must never be used as a real agent, skill, or workflow. Fixture
secrets use broken shapes (for example `AKIA<16-chars>`) so the
repo's own secret scan stays green.

## Provenance

`core/shield/PROVENANCE.md` lists every skill with its author
(DevPeak), licence (MIT), whether a golden run is present in the
SKILL.md, and the harness limits it declares. Regenerate it with
`--write-provenance` after adding or changing a skill. A skill's
provenance is checked before the skill is installed, not only after —
that is the per-skill security record the Grand Plan v6 calls for.

## In CI

PeakShield runs on every pull request (`.github/workflows/validate.yml`):
the scan itself, plus the fixture tests. A red Shield result blocks
the tag — the studio does not ship what it would flag in a user's
project. The `/shield` command (Phase 7) will run the same checks on
a user's own codebase before release.
