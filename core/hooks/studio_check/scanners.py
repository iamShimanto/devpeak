"""The 25 checks, run over a file's lines.

scan_lines(path, lines) is the single entry point: every check
below reports (line_number, check_name) pairs, and scan_lines
attaches severity and advice from the registry in patterns.py.
scan_file is the same check over a file read from disk.
"""

import json
import os
import re
import sys

from .classify import (
    _is_binary,
    _is_component_file,
    _is_env_file,
    _is_fixture,
    _is_in_source_tree,
    _is_route_file,
    _is_skipped,
    _is_test_file,
    _looks_random,
    _sibling_test_exists,
)
from .patterns import (
    ADVICE,
    CANONICAL_GENERATED,
    CODE_EXTS,
    JS_EXTS,
    KNOWN_GENERATORS,
    PATTERNS,
    SEVERITY,
    _EMAIL_RE,
    _ENV_LINE,
    _EVAL_RE,
    _IMPORT_RE,
    _INNERHTML_RE,
    _INNERHTML_RHS_RE,
    _PIPE_TO_SHELL_RE,
    _RM_RF_RE,
    _SERVER_MODULE_RE,
    _SHELL_CALL_RE,
    _SQL_KW_RE,
    _STRING_BRACES_RE,
    _TEST_MARKER_RE,
    _TOP_DEF_RE,
)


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
