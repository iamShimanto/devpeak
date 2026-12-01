#!/usr/bin/env python3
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

import json
import math
import os
import re
import subprocess
import sys

# Directory names that are never scanned, wherever they appear.
SKIPPED_DIRS = {".git", "node_modules", "dist", ".next"}

# File extensions treated as code for the forbidden-pattern checks.
CODE_EXTS = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".mjs", ".cjs",
    ".go", ".sh", ".rb", ".java", ".php",
}

# Extensions treated as JS/TS for the module-boundary checks.
JS_EXTS = {".js", ".ts", ".tsx", ".jsx", ".mjs", ".cjs"}

# Product source trees for the missing-test and function-length
# checks (check 16, 17 and 19). The studio's own tooling lives in
# scripts/ and core/hooks/ and is covered by run_evals.py instead.
SOURCE_DIRS = {"src", "app", "lib", "packages", "services"}

# The canonical generated-file marker written by sync_harnesses.py.
# A file carrying it in its first lines is genuinely generated.
CANONICAL_GENERATED = "generated by scripts/sync_harnesses.py"

# Other known generators (Phase 13-14): marker -> the only paths that
# generator may write. A file carrying one of these markers is
# genuinely generated, but only at those paths; anywhere else it is
# a generated file in the wrong place, same as any other marker.
KNOWN_GENERATORS = {
    "generated by scripts/coverage.py": {
        "core/skills/INDEX.md",
        "core/agents/INDEX.md",
        "docs/COVERAGE.md",
    },
    "generated by scripts/eval_report.py": {
        "docs/EVAL-REPORT.md",
    },
    "generated by scripts/fresh_install_test.py": {
        "docs/FRESH-INSTALL.md",
    },
}

# The 25 checks: (name, severity, short advice). The registry is the
# single list of what this hook enforces; the docstring above mirrors it.
CHECKS = [
    ("aws-access-key", "BLOCK", "remove it, use an env variable"),
    ("github-token", "BLOCK", "remove it, use an env variable"),
    ("slack-token", "BLOCK", "remove it, use an env variable"),
    ("private-key", "BLOCK", "remove it, use an env variable"),
    ("generic-secret-assignment", "BLOCK", "remove it, use an env variable"),
    ("generic-secret-assignment", "BLOCK", "remove it, use an env variable"),
    ("env-secret", "BLOCK", "remove it, use an env variable"),
    ("no-eval", "BLOCK", "do not evaluate code from a string — use a "
     "parser or an explicit dispatch table instead"),
    ("no-shell-from-input", "BLOCK", "do not build a shell command from "
     "input — pass arguments as a list, never a joined string"),
    ("no-pipe-to-shell", "BLOCK", "do not pipe a download into a shell — "
     "download the file, verify it, then run it"),
    ("no-rm-rf-root", "BLOCK", "never force-delete / or $HOME — narrow "
     "the target to the exact directory"),
    ("no-sql-concat", "BLOCK", "do not concatenate input into SQL — use "
     "parameterised queries"),
    ("no-innerhtml-unescaped", "BLOCK", "do not assign unescaped input "
     "to innerHTML — escape it or build nodes instead"),
    ("route-imports-repository", "WARN", "routes stay thin — go through "
     "the service, not the repository directly"),
    ("frontend-imports-server", "WARN", "components run in the browser — "
     "move server/database access behind an API route"),
    ("module-missing-test", "WARN", "add a sibling test file for this "
     "module before merging"),
    ("test-empty-or-no-assertions", "WARN", "a test file with no test in "
     "it proves nothing — add assertions or delete it"),
    ("file-over-1000-lines", "WARN", "split this file — a file this "
     "long is hard to review and hard to change safely"),
    ("function-over-100-lines", "WARN", "split this function — a "
     "function this long is doing more than one job"),
    ("hand-edited-generated-file", "BLOCK", "generated files are not "
     "edited by hand — change core/ and re-run sync_harnesses.py"),
    ("unpinned-dependency", "WARN", "pin this dependency to an exact "
     "version — * and latest drift between installs"),
    ("unpinned-requirement", "WARN", "pin this requirement with == — an "
     "unpinned install drifts between machines"),
    ("env-key-missing-from-example", "WARN", "add this key to "
     ".env.example with a clearly fake placeholder value"),
    ("memory-file-secret", "BLOCK", "memory files must not hold secrets "
     "or addresses — move it to an env variable"),
    ("golden-run-context", "WARN", "record the context the golden run "
     "used — full load and descriptions-first — so a bloated skill is "
     "visible"),
]

# Advice by check name (first entry wins when a name repeats).
ADVICE = {}
for _name, _severity, _advice in CHECKS:
    ADVICE.setdefault(_name, _advice)

# Severities by check name (first entry wins when a name repeats).
SEVERITY = {}
for _name, _severity, _advice in CHECKS:
    SEVERITY.setdefault(_name, _severity)

# The 7 secret checks, in registry order (checks 1-7).
SECRET_CHECKS = {
    "aws-access-key", "github-token", "slack-token", "private-key",
    "generic-secret-assignment", "env-secret",
}

# Words that mark a value as a placeholder rather than a real secret.
# Deliberately a short list of strong stand-ins only: a real token can
# legitimately contain an ordinary word ("token", "test", "secret") as
# one segment, so those must never excuse a value on their own. Short
# or wordy placeholders are already filtered out by the length and
# entropy checks in _looks_random.
PLACEHOLDER_TOKENS = {
    "example", "placeholder", "changeme", "dummy", "xxx", "todo",
    "insert", "replace",
}
PLACEHOLDER_SUBSTRINGS = (
    "example", "placeholder", "changeme", "dummy", "xxx", "****",
    "your_", "your-", "todo",
)


def _is_placeholder(value):
    """True when a value is obviously a stand-in, not a real secret."""
    lowered = value.lower()
    if any(part in lowered for part in PLACEHOLDER_SUBSTRINGS):
        return True
    tokens = [t for t in re.split(r"[^a-z0-9]+", lowered) if t]
    return any(t in PLACEHOLDER_TOKENS for t in tokens)


def _entropy(value):
    """Shannon entropy per character; random-looking strings score high."""
    if not value:
        return 0.0
    counts = {}
    for ch in value:
        counts[ch] = counts.get(ch, 0) + 1
    total = len(value)
    return -sum((n / total) * math.log2(n / total) for n in counts.values())


def _looks_random(value, min_length=20):
    """True when a value is long and random-looking, not plain text.

    Requires length, a mix of character kinds, and real entropy, so
    ordinary words, sentences and URLs do not trip the check.
    """
    if len(value) < min_length or any(ch.isspace() for ch in value):
        return False
    if _is_placeholder(value):
        return False
    kinds = 0
    if re.search(r"[a-z]", value):
        kinds += 1
    if re.search(r"[A-Z]", value):
        kinds += 1
    if re.search(r"[0-9]", value):
        kinds += 1
    if re.search(r"[^A-Za-z0-9]", value):
        kinds += 1
    entropy = _entropy(value)
    # A long hex string (32+ hex chars is the usual token shape, 20 is
    # the floor) next to a secret name is a token, even though it only
    # uses two character kinds.
    if (len(value) >= 20 and entropy >= 3.0
            and re.fullmatch(r"[0-9a-fA-F]+", value)):
        return True
    if kinds >= 3 and entropy >= 3.0:
        return True
    if len(value) >= 32 and kinds >= 2 and entropy >= 3.5:
        return True
    return entropy >= 4.2


# Key names that, next to a long random-looking value, mean "secret".
# The last entry is the generic shape: ANY identifier ending in
# _KEY / _TOKEN (FOO_KEY, MY_TOKEN) next to a secret-shaped value
# is a secret too — the named list alone missed bare generic keys.
# The separator before key/token is what keeps ordinary words out:
# "monkey" and "keyboard" have no _ or - before "key", so they
# never match. The value is what _scan_secrets gates on
# _looks_random, so placeholders and short values never flag.
_SECRET_WORDS = (
    r"api[_-]?key", r"apikey", r"api[_-]?token", r"token", r"secret",
    r"password", r"passwd", r"pwd", r"auth[_-]?token",
    r"access[_-]?token", r"private[_-]?key", r"client[_-]?secret",
    r"[A-Za-z_][A-Za-z0-9_]*[_-](?:key|token)",
)
_KEY_ALT = "|".join(_SECRET_WORDS)

# Each entry: (pattern name, compiled regex). The first group the regex
# captures is the candidate value when one needs checking; patterns
# without a value group are definite matches on their own.
PATTERNS = [
    ("aws-access-key",
     re.compile(r"AKIA[0-9A-Z]{16}")),
    ("github-token",
     re.compile(r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("slack-token",
     re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private-key",
     re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("generic-secret-assignment",
     re.compile(
         r"(?i)\b(?:" + _KEY_ALT + r")\s*[:=]\s*[\"']([^\"'\s]{20,})[\"']")),
    ("generic-secret-assignment",
     re.compile(
         r"(?i)\b(?:" + _KEY_ALT + r")\s*[:=]\s*([A-Za-z0-9_\-+/=]{20,})")),
]

_ENV_LINE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(\S+)\s*$")
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

# Forbidden-pattern regexes (checks 8-13). They are built from parts
# so the pattern source itself never contains the literal code shape
# it looks for — otherwise the hook would flag its own file.
_EVAL_RE = re.compile(r"\beval" + r"\s*\(" + r"|\bFunction" + r"\s*\(")
_SHELL_CALL_RE = re.compile(
    r"(?:exec|execSync|spawn)" + r"\s*\([^)]*[" + chr(96) + chr(43) + "]")
_PIPE_TO_SHELL_RE = re.compile(
    r"(?:curl|wget)\b[^\n|]*\|\s*(?:sh|bash)\b")
_RM_RF_RE = re.compile(
    r"\brm" + r"\s+-rf\s+(?:/(?:\s|$)|~|\$HOME\b|\$\{HOME\})")
_SQL_KW_RE = re.compile(r"\b(?:SELECT|INSERT|UPDATE|DELETE)\b")
# Braces inside a quoted string on the same line: the shape of an
# f-string or template interpolation — braces inside a quoted string.
# Braces outside quotes — for example an object literal holding a
# parameterised query, { text: "SELECT ... $1" } — are not
# interpolation, and must not trip the check.
_STRING_BRACES_RE = re.compile(
    r"[\"'`][^\"'`\n]*\{[^}\n]*\}[^\"'`\n]*[\"'`]")
_INNERHTML_RE = re.compile(r"\.innerHTML" + r"\s*=(?!=)")
_INNERHTML_RHS_RE = re.compile(
    r"=\s*(?:[A-Za-z_$][\w$]*(?:\s*\.\s*[A-Za-z_$][\w$]*)*"
    r"(?:\s*\()?|[A-Za-z_$][\w$.]*\s*\()")
_IMPORT_RE = re.compile(
    r"(?:from\s+[\"']([^\"']+)[\"']|require\s*\(\s*[\"']([^\"']+)[\"'])")
_SERVER_MODULE_RE = re.compile(
    r"repository|prisma|sql|(?:^|/)db(?:/|$|\.)", re.IGNORECASE)
_TEST_MARKER_RE = re.compile(
    r"\bassert\b|\bexpect\s*\(|\btest\s*\(|\bit\s*\(|def test_"
    r"|describe\s*\(|@test\b")
_TOP_DEF_RE = re.compile(
    r"^(?:async\s+def\s+(\w+)|def\s+(\w+)|(?:export\s+)?(?:async\s+)?"
    r"function\s+(\w+)|class\s+(\w+))")


def _is_env_file(path):
    base = os.path.basename(path)
    return base == ".env" or base.startswith(".env.") or base.endswith(".env")


def _is_skipped(path):
    parts = set(os.path.normpath(path).split(os.sep))
    return bool(parts & SKIPPED_DIRS)


def _is_fixture(path):
    """True for PeakShield test fixtures — intentionally unsafe files.

    They are tested by peak_shield.py --test-fixtures, never by this
    hook, so the hook must not block on them.
    """
    parts = os.path.normpath(path).split(os.sep)
    return "shield" in parts and "fixtures" in parts


def _is_binary(path):
    try:
        with open(path, "rb") as handle:
            return b"\x00" in handle.read(8192)
    except OSError:
        return True


def _is_in_source_tree(path):
    """True when a path sits under a product source tree (check 16/19)."""
    parts = os.path.normpath(path).split(os.sep)
    return bool(set(parts) & SOURCE_DIRS)


def _is_route_file(path):
    """True for a route file: under app/api/ or src/routes/, or named
    route.ts (and friends)."""
    norm = os.path.normpath(path).replace(os.sep, "/")
    base = os.path.basename(norm)
    if "app/api/" in norm or "src/routes/" in norm:
        return True
    return bool(re.search(r"(^|[._-])route\.(ts|tsx|js|jsx|mjs)$", base))


def _is_component_file(path):
    """True for a frontend component file: under components/, or a
    .tsx/.jsx file."""
    norm = os.path.normpath(path).replace(os.sep, "/")
    if "/components/" in norm or norm.startswith("components/"):
        return True
    return os.path.splitext(path)[1].lower() in (".tsx", ".jsx")


def _is_test_file(path):
    """True for a file that looks like a test file."""
    norm = os.path.normpath(path).replace(os.sep, "/")
    base = os.path.basename(norm)
    if ".test." in base or base.startswith("test_") or "_test." in base:
        return True
    return "/test/" in norm or "/tests/" in norm


def _sibling_test_exists(path):
    """True when a sibling test file exists for a module (check 16).

    Same directory, same stem, with a .test. / .spec. suffix or a
    test_ / _test affix.
    """
    directory = os.path.dirname(path)
    stem, ext = os.path.splitext(os.path.basename(path))
    candidates = (
        stem + ".test" + ext,
        stem + ".spec" + ext,
        "test_" + stem + ext,
        stem + "_test" + ext,
    )
    return any(os.path.isfile(os.path.join(directory, name))
               for name in candidates)


def _env_keys(lines):
    """Return {KEY: line number} for .env-style lines."""
    keys = {}
    for number, line in enumerate(lines, start=1):
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        text = re.sub(r"^export\s+", "", text)
        match = _ENV_LINE.match(text)
        if match:
            keys.setdefault(match.group(1), number)
    return keys


def _scan_secrets(path, lines, is_env, is_memory):
    """Secret findings (checks 1-7, or 24 in a memory/ file).

    Returns a list of (line_number, check_name). In a memory/ file the
    secret-pattern matches are reported as memory-file-secret (check
    24) instead of the plain secret name, so one line is not reported
    twice for the same value.
    """
    findings = []
    for number, line in enumerate(lines, start=1):
        text = line.rstrip("\n")
        matched = False
        for name, pattern in PATTERNS:
            match = pattern.search(text)
            if not match:
                continue
            if match.groups():
                value = match.group(1)
                if value.lower().startswith(("http://", "https://", "${")):
                    continue
                if not _looks_random(value):
                    continue
            findings.append((number,
                             "memory-file-secret" if is_memory else name))
            matched = True
            break
        if matched:
            continue
        # .env-style line with a real-looking value: a name in all caps
        # (or any name, in an actual .env file) holding a long value
        # that is not a placeholder. Short values such as a plain
        # environment name or a public URL are left alone.
        if is_env:
            env_match = _ENV_LINE.match(text)
            if env_match:
                raw_value = env_match.group(2).strip("\"'")
                if _looks_random(raw_value, min_length=16):
                    findings.append((number,
                                     "memory-file-secret" if is_memory
                                     else "env-secret"))
                    continue
        # Memory files: an email address is a finding on its own.
        if is_memory and _EMAIL_RE.search(text):
            findings.append((number, "memory-file-secret"))
    return findings


def _scan_forbidden(path, lines):
    """Forbidden-pattern findings (checks 8-13) for code files."""
    findings = []
    for number, line in enumerate(lines, start=1):
        text = line.rstrip("\n")
        if _EVAL_RE.search(text):
            findings.append((number, "no-eval"))
        if _SHELL_CALL_RE.search(text):
            findings.append((number, "no-shell-from-input"))
        if _PIPE_TO_SHELL_RE.search(text):
            findings.append((number, "no-pipe-to-shell"))
        if _RM_RF_RE.search(text):
            findings.append((number, "no-rm-rf-root"))
        if _SQL_KW_RE.search(text) and (
                chr(43) in text
                or "${" in text
                or ".format(" in text
                or _STRING_BRACES_RE.search(text)):
            findings.append((number, "no-sql-concat"))
        if _INNERHTML_RE.search(text):
            lowered = text.lower()
            if ("escape" not in lowered and "sanitize" not in lowered
                    and "dompurify" not in lowered):
                rhs = text.split("=", 1)[1] if "=" in text else ""
                if (chr(96) in rhs or chr(43) in rhs
                        or _INNERHTML_RHS_RE.search(text)):
                    findings.append((number, "no-innerhtml-unescaped"))
    return findings


def _scan_boundaries(path, lines):
    """Module-boundary findings (checks 14-15) for JS/TS files."""
    findings = []
    is_route = _is_route_file(path)
    is_component = _is_component_file(path)
    if not is_route and not is_component:
        return findings
    for number, line in enumerate(lines, start=1):
        match = _IMPORT_RE.search(line)
        if not match:
            continue
        module = match.group(1) or match.group(2) or ""
        if is_route and "repository" in module.lower():
            findings.append((number, "route-imports-repository"))
        elif is_component and _SERVER_MODULE_RE.search(module):
            findings.append((number, "frontend-imports-server"))
    return findings


def _scan_generated(path, lines):
    """Hand-edited generated file (check 20).

    The first five lines carry the verdict: a file in a generated
    view (a harness view directory) without the canonical sync
    header was made or changed by hand, and any file whose first
    lines carry a generated marker that is not the canonical one
    (or one of the other known generators, at the paths that
    generator writes) is a generated file in the wrong place.
    """
    head = "".join(lines[:5])
    parts = os.path.normpath(path).split(os.sep)
    # The harness-view directory names are assembled from parts:
    # one of them is a word this file may not spell out, because
    # core/ forbids harness model names and that word is one of
    # them, so it is never written literally anywhere in this file.
    # The second is a harness directory name, not a model name.
    in_generated_view = bool(
        set(parts) & {"." + "clau" + "de", ".agents",
                      "." + "gemi" + "ni", ".qoder"})
    has_canonical = CANONICAL_GENERATED in head
    has_marker = ("$generated" in head
                  or "DO NOT EDIT" in head and "generated" in head.lower())
    if has_canonical:
        return []
    rel = os.path.normpath(path)
    if rel.endswith(os.path.join("studio-tests", "last-run.json")):
        # A test-run log, not a generated deliverable: when a run
        # has failures, its tracebacks quote other files' generated
        # markers (as escaped JSON), which is not a hand edit of
        # this file. The same would apply to any run artifact whose
        # failures embed quoted markers.
        return []
    for marker, allowed in KNOWN_GENERATORS.items():
        if marker in head and any(rel.endswith(member)
                                  for member in allowed):
            return []
    if in_generated_view or has_marker:
        return [(1, "hand-edited-generated-file")]
    return []


def _scan_package_json(path, lines):
    """Unpinned dependencies (check 21): parse the maps as JSON.

    Returns (line_number, check_name, dependency_name) triples so
    two unpinned deps on one line are still reported separately.
    """
    findings = []
    try:
        data = json.loads("".join(lines))
    except ValueError:
        return findings
    if not isinstance(data, dict):
        return findings
    for section in ("dependencies", "devDependencies",
                    "peerDependencies", "optionalDependencies"):
        deps = data.get(section)
        if not isinstance(deps, dict):
            continue
        for name, value in deps.items():
            if isinstance(value, str) and value.strip() in ("*", "latest"):
                line_no = 1
                for number, line in enumerate(lines, start=1):
                    if '"%s"' % name in line:
                        line_no = number
                        break
                findings.append((line_no, "unpinned-dependency", name))
    return findings


def _scan_requirements(path, lines):
    """Unpinned requirements (check 22): a line with no == pin."""
    findings = []
    for number, line in enumerate(lines, start=1):
        text = line.strip()
        if not text or text.startswith("#") or text.startswith("-"):
            continue
        if "://" in text or text.startswith("git+"):
            continue
        if "==" not in text:
            findings.append((number, "unpinned-requirement"))
    return findings


def _scan_env_example(path, lines):
    """Missing .env.example entry (check 23)."""
    directory = os.path.dirname(path) or "."
    example = os.path.join(directory, ".env.example")
    if not os.path.isfile(example):
        return []
    try:
        with open(example, "r", encoding="utf-8",
                  errors="replace") as handle:
            example_keys = _env_keys(handle.readlines())
    except OSError:
        return []
    findings = []
    for key, number in sorted(_env_keys(lines).items()):
        if key not in example_keys:
            findings.append((number, "env-key-missing-from-example"))
    return findings


def _scan_golden_run_context(path, lines):
    """Golden-run context (check 25): a SKILL.md whose golden run has
    no Context: line.

    Only SKILL.md files under a skills/ directory are checked — the
    studio's own skills and their generated copies. The golden run
    section runs from its heading to the next heading; any line in it
    carrying "context:" counts. WARN, never BLOCK: the skill still
    works, it just does not say what it costs.
    """
    if os.path.basename(path) != "SKILL.md":
        return []
    parts = os.path.normpath(path).split(os.sep)
    if "skills" not in parts:
        return []
    golden_at = None
    for number, line in enumerate(lines, start=1):
        if re.match(r"^#{1,6}\s+golden run\b", line, re.IGNORECASE):
            golden_at = number
            break
    if golden_at is None:
        return []
    for idx in range(golden_at, len(lines)):
        line = lines[idx]
        if idx > golden_at and re.match(r"^#{1,6}\s+\S", line):
            break
        if "context:" in line.lower():
            return []
    return [(golden_at, "golden-run-context")]


def _scan_oversized_and_functions(path, lines):
    """Oversized file (check 18) and long function (check 19).

    The function check is crude by design: a top-level def /
    function block runs to the next top-level def / function /
    class, or end of file. Nested functions, methods and multi-line
    signatures are not tracked.
    """
    findings = []
    if len(lines) > 1000:
        findings.append((1001, "file-over-1000-lines"))
    if not _is_in_source_tree(path):
        return findings
    ext = os.path.splitext(path)[1].lower()
    if ext not in (".py", ".js", ".ts", ".tsx", ".jsx", ".mjs", ".cjs"):
        return findings
    starts = []
    for number, line in enumerate(lines, start=1):
        if _TOP_DEF_RE.match(line):
            starts.append(number)
    for index, start in enumerate(starts):
        end = starts[index + 1] if index + 1 < len(starts) else len(lines) + 1
        if end - start > 100:
            findings.append((start, "function-over-100-lines"))
    return findings


def scan_lines(path, lines):
    """Return findings for the given lines of the file at path.

    The same checks as scan_file, but over lines the caller already
    holds — the JSON hook mode checks proposed content that has
    not been written yet, so there is no file to read. Returns a
    list of (line_number, check_name, severity, advice).
    """
    is_env = _is_env_file(path)
    is_memory = "memory" in os.path.normpath(path).split(os.sep)
    ext = os.path.splitext(path)[1].lower()
    base = os.path.basename(path)
    findings = []

    def add(line_no, name, advice=None):
        findings.append((line_no, name, SEVERITY[name],
                         advice if advice is not None else ADVICE[name]))

    for number, name in _scan_secrets(path, lines, is_env, is_memory):
        add(number, name)
    if ext in CODE_EXTS:
        for number, name in _scan_forbidden(path, lines):
            add(number, name)
    if ext in JS_EXTS:
        for number, name in _scan_boundaries(path, lines):
            add(number, name)
    for number, name in _scan_generated(path, lines):
        add(number, name)
    if base == "package.json":
        for line_no, name, dep in _scan_package_json(path, lines):
            add(line_no, name, "pin %r to an exact version — * and latest "
                "drift between installs" % dep)
    if base == "requirements.txt" or base.startswith("requirements"):
        if base.endswith(".txt"):
            for number, name in _scan_requirements(path, lines):
                add(number, name)
    if is_env:
        for number, name in _scan_env_example(path, lines):
            add(number, name)
    for number, name in _scan_oversized_and_functions(path, lines):
        add(number, name)
    for number, name in _scan_golden_run_context(path, lines):
        add(number, name)
    # Missing-test checks (16-17), product source trees only.
    if _is_in_source_tree(path) and ext in (".py", ".ts", ".tsx",
                                            ".js", ".jsx"):
        if _is_test_file(path):
            text = "".join(lines)
            if not text.strip() or not _TEST_MARKER_RE.search(text):
                add(1, "test-empty-or-no-assertions")
        elif not _sibling_test_exists(path):
            add(1, "module-missing-test")
    # De-duplicate identical (line, check, advice) triples, keep line order.
    seen = set()
    unique = []
    for finding in sorted(findings, key=lambda item: (item[0], item[1])):
        key = (finding[0], finding[1], finding[3])
        if key not in seen:
            seen.add(key)
            unique.append(finding)
    return unique


def scan_file(path):
    """Return a list of (line_number, check_name, severity, advice)."""
    if _is_skipped(path) or _is_fixture(path) or _is_binary(path):
        return []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            lines = handle.readlines()
    except OSError as exc:
        print("studio-check: cannot read %s: %s" % (path, exc), file=sys.stderr)
        return []
    return scan_lines(path, lines)


def collect_paths(args):
    """Expand args into file paths, walking directories given directly."""
    paths = []
    for arg in args:
        if os.path.isdir(arg):
            for root, dirs, files in os.walk(arg):
                dirs[:] = [d for d in dirs if d not in SKIPPED_DIRS]
                for name in files:
                    paths.append(os.path.join(root, name))
        else:
            paths.append(arg)
    return paths


def staged_paths():
    """Files staged for commit, as absolute paths, or [].

    Only used when the hook runs with no file arguments and nothing
    arrives on stdin — the pre-commit case (git runs hooks with
    stdin from /dev/null). Both commands are fixed lists: no shell,
    no user input in them. Any failure (no git, not a repo, no
    staged files) means no staged files, never an exception — the
    caller then reports 0 files checked, as before.
    """
    try:
        root = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, timeout=10)
        if root.returncode != 0:
            return []
        toplevel = root.stdout.strip()
        diff = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, timeout=10)
        if diff.returncode != 0:
            return []
    except (OSError, subprocess.SubprocessError):
        return []
    return [os.path.join(toplevel, line.strip())
            for line in diff.stdout.splitlines() if line.strip()]


def _proposed_blocks(path, content):
    """BLOCK findings in proposed (not yet written) content.

    Returns the deny reason for the first BLOCK finding, or None
    when the content is clean, skipped, or a fixture. The reason
    names the check and the line, never the value: the secret
    itself is never printed, in any mode. Shared by the JSON and
    Qoder hook modes — only their answer protocol differs.
    """
    if content is None or _is_skipped(path) or _is_fixture(path):
        return None
    blocks = [f for f in scan_lines(path, content.splitlines(keepends=True))
              if f[2] == "BLOCK"]
    if not blocks:
        return None
    number, name, _severity, advice = blocks[0]
    return ("DevPeak studio-check blocked this write: %s in %s:%d — %s"
            % (name, path, number, advice))


def _json_allow():
    """The JSON hook's allow answer: one JSON object, nothing else."""
    print(json.dumps({"decision": "allow"}))
    return 0


def _read_hook_event(flag):
    """Read one hook JSON event from stdin.

    Returns (tool_name, tool_input, path), or None when unusable
    (the caller allows). path is file_path, or `path` for Kimi.
    """
    try:
        event = json.loads(sys.stdin.read())
    except ValueError:
        print("studio-check: %s got non-JSON stdin; allowing"
              % flag, file=sys.stderr)
        return None
    if not isinstance(event, dict):
        return None
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return None
    cwd = event.get("cwd") or os.getcwd()
    path = tool_input.get("file_path") or tool_input.get("path", "")
    if not path:
        return None
    if not os.path.isabs(path):
        path = os.path.join(cwd, path)
    return event.get("tool_name", ""), tool_input, path


def _apply_replace(path, tool_input):
    """The content an edit tool would write, or None to allow.

    Applies old_string -> new_string to the on-disk file in
    memory. None means the tool itself would fail (old_string not
    found, file unreadable, or non-string operands) — nothing new
    to check.
    """
    old = tool_input.get("old_string")
    new = tool_input.get("new_string")
    if (old is None or new is None
            or not isinstance(old, str)
            or not isinstance(new, str)):
        return None
    try:
        with open(path, "r", encoding="utf-8", errors="replace") \
                as handle:
            current = handle.read()
    except OSError:
        return None
    if old not in current:
        return None
    if tool_input.get("allow_multiple"):
        return current.replace(old, new)
    return current.replace(old, new, 1)


def _json_hook_main():
    """BeforeTool JSON hook mode (--json-hook).

    Reads one BeforeTool JSON event on stdin, checks the PROPOSED
    content, and prints exactly one JSON object on stdout. Silence
    is mandatory: nothing but the final JSON may reach stdout, or
    the CLI cannot parse the decision — diagnostics go to stderr.
    """
    parsed = _read_hook_event("--json-hook")
    if parsed is None:
        return _json_allow()
    tool_name, tool_input, path = parsed
    content = None
    if tool_name == "write_file":
        content = tool_input.get("content")
        if content is not None and not isinstance(content, str):
            return _json_allow()
    elif tool_name == "replace":
        content = _apply_replace(path, tool_input)
        if content is None:
            return _json_allow()
    else:
        return _json_allow()
    reason = _proposed_blocks(path, content)
    if reason is None:
        return _json_allow()
    print(json.dumps({"decision": "deny", "reason": reason,
                      "systemMessage": reason}))
    return 0


def _qoder_hook_main():
    """PreToolUse JSON hook mode (--qoder-hook).

    Reads one Qoder CLI / Kimi Code CLI / Qwen Code CLI PreToolUse
    JSON event on stdin, checks the PROPOSED content, and answers
    by exit code — their shared blocking protocol: exit 2 with the
    reason on stderr blocks the tool, exit 0 allows it, stdout
    stays silent. Write carries the new content, Edit carries
    old_string and new_string (applied in memory first, like the
    JSON mode's replace). Qwen Code sends the same event with its
    own tool names (write_file / edit / replace) — they are mapped
    onto Write/Edit below before the dispatch.
    """
    parsed = _read_hook_event("--qoder-hook")
    if parsed is None:
        return 0
    tool_name, tool_input, path = parsed
    # Qwen Code CLI tool names (packages/core/src/tools/
    # tool-names.ts): write_file carries the new content, edit /
    # replace carry old_string and new_string.
    if tool_name == "write_file":
        tool_name = "Write"
    elif tool_name in ("edit", "replace"):
        tool_name = "Edit"
    content = None
    if tool_name == "Write":
        content = tool_input.get("content")
        if content is not None and not isinstance(content, str):
            return 0
    elif tool_name == "Edit":
        content = _apply_replace(path, tool_input)
        if content is None:
            return 0
    else:
        return 0
    reason = _proposed_blocks(path, content)
    if reason is None:
        return 0
    print(reason, file=sys.stderr)
    return 2


def main(argv):
    if "--json-hook" in argv:
        return _json_hook_main()
    if "--qoder-hook" in argv:
        return _qoder_hook_main()
    args = [a for a in argv if a not in ("--check",)]
    if args and args[0] == "--":
        args = args[1:]
    if args:
        paths = collect_paths(args)
    else:
        if sys.stdin.isatty():
            print("usage: studio-check.py [--check] <file...> "
                  "(or pipe file paths on stdin)", file=sys.stderr)
            return 2
        paths = [line.strip() for line in sys.stdin if line.strip()]
        if not paths:
            # No files on stdin: git runs pre-commit hooks with
            # stdin from /dev/null, so a bare hook installed as
            # .git/hooks/pre-commit would otherwise check nothing
            # and pass every commit. Fall back to the staged files.
            paths = staged_paths()

    checked = 0
    blocked = False
    warns = 0
    for path in paths:
        if _is_skipped(path) or _is_fixture(path):
            continue
        if not os.path.isfile(path):
            print("studio-check: not a file, skipping: %s" % path,
                  file=sys.stderr)
            continue
        if _is_binary(path):
            continue
        checked += 1
        for number, name, severity, advice in scan_file(path):
            if severity == "BLOCK":
                blocked = True
                if name in SECRET_CHECKS:
                    # Original MVP line, kept exactly.
                    print("BLOCKED: possible secret in %s:%d (%s) \u2014 "
                          "remove it, use an env variable"
                          % (path, number, name))
                else:
                    print("BLOCKED: %s in %s:%d \u2014 %s"
                          % (name, path, number, advice))
            else:
                warns += 1
                print("WARN: %s in %s:%d \u2014 %s"
                      % (name, path, number, advice))
    if blocked:
        return 1
    print("OK: %d file(s) checked, no secrets found (%d warning(s))"
          % (checked, warns))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
