# Studio tests

The suite that counts. Every check in here proves something real
about the studio as it stands — one check per item, each assertion
in exactly one file, no trivial duplicates, no double-counting
within the suite. (Overlap with `run_evals.py` and
`validate_core.py` is expected: different tools, same invariants.)

## How to run

```bash
python3 studio-tests/run_tests.py
```

Exit 0 when every check passes, 1 otherwise. Runs in ~45 seconds.
Standard library only. The runner counts every subTest as one check
and writes `studio-tests/last-run.json` (total, passed, failed,
per-file counts, git head, timestamp) — the input the published
eval report reads for the test-suite row. Pinned counts in the test
files fail loudly when the roster grows, so a count change is
always deliberate.

## What each file checks

| File | Checks | What it proves |
| --- | --- | --- |
| `test_core.py` | 268 | Every agent (frontmatter + Role/Inputs/Outputs/Handoff), every command (frontmatter + chain resolves), every rule (non-empty, titled) |
| `test_golden.py` | 316 | Every skill's golden run carries all five markers — Input, Expected output, Pass criteria, Cost, Context |
| `test_consistency.py` | 133 | AGENTS.md lists every agent; no phase/step names in file names; no harness model names in core/; README and COVERAGE.md state the true counts; the generated indexes list everything |
| `test_sync.py` | 3488 | Sync is idempotent; every generated view file matches core/; adapters resolve every tier; plugin lists match disk; clean-checkout simulation (the copied sync script runs against a copied tree) |
| `test_hooks.py` | 199 | Every hook check (1–25): a planted file trips it, a clean file does not — the planted triggers are built from fragments so the test file itself never matches; plus the staged-files fallback (staged secret blocks, staged clean passes, nothing staged passes) and the per-harness hook translators |
| `test_shield.py` | 25 | Every Shield fixture flagged with its expected finding (mcp-unsafe.json is a WARN, not a BLOCK); clean fixtures pass; a runtime-generated secret is blocked; self-scan clean |
| `test_memory.py` | 11 | Peak Memory flows in a fresh temp dir — init, session, fact, propose, approve, reject, prune, list, search, self-test (pending instincts are never searchable) |
| `test_context.py` | 323 | The budget gate per skill (316) + pack/prune/retrieve/record/report flows |
| `test_commands.py` | 111 | Every command in the generated index and the quick reference |
| `test_fresh_install.py` | 32 | The fresh-install record exists and passed; every gate step in the fresh clone exited 0; every harness install inside the 5-minute budget; the published doc matches a fresh render; the `--skip-fresh-install-check` flag works (excluded from the clone's gate run via `DEVPEAK_SKIP_FRESH_INSTALL_TESTS=1` — see that file's docstring) |

**Total: 4,906 checks, 0 fail.**

## How the counts grow

When a skill, agent, rule, command, or template is added, the
per-file counts in the tests move with it — the tests read the
roster from `core/` and `scripts/validate_data.py`, and the pinned
totals in `test_consistency.py` are updated in the same change.
A count that moves without a deliberate update fails the suite,
which is the point: the suite is the place where a silent drift
becomes a loud failure.
