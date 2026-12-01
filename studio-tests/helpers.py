"""Shared helpers for the studio-tests suite (Phase 13).

Not a test file — unittest discovery only collects test_*.py, so
this module is never run as a test. Stdlib only.

The helpers read the repo as it is on disk; the test files assert
the invariants. Counts are pinned in the test files (one constant
per file, updated deliberately when the roster grows).
"""
import json
import os
import re
import subprocess
import sys

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TESTS_DIR)
SCRIPTS_DIR = os.path.join(ROOT, "scripts")

HEADING_RE = re.compile(r"(?m)^#{1,6}\s+(.+?)\s*$")
# A Markdown heading whose text starts with the given name
# (case-insensitive). Used for agent sections (Role, Inputs, ...) and
# for skill/command anatomy sections (Skip excuses, Chain, ...).
SECTION_RE_TEMPLATE = r"(?m)^#{1,6}\s+%s\b"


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


def has_section(body, name):
    """True when body has a heading whose text starts with `name`."""
    return re.search(SECTION_RE_TEMPLATE % re.escape(name), body,
                      re.IGNORECASE) is not None


def has_done_checklist(body):
    return has_section(body, "done")


def skill_path(name):
    return os.path.join(ROOT, "core", "skills", name, "SKILL.md")


def agent_path(name):
    return os.path.join(ROOT, "core", "agents", name + ".md")


def command_path(name):
    return os.path.join(ROOT, "core", "commands", name + ".md")


def list_skill_names():
    base = os.path.join(ROOT, "core", "skills")
    return sorted(d for d in os.listdir(base)
                  if os.path.isdir(os.path.join(base, d)))


def list_agent_names():
    base = os.path.join(ROOT, "core", "agents")
    return sorted(f[:-3] for f in os.listdir(base)
                  if f.endswith(".md") and f != "INDEX.md")


def list_command_names():
    base = os.path.join(ROOT, "core", "commands")
    return sorted(f[:-3] for f in os.listdir(base)
                  if f.endswith(".md") and f != "INDEX.md")


def list_rule_names():
    base = os.path.join(ROOT, "core", "rules")
    return sorted(f[:-3] for f in os.listdir(base) if f.endswith(".md"))


def list_template_names():
    base = os.path.join(ROOT, "core", "templates")
    return sorted(f for f in os.listdir(base) if f.endswith(".md"))


def run_cli(argv, cwd=None):
    """Run a CLI; return (exit code, stdout, stderr)."""
    out = subprocess.run(argv, cwd=cwd or ROOT, capture_output=True,
                         text=True, timeout=180)
    return out.returncode, out.stdout, out.stderr


def git_head():
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                             cwd=ROOT, capture_output=True, text=True,
                             timeout=10)
        return out.stdout.strip() or "unknown"
    except Exception:  # noqa: BLE001 — any failure means unknown
        return "unknown"


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def python():
    return sys.executable
