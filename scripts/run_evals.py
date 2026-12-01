#!/usr/bin/env python3
"""Run the DevPeak skill evals (static eval — no live harness).

For every skill in core/skills/ this checks, without running any AI
harness:

  (1) frontmatter name / description / invoked-by / cost are valid
      (same sets as scripts/validate_core.py: invoked-by in
      {user, model, both}, cost in {low, medium, high}, and the
      frontmatter name must equal the skill directory name)
  (2) a golden-run section is present
  (3) skip-excuses, red-flags and done-checklist sections are present
  (4) every core/templates/<name>.md path mentioned in the skill
      body exists
  (5) every core/skills/<name>/ path mentioned in the skill body
      exists
  (6) every relative .md link resolves

It also runs, as subprocesses, scripts/validate_core.py,
scripts/sync_harnesses.py twice (comparing md5 hashes of the
generated views .claude/, .agents/ and .codex-plugin/ to prove
zero drift), core/hooks/studio-check.py over the repo, and
scripts/peak_shield.py (without --write-provenance).

This is a STATIC eval, stated honestly: it proves structure,
references and drift, not that a skill performs well when a real
harness runs it. A live-harness eval — actually running each
skill's golden run through a harness and judging the output —
needs a real harness run, and is not done here.

Usage:
    python3 scripts/run_evals.py        (run from the repo root)

Output: one line per skill, "EVAL <skill>: PASS|FAIL (cost: <tier>)"
with a failure reason on FAIL lines, then a summary
"EVALS: X/Y skills passed". Exit 1 on any failure. Stdlib only.
"""

import hashlib
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "core")
CORE_SKILLS = os.path.join(CORE, "skills")
CORE_TEMPLATES = os.path.join(CORE, "templates")
VALIDATE_CORE = os.path.join(ROOT, "scripts", "validate_core.py")
SYNC_HARNESSES = os.path.join(ROOT, "scripts", "sync_harnesses.py")
STUDIO_CHECK = os.path.join(CORE, "hooks", "studio-check.py")
PEAK_SHIELD = os.path.join(ROOT, "scripts", "peak_shield.py")

VALID_INVOKED_BY = {"user", "model", "both"}
VALID_COST = {"low", "medium", "high"}

GENERATED_VIEWS = [".claude", ".agents", ".codex-plugin"]

# Generated single files at the repo root, also covered by the drift
# check (the sync writes them from core/, so a hand edit must show).
GENERATED_FILES = ["AGENTS.md", "CLAUDE.md"]

TEMPLATE_MENTION_RE = re.compile(r"core/templates/([A-Za-z0-9_.\-]+\.md)")
SKILL_MENTION_RE = re.compile(r"core/skills/([A-Za-z0-9_/.\-]+)")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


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


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def has_anatomy_section(body, words):
    """True if body has a heading for the given section."""
    pattern = re.compile(r"(?m)^\s*#{1,6}\s+" + words + r"\b", re.IGNORECASE)
    return bool(pattern.search(body))


def has_done_checklist(body):
    """True if body has a done-checklist section (heading or plain line)."""
    heading = re.compile(r"(?m)^\s*#{1,6}\s+.*\bdone\b", re.IGNORECASE)
    plain = re.compile(r"(?m)^\s*[*_]{0,2}done[ -]?checklist", re.IGNORECASE)
    return bool(heading.search(body) or plain.search(body))


def check_skill(name):
    """Check one skill; return (cost_tier, [failure reasons])."""
    reasons = []
    skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
    if not os.path.isfile(skill_path):
        return "unknown", ["SKILL.md is missing"]
    text = read_text(skill_path)
    fm, body = parse_frontmatter(text)
    cost = fm.get("cost", "")
    if not fm:
        reasons.append("missing frontmatter block")
    else:
        # (1) frontmatter fields.
        if not fm.get("name"):
            reasons.append("frontmatter is missing 'name'")
        elif fm["name"] != name:
            reasons.append("frontmatter name %r does not match directory "
                           "name %r" % (fm["name"], name))
        if not fm.get("description"):
            reasons.append("frontmatter is missing 'description'")
        invoked = fm.get("invoked-by", "")
        if not invoked:
            reasons.append("frontmatter is missing 'invoked-by'")
        elif invoked not in VALID_INVOKED_BY:
            reasons.append("invoked-by %r is not one of user/model/both"
                           % invoked)
        if not cost:
            reasons.append("frontmatter is missing 'cost'")
        elif cost not in VALID_COST:
            reasons.append("cost %r is not one of low/medium/high" % cost)
    # (2) golden run.
    if not has_anatomy_section(body, "golden run"):
        reasons.append("missing 'golden run' section")
    # (3) skip excuses, red flags, done checklist.
    if not has_anatomy_section(body, "skip excuses"):
        reasons.append("missing 'skip excuses' section")
    if not has_anatomy_section(body, "red flags"):
        reasons.append("missing 'red flags' section")
    if not has_done_checklist(body):
        reasons.append("missing done-checklist section")
    # (4) every mentioned template path exists.
    for template in sorted(set(TEMPLATE_MENTION_RE.findall(body))):
        if not os.path.isfile(os.path.join(CORE_TEMPLATES, template)):
            reasons.append("mentions core/templates/%s, which does not "
                           "exist" % template)
    # (5) every mentioned skill path exists.
    for mentioned in sorted(set(SKILL_MENTION_RE.findall(body))):
        cleaned = mentioned.strip(".,);:]")
        if not cleaned:
            continue
        if not os.path.exists(os.path.join(CORE_SKILLS, cleaned)):
            reasons.append("mentions core/skills/%s, which does not exist"
                           % cleaned)
    # (6) every relative .md link resolves.
    skill_dir = os.path.dirname(skill_path)
    for target in LINK_RE.findall(body):
        if target.startswith(("http://", "https://", "mailto:", "#", "/")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target.endswith(".md"):
            continue
        resolved = os.path.normpath(os.path.join(skill_dir, target))
        if not os.path.isfile(resolved):
            reasons.append("link to %r does not resolve (looked for %s)"
                           % (target, os.path.relpath(resolved, ROOT)))
    return cost if cost in VALID_COST else "unknown", reasons


def run_step(label, command, cwd=None):
    """Run a subprocess step; return (passed, output)."""
    result = subprocess.run(command, capture_output=True, text=True,
                            cwd=cwd or ROOT)
    output = (result.stdout or "") + (result.stderr or "")
    if result.returncode != 0:
        print("EVAL global: FAIL (%s exited %d)"
              % (label, result.returncode))
        print(output.rstrip())
        return False, output
    return True, output


def hash_generated_views():
    """md5 over every file in the generated views, in sorted order,
    plus the generated AGENTS.md / CLAUDE.md at the repo root."""
    digest = hashlib.md5()
    for name in GENERATED_FILES:
        path = os.path.join(ROOT, name)
        if os.path.isfile(path):
            digest.update(name.encode("utf-8"))
            digest.update(b"\0")
            with open(path, "rb") as handle:
                while True:
                    chunk = handle.read(65536)
                    if not chunk:
                        break
                    digest.update(chunk)
            digest.update(b"\0")
    for view in GENERATED_VIEWS:
        base = os.path.join(ROOT, view)
        if not os.path.isdir(base):
            continue
        for dirpath, _dirnames, filenames in os.walk(base):
            for filename in sorted(filenames):
                path = os.path.join(dirpath, filename)
                rel = os.path.relpath(path, ROOT)
                digest.update(rel.encode("utf-8"))
                digest.update(b"\0")
                with open(path, "rb") as handle:
                    while True:
                        chunk = handle.read(65536)
                        if not chunk:
                            break
                        digest.update(chunk)
                digest.update(b"\0")
    return digest.hexdigest()


def main():
    if not os.path.isdir(CORE_SKILLS):
        print("EVALS: 0/0 skills passed — core/skills/ is missing")
        return 1

    passed = 0
    total = 0
    failures = []
    for name in sorted(os.listdir(CORE_SKILLS)):
        if not os.path.isdir(os.path.join(CORE_SKILLS, name)):
            continue
        total += 1
        cost, reasons = check_skill(name)
        if reasons:
            print("EVAL %s: FAIL (cost: %s) — %s"
                  % (name, cost, "; ".join(reasons)))
            failures.append(name)
        else:
            passed += 1
            print("EVAL %s: PASS (cost: %s)" % (name, cost))

    global_ok = True

    ok, _out = run_step("validate_core.py",
                        [sys.executable, VALIDATE_CORE])
    if ok:
        print("EVAL global: PASS (validate_core.py)")
    global_ok = global_ok and ok

    # Sync twice; the generated views must hash identically, proving
    # the sync is idempotent (zero drift).
    ok, _out = run_step("sync_harnesses.py (first run)",
                        [sys.executable, SYNC_HARNESSES])
    if ok:
        first_hash = hash_generated_views()
        ok, _out = run_step("sync_harnesses.py (second run)",
                            [sys.executable, SYNC_HARNESSES])
        if ok:
            second_hash = hash_generated_views()
            if first_hash != second_hash:
                print("EVAL global: FAIL (sync drift — generated views "
                      "changed between two sync runs)")
                global_ok = False
            else:
                print("EVAL global: PASS (sync_harnesses.py, zero drift)")
        else:
            global_ok = False
    else:
        global_ok = False

    ok, _out = run_step("studio-check.py",
                        [sys.executable, STUDIO_CHECK, "."])
    if ok:
        print("EVAL global: PASS (studio-check.py)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_shield.py",
                        [sys.executable, PEAK_SHIELD])
    if ok:
        print("EVAL global: PASS (peak_shield.py)")
    global_ok = global_ok and ok

    print("EVALS: %d/%d skills passed" % (passed, total))
    if failures:
        print("EVALS: failing skills: %s" % ", ".join(failures))
    if not global_ok:
        print("EVALS: global checks failed (see EVAL global lines above)")
    return 0 if (passed == total and global_ok) else 1


if __name__ == "__main__":
    sys.exit(main())
