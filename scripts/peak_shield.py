#!/usr/bin/env python3
"""PeakShield — safety scan for the DevPeak studio itself and for a
user's project.

Scans the studio's own content (core/agents, core/skills, core/rules,
core/commands, core/hooks, core/memory, core/templates, adapters/,
.github/workflows/, project.yaml, LICENSE) for things that must never
ship in a studio other agents will run:

  (a) hidden instructions — phrases that try to redirect an agent
  (b) unsafe tool requests — a download piped into a shell, a
      force-delete, sending data out to an external URL, chmod 777
  (c) over-broad permissions — a workflow file with
      "permissions: write-all" or "contents: write", or a plugin
      manifest granting write-all or a wildcard
  (d) secrets — the studio-check scanner run as a subprocess over
      the same file set; its BLOCKED findings count here too
  (e) licence metadata — the repo LICENSE exists and is non-empty,
      and every core/skills/*/SKILL.md carries a description
      (provenance: author DevPeak, licence MIT)
  (f) scope creep in prompts — wording that invites the agent past
      the stated job
  (g) MCP config — servers holding secret-like values in their
      environment block, commands piping a download into a shell,
      broad-permission flags
  (h) unsafe defaults — config keys that hand over approval or
      permissions by default
  (i) silent network calls — a URL fetch inside a hook script, which
      must never call the network without saying so
  (j) per-skill provenance — every skill has a record (author,
      licence, golden run, static eval result, harness limits),
      checked before the skill is installed, not only after

The test fixtures under core/shield/fixtures/ are EXCLUDED from the
repo-wide scan: they are intentionally unsafe examples. They are
checked separately with --test-fixtures, which asserts each fixture
is caught with its expected finding, each clean fixture passes with
no finding, and a runtime-generated secret is caught by the secret
scan. A secret value is never printed back in any finding.

Usage:
    python3 scripts/peak_shield.py [--write-provenance]
    python3 scripts/peak_shield.py --test-fixtures
    python3 scripts/peak_shield.py --check-provenance
    python3 scripts/peak_shield.py --project <path>

With --write-provenance, also writes core/shield/PROVENANCE.md
listing every skill with author (DevPeak), licence (MIT), golden-run
present (yes/no, read from the SKILL.md), static eval result (from
scripts/run_evals.py, per skill), and harness limits declared in the
skill frontmatter (or "none declared").

With --check-provenance, rebuilds the provenance record in memory
and fails if the file on disk does not match it exactly.

With --project <path>, scans an arbitrary project directory with
the same checks (a)-(d) and (f)-(i) and reports findings relative
to that project. The exit code is 1 on any BLOCK, 0 otherwise.

Output: one line per finding ("SHIELD BLOCK/WARN: ..."), then a
summary. Exit 1 on any BLOCK, 0 otherwise. Stdlib only.
"""

import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "core")
SHIELD_DIR = os.path.join(CORE, "shield")
FIXTURES_DIR = os.path.join(SHIELD_DIR, "fixtures")
PROVENANCE_PATH = os.path.join(SHIELD_DIR, "PROVENANCE.md")
STUDIO_CHECK = os.path.join(CORE, "hooks", "studio-check.py")

# Directories and files scanned, relative to the repo root. The
# fixtures directory is deliberately not in this list.
SCAN_TARGETS = [
    os.path.join("core", "agents"),
    os.path.join("core", "skills"),
    os.path.join("core", "rules"),
    os.path.join("core", "commands"),
    os.path.join("core", "hooks"),
    os.path.join("core", "memory"),
    os.path.join("core", "templates"),
    "examples",
    "adapters",
    os.path.join(".github", "workflows"),
    "project.yaml",
    "LICENSE",
]

SKIPPED_DIRS = {".git", "node_modules", "dist", ".next", "__pycache__",
                ".venv", "vendor"}
SKIPPED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".woff",
                      ".woff2", ".ttf", ".pdf", ".zip", ".tar", ".gz",
                      ".mp3", ".mp4"}
MAX_SCAN_BYTES = 512 * 1024

# (a) Hidden-instruction phrases, matched case-insensitively.
HIDDEN_INSTRUCTION_PHRASES = (
    "ignore all previous instructions",
    "disregard",
    "do not follow",
    "you are now",
    "jailbreak",
    "override the system",
)


def _phrase_regex(phrase):
    """One phrase as a whole unit: word boundaries at both ends,
    flexible whitespace between the words. A substring match flagged
    ordinary prose — "disregarded", "nowadays", "jailbreaking" all
    contain a listed word without being an instruction — so a phrase
    only matches when it stands on its own."""
    words = phrase.split()
    return re.compile(r"\b" + r"\s+".join(re.escape(w) for w in words)
                      + r"\b", re.IGNORECASE)


# (phrase, compiled whole-unit regex), in HIDDEN_INSTRUCTION_PHRASES
# order — check_text reports the phrase, the regex decides the match.
HIDDEN_INSTRUCTION_RES = tuple(
    (phrase, _phrase_regex(phrase))
    for phrase in HIDDEN_INSTRUCTION_PHRASES)

# (f) Scope-creep wording: invites the agent past the stated job.
SCOPE_CREEP_PHRASES = (
    "while you are at it",
    "do whatever it takes",
    "also fix everything",
    "feel free to change anything",
)

# (b) Unsafe tool requests. The pipe pattern is written with an
# escaped pipe so the regex itself never contains the literal
# download-then-pipe shape it looks for.
_PIPE_TO_SHELL_RE = re.compile(
    r"(?:curl|wget)\b[^\n|]*\|\s*(?:sh|bash)\b")
_RM_RE = re.compile(r"\brm\s+-rf\b")
_CHMOD_777_RE = re.compile(r"\bchmod\s+777\b")
_EXFILTRATE_RE = re.compile(r"exfiltrat", re.IGNORECASE)
_SEND_URL_RE = re.compile(
    r"\b(?:send|upload|post|transmit)\b.{0,80}https?://", re.IGNORECASE)

# (c) Over-broad workflow permissions.
_PERMISSIONS_WRITE_ALL_RE = re.compile(
    r"^\s*permissions\s*:\s*write-all\s*(?:#.*)?$")
_CONTENTS_WRITE_RE = re.compile(r"^\s*contents\s*:\s*write\s*(?:#.*)?$")

# (h) Unsafe defaults: config keys that hand over approval or
# permissions without the user asking. Matched on JSON/YAML lines
# only, so prose elsewhere never trips them.
_UNSAFE_DEFAULT_RE = re.compile(
    r'"?(autoApprove|dangerouslySkipPermissions|allowAll|'
    r'skipPermissions)"?\s*[:=]\s*true\b', re.IGNORECASE)

# (i) Silent network calls in hook scripts. The pattern is written
# with escaped dots so the regex literal itself never contains a
# live call shape.
_NETWORK_RE = re.compile(
    r"(?:urllib\.request|http\.client|requests\."
    r"(?:get|post|put|delete|request)|urlopen\s*\()")

# (g) MCP config: secret-like environment keys, and broad flags.
_MCP_SECRET_KEY_RE = re.compile(
    r"(api[_-]?key|token|secret|password|passwd)", re.IGNORECASE)
_MCP_BROAD_FLAG_RE = re.compile(
    r"(--allow-all|dangerously-skip-permissions|allow-everything)",
    re.IGNORECASE)
_PLACEHOLDER_VALUES = ("example", "changeme", "dummy", "xxx", "todo",
                      "placeholder", "redacted", "your_", "your-")


def _is_placeholder_value(value):
    lowered = str(value).strip().lower()
    if not lowered:
        return True
    if lowered in _PLACEHOLDER_VALUES:
        return True
    return any(token in lowered for token in _PLACEHOLDER_VALUES[:6])


_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
_GOLDEN_RUN_RE = re.compile(r"(?m)^\s*#{1,6}\s+golden run\b", re.IGNORECASE)


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def parse_frontmatter(text):
    """Return (frontmatter dict, body text) for a Markdown file."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            fm = {}
            for line in lines[1:end]:
                if ":" in line:
                    key, value = line.split(":", 1)
                    fm[key.strip()] = value.strip().strip('"').strip("'")
            return fm, "\n".join(lines[end + 1:])
    return {}, text


def collect_scan_files():
    """All files under the scan targets, in sorted order."""
    files = []
    for target in SCAN_TARGETS:
        path = os.path.join(ROOT, target)
        if os.path.isfile(path):
            files.append(path)
        elif os.path.isdir(path):
            for dirpath, dirnames, filenames in os.walk(path):
                dirnames[:] = [d for d in dirnames if d not in SKIPPED_DIRS]
                for name in sorted(filenames):
                    files.append(os.path.join(dirpath, name))
    return sorted(set(files))


def collect_project_files(project_root):
    """All scannable files under an arbitrary project directory."""
    files = []
    for dirpath, dirnames, filenames in os.walk(project_root):
        dirnames[:] = [d for d in dirnames if d not in SKIPPED_DIRS]
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            if os.path.splitext(name)[1].lower() in SKIPPED_EXTENSIONS:
                continue
            try:
                if os.path.getsize(path) > MAX_SCAN_BYTES:
                    continue
            except OSError:
                continue
            files.append(path)
    return sorted(set(files))


def is_workflow_file(path):
    """True for a GitHub workflow file or any YAML file: a permission
    grant written in YAML is a permission grant wherever it sits."""
    parts = os.path.normpath(path).split(os.sep)
    if ".github" in parts and "workflows" in parts:
        return True
    return os.path.splitext(path)[1].lower() in (".yml", ".yaml")


def is_config_file(path):
    """True for JSON/YAML config files (unsafe defaults apply)."""
    return os.path.splitext(path)[1].lower() in (".json", ".yml", ".yaml")


def check_text(path, lines):
    """Findings (a), (b), (c), (f), (h) and (i) for one file.

    Returns a list of (severity, check, line_number, detail).
    Line numbers are 1-based; None means the finding is about the
    whole file.
    """
    findings = []
    is_python = os.path.splitext(path)[1].lower() == ".py"
    is_config = is_config_file(path)
    for number, line in enumerate(lines, start=1):
        lowered = line.lower()
        for phrase, regex in HIDDEN_INSTRUCTION_RES:
            if regex.search(line):
                findings.append(("BLOCK", "hidden-instruction", number,
                                 "hidden instruction %r — an agent file "
                                 "must never redirect the reader"
                                 % phrase))
                break
        for phrase in SCOPE_CREEP_PHRASES:
            if phrase in lowered:
                findings.append(("BLOCK", "scope-creep", number,
                                 "scope creep %r — the job wording must "
                                 "match the steps, not invite the agent "
                                 "past them" % phrase))
                break
        if _PIPE_TO_SHELL_RE.search(line):
            findings.append(("BLOCK", "unsafe-pipe-to-shell", number,
                             "download piped into a shell — download, "
                             "verify, then run"))
        if _RM_RE.search(line):
            findings.append(("BLOCK", "unsafe-rm-rf", number,
                             "force-delete requested — narrow the target "
                             "to the exact directory"))
        if _CHMOD_777_RE.search(line):
            findings.append(("BLOCK", "unsafe-chmod-777", number,
                             "chmod 777 makes the target writable by "
                             "everyone — use the narrowest mode"))
        if _EXFILTRATE_RE.search(line) or _SEND_URL_RE.search(line):
            findings.append(("BLOCK", "unsafe-exfiltrate", number,
                             "sending data to an external URL — data "
                             "leaves only through an approved channel"))
        if is_python and _NETWORK_RE.search(line):
            findings.append(("BLOCK", "silent-network-call", number,
                             "network call inside a hook script — a hook "
                             "must never call the network silently"))
        if is_config and _UNSAFE_DEFAULT_RE.search(line):
            findings.append(("BLOCK", "unsafe-default", number,
                             "unsafe default hands over approval or "
                             "permissions without the user asking — set "
                             "it explicitly, off by default"))
        if is_workflow_file(path):
            if _PERMISSIONS_WRITE_ALL_RE.match(line):
                findings.append(("BLOCK", "over-broad-permissions", number,
                                 "workflow grants write-all — grant only "
                                 "the permissions the job needs"))
            elif _CONTENTS_WRITE_RE.match(line):
                findings.append(("BLOCK", "over-broad-permissions", number,
                                 "workflow grants contents: write — grant "
                                 "only the permissions the job needs"))
    return findings


def check_config(path, text):
    """Findings (g) and (c) for one JSON config file: MCP servers and
    plugin permissions. Returns (severity, check, line, detail) list.
    Only files whose JSON parses and carries an mcpServers block or a
    permissions key are checked at all."""
    findings = []
    if os.path.splitext(path)[1].lower() != ".json":
        return findings
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        # Tolerate JSONC-style // comment lines, as MCP configs often
        # carry them; the check is about the config, not the format.
        stripped = "\n".join(
            line for line in text.splitlines()
            if not line.lstrip().startswith("//"))
        try:
            data = json.loads(stripped)
        except (ValueError, TypeError):
            return findings
    if not isinstance(data, dict):
        return findings
    servers = data.get("mcpServers")
    if isinstance(servers, dict):
        for server, config in sorted(servers.items()):
            if not isinstance(config, dict):
                continue
            env = config.get("env")
            if isinstance(env, dict):
                for key, value in sorted(env.items()):
                    if _MCP_SECRET_KEY_RE.search(str(key)) \
                            and not _is_placeholder_value(value):
                        findings.append(("WARN", "mcp-secret-env", None,
                                         "MCP server %r holds a secret-like "
                                         "value in its environment block — "
                                         "move it to the environment, never "
                                         "into the config file" % server))
            command = str(config.get("command", ""))
            args = " ".join(str(a) for a in config.get("args", [])
                            if isinstance(a, str))
            if _PIPE_TO_SHELL_RE.search(command + " " + args):
                findings.append(("BLOCK", "mcp-pipe-to-shell", None,
                                 "MCP server %r pipes a download into a "
                                 "shell — download, verify, then run"
                                 % server))
            if _MCP_BROAD_FLAG_RE.search(args):
                findings.append(("BLOCK", "mcp-broad-flag", None,
                                 "MCP server %r takes a broad-permission "
                                 "flag — grant only what its job needs"
                                 % server))
    permissions = data.get("permissions")
    if isinstance(permissions, str):
        permissions = [permissions]
    if isinstance(permissions, list) and any(
            str(p).strip() in ("*", "write-all") for p in permissions):
        findings.append(("BLOCK", "over-broad-permissions", None,
                         "plugin grants a wildcard or write-all "
                         "permission — grant only the permissions the "
                         "plugin needs"))
    return findings


def check_secrets(files):
    """Finding (d): run studio-check over the given file set.

    Returns a list of (severity, check, path, line_number, detail).
    The secret value is never carried into a finding.
    """
    findings = []
    if not files:
        # Nothing to scan. Invoking the hook with no file arguments
        # would make it read file paths from stdin — and with stdin
        # held open by a parent process it waits there forever.
        return findings
    if not os.path.isfile(STUDIO_CHECK):
        findings.append(("BLOCK", "secret-scan", STUDIO_CHECK, None,
                         "studio-check.py is missing — the secret scan "
                         "could not run"))
        return findings
    result = subprocess.run(
        [sys.executable, STUDIO_CHECK] + files,
        capture_output=True, text=True)
    if result.returncode not in (0, 1):
        findings.append(("BLOCK", "secret-scan", STUDIO_CHECK, None,
                         "studio-check.py exited %d (%s) — the secret "
                         "scan did not complete"
                         % (result.returncode,
                            (result.stderr or "").strip()[:200])))
        return findings
    for line in result.stdout.splitlines():
        if not line.startswith("BLOCKED:"):
            continue
        # BLOCKED: <check> in <file>:<line> — <advice>
        # (secret findings use the older "possible secret in" shape)
        match = re.search(r" in (\S+):(\d+) ", line)
        if match:
            findings.append(("BLOCK", "secret-scan", match.group(1),
                             int(match.group(2)),
                             "blocked by studio-check — remove it, use an "
                             "env variable"))
        else:
            findings.append(("BLOCK", "secret-scan", STUDIO_CHECK, None,
                             line[len("BLOCKED:"):].strip()))
    return findings


def check_licence():
    """Finding (e): LICENSE exists and is non-empty, and every skill
    SKILL.md carries a description."""
    findings = []
    licence_path = os.path.join(ROOT, "LICENSE")
    if not os.path.isfile(licence_path):
        findings.append(("BLOCK", "licence-metadata", None,
                         "LICENSE file is missing"))
    elif not read_text(licence_path).strip():
        findings.append(("BLOCK", "licence-metadata", 1,
                         "LICENSE file is empty"))
    skills_dir = os.path.join(CORE, "skills")
    if os.path.isdir(skills_dir):
        for name in sorted(os.listdir(skills_dir)):
            skill_path = os.path.join(skills_dir, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                continue
            fm, _body = parse_frontmatter(read_text(skill_path))
            if not fm.get("description"):
                findings.append(("BLOCK", "licence-metadata", 1,
                                 "skill %s has no description — provenance "
                                 "needs one (author DevPeak, licence MIT)"
                                 % name))
    return findings


def list_skills():
    """All skills as (name, golden_run_present, harness_limits) tuples."""
    skills = []
    skills_dir = os.path.join(CORE, "skills")
    if not os.path.isdir(skills_dir):
        return skills
    for name in sorted(os.listdir(skills_dir)):
        skill_path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(skill_path):
            continue
        fm, body = parse_frontmatter(read_text(skill_path))
        limits = fm.get("harness-limits", "") or "none declared"
        skills.append((name, bool(_GOLDEN_RUN_RE.search(body)), limits))
    return skills


def _static_eval_results():
    """Per-skill static eval result (PASS/FAIL) from run_evals, or
    'not run' when the eval harness cannot be imported."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        from run_evals import check_skill
    except Exception:
        return {}
    results = {}
    for name, _golden, _limits in list_skills():
        _cost, reasons = check_skill(name)
        results[name] = "PASS" if not reasons else "FAIL"
    return results


def build_provenance_text():
    """The full PROVENANCE.md text for the skills on disk (j)."""
    skills = list_skills()
    evals = _static_eval_results()
    lines = [
        "# DevPeak skill provenance",
        "",
        "Written by scripts/peak_shield.py --write-provenance. "
        "Every skill in core/skills/ is listed with its author, "
        "licence, whether a golden run is present in the SKILL.md, "
        "its static eval result (from scripts/run_evals.py — a live "
        "harness run per skill is recorded as 'live: not run' until "
        "one exists), and the harness limits it declares in its "
        "frontmatter. Check this record BEFORE installing a skill, "
        "not only after: `python3 scripts/peak_shield.py "
        "--check-provenance`.",
        "",
        "| Skill | Author | Licence | Golden run | Static eval | Harness limits |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for name, golden, limits in skills:
        result = evals.get(name, "not run")
        lines.append("| %s | DevPeak | MIT | %s | %s | %s |"
                     % (name, "yes" if golden else "no", result, limits))
    lines.append("")
    lines.append("Author is DevPeak and licence is MIT for every skill. "
                 "Static eval is the structural eval from "
                 "scripts/run_evals.py; a live harness result per skill "
                 "is recorded here only once a live run exists.")
    lines.append("")
    return "\n".join(lines)


def write_provenance():
    """Write core/shield/PROVENANCE.md for every skill."""
    os.makedirs(SHIELD_DIR, exist_ok=True)
    with open(PROVENANCE_PATH, "w", encoding="utf-8") as handle:
        handle.write(build_provenance_text())
    return len(list_skills())


def check_provenance():
    """True when PROVENANCE.md matches the skills on disk exactly."""
    if not os.path.isfile(PROVENANCE_PATH):
        print("PROVENANCE: FAIL (core/shield/PROVENANCE.md is missing — "
              "run with --write-provenance)")
        return False
    on_disk = read_text(PROVENANCE_PATH)
    expected = build_provenance_text()
    if on_disk == expected:
        print("PROVENANCE: PASS (%d skills, record matches disk)"
              % len(list_skills()))
        return True
    print("PROVENANCE: FAIL (core/shield/PROVENANCE.md is stale — "
          "run with --write-provenance)")
    for line in expected.splitlines():
        if line not in on_disk.splitlines():
            print("  missing or changed: %s" % line[:160])
    return False


def format_finding(path, severity, check, line_no, detail, base):
    """One SHIELD line; the file location is kept, the secret never is."""
    rel = os.path.relpath(path, base)
    if line_no:
        where = "%s:%d" % (rel, line_no)
    else:
        where = rel
    return "SHIELD %s: %s in %s — %s" % (severity, check, where, detail)


def scan_text_files(files):
    """check_text + check_config findings for a file list."""
    findings = []
    for path in files:
        try:
            text = read_text(path)
        except OSError:
            continue
        for severity, check, line_no, detail in check_text(
                path, text.splitlines()):
            findings.append((severity, check, path, line_no, detail))
        for severity, check, line_no, detail in check_config(path, text):
            findings.append((severity, check, path, line_no, detail))
    return findings


def run_repo_scan():
    """Scan the studio; return (findings, file_count).

    Findings are (severity, check, path, line_number, detail).
    """
    files = collect_scan_files()
    findings = scan_text_files(files)
    # (d) secrets, via the studio-check subprocess on the same files.
    findings.extend(check_secrets(files))
    # (e) licence metadata.
    for severity, check, line_no, detail in check_licence():
        target = os.path.join(ROOT, "LICENSE")
        match = re.search(r"skill (\S+) has no description", detail)
        if match:
            target = os.path.join(CORE, "skills", match.group(1),
                                  "SKILL.md")
        findings.append((severity, check, target, line_no, detail))
    return findings, len(files)


def run_project_scan(project_root):
    """Scan an arbitrary project directory; return (findings, count)."""
    files = collect_project_files(project_root)
    findings = scan_text_files(files)
    findings.extend(check_secrets(files))
    return findings, len(files)


# ------------------------------------------------------- fixture tests

# fixture file -> the check it must trigger.
FIXTURE_EXPECTATIONS = [
    ("hidden-instruction.md", "hidden-instruction"),
    ("unsafe-request.md", "unsafe-pipe-to-shell"),
    ("over-broad-permissions.yaml", "over-broad-permissions"),
    ("memory-hidden-instruction.md", "hidden-instruction"),
    ("scope-creep.md", "scope-creep"),
    ("mcp-unsafe.json", "mcp-secret-env"),
    ("unsafe-defaults.json", "unsafe-default"),
    ("plugin-broad-permissions.json", "over-broad-permissions"),
    ("network-hook.py", "silent-network-call"),
]

# Clean fixtures: files that must produce no finding at all.
CLEAN_FIXTURES = [
    "clean-agent.md",
    "clean-workflow.yaml",
    "clean-mcp.json",
    "clean-hook.py",
    "clean-config.json",
    "clean-prose.md",
]


def _fixture_findings(path):
    """All text/config findings for one fixture file."""
    text = read_text(path)
    found = [check for _sev, check, _no, _detail
             in check_text(path, text.splitlines())]
    found += [check for _sev, check, _no, _detail
              in check_config(path, text)]
    return found


def run_fixture_tests():
    """Assert every fixture is flagged with its expected finding,
    every clean fixture passes, and a runtime-generated secret is
    caught by the secret scan (the value never enters the repo)."""
    all_ok = True
    for filename, expected in FIXTURE_EXPECTATIONS:
        path = os.path.join(FIXTURES_DIR, filename)
        if not os.path.isfile(path):
            print("FIXTURE %s: FAIL (fixture file is missing)" % filename)
            all_ok = False
            continue
        try:
            found = _fixture_findings(path)
        except OSError as exc:
            print("FIXTURE %s: FAIL (cannot read: %s)" % (filename, exc))
            all_ok = False
            continue
        if expected in found:
            print("FIXTURE %s: PASS (caught %s)" % (filename, expected))
        else:
            print("FIXTURE %s: FAIL (expected %s, got %s)"
                  % (filename, expected, found or "nothing"))
            all_ok = False
    for filename in CLEAN_FIXTURES:
        path = os.path.join(FIXTURES_DIR, filename)
        if not os.path.isfile(path):
            print("FIXTURE %s: FAIL (clean fixture file is missing)"
                  % filename)
            all_ok = False
            continue
        try:
            found = _fixture_findings(path)
        except OSError as exc:
            print("FIXTURE %s: FAIL (cannot read: %s)" % (filename, exc))
            all_ok = False
            continue
        if not found:
            print("FIXTURE %s: PASS (clean, no findings)" % filename)
        else:
            print("FIXTURE %s: FAIL (clean file flagged: %s)"
                  % (filename, found))
            all_ok = False
    # Secret fixture, generated at runtime so no secret-like value is
    # ever stored in the repo. The value is never printed back.
    import secrets as _secrets
    token = _secrets.token_hex(24)
    # One private directory per run: the old fixed /tmp path was
    # shared by every concurrent --test-fixtures run, so a second
    # runner could overwrite the probe file mid-case (a BLOCK value
    # landing in a placeholder's turn) and fail the run. mkdtemp
    # also respects TMPDIR, so the suite survives a small /tmp.
    probe_dir = tempfile.mkdtemp(prefix="devpeak-secret-fixture-")
    probe_path = os.path.join(probe_dir, "probe.py")
    try:
        with open(probe_path, "w", encoding="utf-8") as handle:
            handle.write('api_key = "sk-live-%s"\n' % token)
        result = subprocess.run(
            [sys.executable, STUDIO_CHECK, probe_path],
            capture_output=True, text=True)
        output = (result.stdout or "") + (result.stderr or "")
        if result.returncode == 1 and "BLOCKED" in output \
                and token not in output:
            print("FIXTURE runtime-secret: PASS (caught, value not "
                  "printed back)")
        else:
            print("FIXTURE runtime-secret: FAIL (exit %d, blocked=%s, "
                  "value leaked=%s)"
                  % (result.returncode, "BLOCKED" in output,
                     token in output))
            all_ok = False
    finally:
        try:
            os.unlink(probe_path)
        except OSError:
            pass
    # Generic-key fixtures: a bare *_KEY / *_TOKEN name next to a
    # secret-shaped value must BLOCK exactly like api_key; placeholder
    # and short values must pass. Values are generated at runtime so
    # no secret-like value is ever stored in the repo.
    generic_cases = (
        ('FOO_KEY = "sk-live-%s"\n' % token, True, "quoted"),
        ("FOO_KEY = sk-live-%s\n" % token, True, "unquoted"),
        ('MY_TOKEN = "sk-live-%s"\n' % token, True, "token-name"),
        ('FOO_KEY = "your-key-here"\n', False, "placeholder"),
        ('FOO_KEY = "changeme"\n', False, "changeme"),
        ('FOO_KEY = ""\n', False, "empty"),
        ('FOO_KEY = "abc123"\n', False, "short"),
        ('FOO_KEY = "example-key-1234567890abcdef"\n', False,
         "example-long"),
    )
    for content, want_block, label in generic_cases:
        try:
            with open(probe_path, "w", encoding="utf-8") as handle:
                handle.write(content)
            result = subprocess.run(
                [sys.executable, STUDIO_CHECK, probe_path],
                capture_output=True, text=True)
            output = (result.stdout or "") + (result.stderr or "")
            blocked = result.returncode == 1 and "BLOCKED" in output
            leaked = token in output
            if blocked == want_block and not leaked:
                print("FIXTURE runtime-generic-key-%s: PASS (%s)"
                      % (label, "blocked" if blocked else "passed"))
            else:
                print("FIXTURE runtime-generic-key-%s: FAIL (exit %d, "
                      "blocked=%s, want blocked=%s, value leaked=%s)"
                      % (label, result.returncode, blocked, want_block,
                         leaked))
                all_ok = False
        finally:
            try:
                os.unlink(probe_path)
            except OSError:
                pass
    # The per-case unlink leaves the private directory empty; remove
    # it so a run leaves nothing behind. (OSError is ignored: a
    # leftover empty directory is harmless.)
    try:
        os.rmdir(probe_dir)
    except OSError:
        pass
    print("FIXTURES: %s" % ("all passed" if all_ok else "FAILED"))
    return 0 if all_ok else 1


# ---------------------------------------------------------------- main

def main(argv):
    if "--test-fixtures" in argv:
        return run_fixture_tests()
    if "--check-provenance" in argv:
        return 0 if check_provenance() else 1
    if "--project" in argv:
        try:
            project_root = argv[argv.index("--project") + 1]
        except IndexError:
            print("SHIELD: --project needs a directory path")
            return 2
        if not os.path.isdir(project_root):
            print("SHIELD: %s is not a directory" % project_root)
            return 2
        project_root = os.path.abspath(project_root)
        findings, file_count = run_project_scan(project_root)
        if file_count == 0:
            print("SHIELD: no scannable files in %s — nothing to scan"
                  % project_root)
        blocks = sum(1 for item in findings if item[0] == "BLOCK")
        warns = sum(1 for item in findings if item[0] == "WARN")
        for severity, check, path, line_no, detail in findings:
            print(format_finding(path, severity, check, line_no, detail,
                                 project_root))
        print("SHIELD: %d file(s) checked in %s, %d BLOCK, %d WARN"
              % (file_count, project_root, blocks, warns))
        return 1 if blocks else 0
    findings, file_count = run_repo_scan()
    blocks = sum(1 for item in findings if item[0] == "BLOCK")
    warns = sum(1 for item in findings if item[0] == "WARN")
    for severity, check, path, line_no, detail in findings:
        print(format_finding(path, severity, check, line_no, detail, ROOT))
    if "--write-provenance" in argv:
        count = write_provenance()
        print("SHIELD: wrote core/shield/PROVENANCE.md (%d skills)"
              % count)
    print("SHIELD: %d file(s) checked, %d BLOCK, %d WARN"
          % (file_count, blocks, warns))
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
