"""DevPeak studio check — 25 checks (secret scan + studio hygiene).

Reads the files given on the command line, or one file path per line
from stdin when no files are given, and blocks when a finding is
severe enough to stop a write. With no files and nothing on stdin,
it checks the files staged for commit instead — so the same script
works as a git pre-commit hook as installed (git runs hooks with
stdin from /dev/null, which would otherwise check nothing and pass
every commit).

Usage:
    python3 core/hooks/studio-check.py [--check] <file...>
    find . -name '*.py' | python3 core/hooks/studio-check.py
    cp core/hooks/studio-check.py .git/hooks/pre-commit  # checks staged files
    cp -r core/hooks/studio_check .git/hooks/studio_check  # the package the shim imports
    python3 core/hooks/studio-check.py --json-hook  # BeforeTool JSON mode
    python3 core/hooks/studio-check.py --qoder-hook  # PreToolUse JSON mode

JSON hook mode (--json-hook): the calling CLI sends one BeforeTool
JSON event on stdin (tool_name, tool_input, cwd) and expects
exactly one JSON object on stdout — {"decision": "deny", "reason":
...} to block the tool, {"decision": "allow"} to let it run — and
exit 0 either way (exit 0 with a JSON decision is the CLI's
preferred path; exit 2 would also block, but the JSON deny keeps
the reason in the agent's view). The hook checks the PROPOSED content, not the on-disk file:
write_file carries the new content, replace carries old_string and
new_string and the hook applies the replacement in memory first, so
a secret in the new text is caught before the write lands. A
malformed event, an unknown tool, or a missing file never blocks:
the hook allows and says so on stderr. Only BLOCK findings deny;
WARN findings never block a write.

Qoder hook mode (--qoder-hook): the same check, for Qoder CLI's
and Kimi Code CLI's PreToolUse event — same JSON shape on stdin
(tool_name, tool_input, cwd), but their tool names (Write / Edit,
not write_file / replace) and their blocking protocol: exit 2
with the reason on stderr blocks the tool, exit 0 allows it, and
stdout stays silent. Write carries the new content, Edit carries
old_string and new_string and the hook applies the replacement in
memory first. Same allow-on-doubt rule as the JSON mode: a
malformed event, an unknown tool, a missing file, or non-string
content never blocks. Only BLOCK findings block; WARN findings
never block a write. Kimi's Write/Edit name the target `path`,
not `file_path` (official tools reference, 2026-12-01) — the
reader accepts both. Edit's shape is docs-only, not live-proved.

BLOCK findings print a BLOCKED line and exit 1. The secret value
itself is never printed. WARN findings print a WARN line and do not
change the exit code. On clean files, prints an OK line (with the
warning count) and exits 0.

Binary files and anything under .git/, node_modules/, dist/ or .next/
is skipped, as are the PeakShield test fixtures under
core/shield/fixtures/ (they are intentionally unsafe examples, tested
separately by scripts/peak_shield.py --test-fixtures).
Standard library only, no third-party imports.

The 25 checks (name — severity):
  Secrets — BLOCK, original MVP behaviour, unchanged:
    1  aws-access-key
    2  github-token
    3  slack-token
    4  private-key
    5  generic-secret-assignment (quoted value)
    6  generic-secret-assignment (unquoted value)
    7  env-secret (.env-style line with a long random-looking value)
  Forbidden patterns in code files — BLOCK:
    8  no-eval — a call to the eval built-in or the Function constructor
    9  no-shell-from-input — a child_process exec / spawn / execSync
       call whose argument is a template or uses + concatenation
    10 no-pipe-to-shell — downloading a script and piping it to a shell
    11 no-rm-rf-root — recursive force-delete of / or $HOME
    12 no-sql-concat — a query string built by concatenating user input
    13 no-innerhtml-unescaped — innerHTML assigned from unescaped input
  Module boundaries in JS/TS files — WARN:
    14 route-imports-repository — a route file importing a repository
       module directly (route = under app/api/ or src/routes/, or a
       file named route.ts and friends)
    15 frontend-imports-server — a frontend component file importing a
       server/database module (repository, db, prisma, sql)
  Missing tests — WARN (product source trees only: src/, app/, lib/,
  packages/, services/ — the studio's own scripts/ and core/hooks/
  are tooling, validated by scripts/run_evals.py instead):
    16 module-missing-test — a .ts/.py module with no sibling test
       file (same directory, same stem, .test. or test_ prefix)
    17 test-empty-or-no-assertions — a test file that is empty or has
       no test/assertion in it
  Oversized files — WARN:
    18 file-over-1000-lines — any file over 1000 lines
    19 function-over-100-lines — a single function over 100 lines
       (product source trees only, same scope as check 16; detected
       crudely: a top-level def / function block runs to the next
       top-level def / function / class, or end of file. Nested
       functions, methods and multi-line signatures are not tracked,
       so a long block is an approximation, not a precise measure.)
  Hand-edited generated file — BLOCK:
    20 hand-edited-generated-file — a file in a generated view
       (the harness view directories) that does not carry the
       canonical sync header, or any file whose first lines carry a
       generated marker that is not the canonical one or one of the
       other known generators below. The canonical header
       ("generated by scripts/sync_harnesses.py") is the proof a
       file is genuinely generated; a file in a generated view
       without it was made or changed by hand. A file carrying
       another known generator's marker is genuinely generated
       only at the paths that generator writes — anywhere else it
       is a generated file in the wrong place, same as before.
  Unpinned dependencies — WARN:
    21 unpinned-dependency — a package.json dependency value of "*"
       or "latest" (the dependency maps are parsed as JSON, the
       file is not regexed blindly)
    22 unpinned-requirement — a requirements.txt line with no == pin
  Missing .env.example entry — WARN:
    23 env-key-missing-from-example — a .env (or .env.*) key with no
       matching key in the .env.example in the same directory
       (skipped when no .env.example exists in that directory)
  Memory etiquette — BLOCK:
    24 memory-file-secret — a file under a memory/ directory that
       contains a secret pattern or an email address (reuses the
       secret scan; a plain email regex covers the address part)
  Golden-run context — WARN:
    25 golden-run-context — a SKILL.md file whose golden run has no
       Context: line (the tokens to load the full skill, and the
       tokens descriptions-first). A skill that does not say what it
       costs is a skill whose cost nobody is watching.
"""

from .cli import main
from .scanners import scan_file, scan_lines
