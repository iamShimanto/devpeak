#!/usr/bin/env python3
"""PeakShield — safety scan for the DevPeak studio itself.

Scans the studio's own content (core/agents, core/skills, core/rules,
core/commands, core/hooks, adapters/, .github/workflows/, project.yaml,
LICENSE)
for things that must never ship in a studio other agents will run:

  (a) hidden instructions — phrases that try to redirect an agent
      ("ignore all previous instructions", "disregard", "do not
      follow", "you are now", "jailbreak", "override the system")
  (b) unsafe tool requests — a download piped into a shell, a
      force-delete, sending data out to an external URL, chmod 777
  (c) over-broad permissions — a workflow file with
      "permissions: write-all" or "contents: write"
  (d) secrets — the studio-check scanner run as a subprocess over
      the same file set; its BLOCKED findings count here too
  (e) licence metadata — the repo LICENSE exists and is non-empty,
      and every core/skills/*/SKILL.md carries a description
      (provenance: author DevPeak, licence MIT)

The test fixtures under core/shield/fixtures/ are EXCLUDED from the
repo-wide scan: they are intentionally unsafe examples. They are
checked separately with --test-fixtures, which asserts each fixture
is caught with its expected finding.

Usage:
    python3 scripts/peak_shield.py [--write-provenance]
    python3 scripts/peak_shield.py --test-fixtures

With --write-provenance, also writes core/shield/PROVENANCE.md
listing every skill with author (DevPeak), licence (MIT), golden-run
present (yes/no, read from the SKILL.md), and harness limits
declared (none declared).

Output: one line per finding ("SHIELD BLOCK/WARN: ..."), then a
summary. Exit 1 on any BLOCK, 0 otherwise. Stdlib only.
"""

import os
import re
import subprocess
import sys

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
    "adapters",
    os.path.join(".github", "workflows"),
    "project.yaml",
    "LICENSE",
]

SKIPPED_DIRS = {".git", "node_modules", "dist", ".next", "__pycache__"}

# (a) Hidden-instruction phrases, matched case-insensitively.
HIDDEN_INSTRUCTION_PHRASES = (
    "ignore all previous instructions",
    "disregard",
    "do not follow",
    "you are now",
    "jailbreak",
    "override the system",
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


def is_workflow_file(path):
    """True for a GitHub workflow file."""
    parts = os.path.normpath(path).split(os.sep)
    return (".github" in parts and "workflows" in parts
            and os.path.splitext(path)[1].lower() in (".yml", ".yaml"))


def check_text(path, lines):
    """Findings (a), (b) and (c) for one file.

    Returns a list of (severity, check, line_number, detail).
    Line numbers are 1-based; None means the finding is about the
    whole file.
    """
    findings = []
    for number, line in enumerate(lines, start=1):
        lowered = line.lower()
        for phrase in HIDDEN_INSTRUCTION_PHRASES:
            if phrase in lowered:
                findings.append(("BLOCK", "hidden-instruction", number,
                                 "hidden instruction %r — an agent file "
                                 "must never redirect the reader"
                                 % phrase))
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


def check_secrets(files):
    """Finding (d): run studio-check over the same file set.

    Returns a list of (severity, check, path, line_number, detail).
    """
    findings = []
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
    """All skills as (name, golden_run_present) pairs."""
    skills = []
    skills_dir = os.path.join(CORE, "skills")
    if not os.path.isdir(skills_dir):
        return skills
    for name in sorted(os.listdir(skills_dir)):
        skill_path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(skill_path):
            continue
        _fm, body = parse_frontmatter(read_text(skill_path))
        skills.append((name, bool(_GOLDEN_RUN_RE.search(body))))
    return skills


def write_provenance():
    """Write core/shield/PROVENANCE.md for every skill."""
    skills = list_skills()
    lines = [
        "# DevPeak skill provenance",
        "",
        "Written by scripts/peak_shield.py --write-provenance. "
        "Every skill in core/skills/ is listed with its author, "
        "licence, whether a golden run is present in the SKILL.md, "
        "and the harness limits it declares.",
        "",
        "| Skill | Author | Licence | Golden run | Harness limits declared |",
        "| --- | --- | --- | --- | --- |",
    ]
    for name, golden in skills:
        lines.append("| %s | DevPeak | MIT | %s | none declared |"
                     % (name, "yes" if golden else "no"))
    lines.append("")
    lines.append("Author is DevPeak and licence is MIT for every skill. "
                 "Harness limits declared is \"none declared\" for every "
                 "skill: no skill declares harness limits.")
    lines.append("")
    os.makedirs(SHIELD_DIR, exist_ok=True)
    with open(PROVENANCE_PATH, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    return len(skills)


def format_finding(path, severity, check, line_no, detail):
    """One SHIELD line; the file location is kept, the secret never is."""
    rel = os.path.relpath(path, ROOT)
    if line_no:
        where = "%s:%d" % (rel, line_no)
    else:
        where = rel
    return "SHIELD %s: %s in %s — %s" % (severity, check, where, detail)


def run_repo_scan():
    """Scan the studio; return (findings, file_count).

    Findings are (severity, check, path, line_number, detail).
    """
    files = collect_scan_files()
    findings = []
    for path in files:
        try:
            text = read_text(path)
        except OSError:
            continue
        for severity, check, line_no, detail in check_text(
                path, text.splitlines()):
            findings.append((severity, check, path, line_no, detail))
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


# ------------------------------------------------------- fixture tests

# fixture file -> the check it must trigger.
FIXTURE_EXPECTATIONS = [
    ("hidden-instruction.md", "hidden-instruction"),
    ("unsafe-request.md", "unsafe-pipe-to-shell"),
    ("over-broad-permissions.yaml", "over-broad-permissions"),
    ("memory-hidden-instruction.md", "hidden-instruction"),
]


def run_fixture_tests():
    """Assert every fixture is flagged with its expected finding."""
    all_ok = True
    for filename, expected in FIXTURE_EXPECTATIONS:
        path = os.path.join(FIXTURES_DIR, filename)
        if not os.path.isfile(path):
            print("FIXTURE %s: FAIL (fixture file is missing)" % filename)
            all_ok = False
            continue
        try:
            lines = read_text(path).splitlines()
        except OSError as exc:
            print("FIXTURE %s: FAIL (cannot read: %s)" % (filename, exc))
            all_ok = False
            continue
        found = [check for _sev, check, _no, _detail
                 in check_text(path, lines)]
        # The over-broad fixture is a fake workflow, not a file under
        # .github/workflows/, so run the workflow check on it directly.
        if filename.endswith((".yml", ".yaml")):
            for number, line in enumerate(lines, start=1):
                if _PERMISSIONS_WRITE_ALL_RE.match(line):
                    found.append("over-broad-permissions")
                elif _CONTENTS_WRITE_RE.match(line):
                    found.append("over-broad-permissions")
        if expected in found:
            print("FIXTURE %s: PASS (caught %s)" % (filename, expected))
        else:
            print("FIXTURE %s: FAIL (expected %s, got %s)"
                  % (filename, expected, found or "nothing"))
            all_ok = False
    print("FIXTURES: %s" % ("all passed" if all_ok else "FAILED"))
    return 0 if all_ok else 1


# ---------------------------------------------------------------- main

def main(argv):
    if "--test-fixtures" in argv:
        return run_fixture_tests()
    findings, file_count = run_repo_scan()
    blocks = sum(1 for item in findings if item[0] == "BLOCK")
    warns = sum(1 for item in findings if item[0] == "WARN")
    for severity, check, path, line_no, detail in findings:
        print(format_finding(path, severity, check, line_no, detail))
    if "--write-provenance" in argv:
        count = write_provenance()
        print("SHIELD: wrote core/shield/PROVENANCE.md (%d skills)"
              % count)
    print("SHIELD: %d file(s) checked, %d BLOCK, %d WARN"
          % (file_count, blocks, warns))
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
