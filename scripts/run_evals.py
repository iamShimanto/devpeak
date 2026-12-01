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

For every command in core/commands/ this checks the same way:
frontmatter name (equal to the file name) / description / cost /
model_tier / group, chain / inputs / done-output sections and a
done-checklist, every agent: / skill: named in the Chain section
exists in core/, every mentioned template exists, and every
relative .md link resolves. It also checks docs/COMMANDS.md lists
exactly the commands on disk.

It also runs, as subprocesses, scripts/validate_core.py,
scripts/sync_harnesses.py twice (comparing md5 hashes of the
generated views .claude/, .agents/, .codex-plugin/ and .gemini/ to
prove zero drift), core/hooks/studio-check.py over the repo, and
scripts/peak_shield.py (without --write-provenance), plus the Shield
fixture suite (--test-fixtures), the provenance check
(--check-provenance), a per-skill provenance coverage check, the
Peak Context self-test (scripts/peak_context.py self-test), the
Peak Research self-test (scripts/peak_research.py self-test), and
the context-metrics check: scripts/context-metrics.json must match
what peak_context.py measure produces now, cover every skill on
disk, and the top context users are printed so a bloated skill is
visible in CI. It also runs the Peak Ship self-test
(scripts/peak_ship.py self-test): a good version deploys, a bad
version fails its health check and rolls back, and a manual
rollback returns to the good version. And the Peak RAG self-test
(scripts/peak_rag.py self-test) plus the RAG eval over the studio's
own docs (scripts/peak_rag.py eval --eval-set
core/ai/rag-eval-set.json --docs docs/): ten questions, each with
the doc file the answer must come from.

This is a STATIC eval, stated honestly: it proves structure,
references and drift, not that a skill performs well when a real
harness runs it. A live-harness eval — actually running each
skill's golden run through a harness and judging the output —
needs a real harness run, and is not done here.

Phase 13 adds the golden-run matrix on top of the static eval: for
every skill, one row per harness — Claude Code (`.claude/skills/`),
Codex (`.agents/skills/` + a listing in
`.codex-plugin/plugin.json`), Antigravity (`.agents/skills/`),
Gemini CLI (`.gemini/skills/`, the marker as a YAML comment inside
the frontmatter) — proving the skill reaches that harness's view
intact (the generated view file is the core file with the generated
header prepended).
Each row records the skill's cost tier, its context tokens (full
load and descriptions-first, from `scripts/context-metrics.json`),
and the time the static checks took. The matrix is written to
`scripts/eval-matrix.json` and is the input to
`scripts/eval_report.py`, which renders the published report
`docs/EVAL-REPORT.md`. The matrix rows are labelled "simulated":
a parity check, not a live harness run. The in-run validate skips
the report-freshness check — the report is regenerated at the end
of this run — and the regenerated report is verified with
`--check` before the run exits, so a stale report left by a
failed run can no longer trap the next run. It also skips the
fresh-install check: the fresh-install record is produced by the
fresh-install test, whose gate runs this harness in a clone, so a
failed or stale committed record must not trap the run that is
about to replace it.

Usage:
    python3 scripts/run_evals.py        (run from the repo root)

Output: one line per skill, "EVAL <skill>: PASS|FAIL (cost: <tier>)"
with a failure reason on FAIL lines, then a summary
"EVALS: X/Y skills passed". Exit 1 on any failure. Stdlib only.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "core")
CORE_SKILLS = os.path.join(CORE, "skills")
CORE_COMMANDS = os.path.join(CORE, "commands")
CORE_TEMPLATES = os.path.join(CORE, "templates")
VALIDATE_CORE = os.path.join(ROOT, "scripts", "validate_core.py")
SYNC_HARNESSES = os.path.join(ROOT, "scripts", "sync_harnesses.py")
STUDIO_CHECK = os.path.join(CORE, "hooks", "studio-check.py")
PEAK_SHIELD = os.path.join(ROOT, "scripts", "peak_shield.py")
PEAK_MEMORY = os.path.join(ROOT, "scripts", "peak_memory.py")
PEAK_CONTEXT = os.path.join(ROOT, "scripts", "peak_context.py")
PEAK_RESEARCH = os.path.join(ROOT, "scripts", "peak_research.py")
PEAK_SHIP = os.path.join(ROOT, "scripts", "peak_ship.py")
PEAK_RAG = os.path.join(ROOT, "scripts", "peak_rag.py")
PEAK_SECURITY = os.path.join(ROOT, "scripts", "peak_security.py")
RAG_EVAL_SET = os.path.join(ROOT, "core", "ai", "rag-eval-set.json")

VALID_INVOKED_BY = {"user", "model", "both"}
VALID_COST = {"low", "medium", "high"}
VALID_TIERS = {"strong", "default", "fast"}
VALID_GROUPS = {"start-plan", "build", "quality", "security", "ship",
                "memory-docs", "team"}

CHAIN_AGENT_RE = re.compile(r"agent:([A-Za-z0-9][A-Za-z0-9\-]*)")
CHAIN_SKILL_RE = re.compile(r"skill:([A-Za-z0-9][A-Za-z0-9\-]*)")
CHAIN_SECTION_RE = re.compile(r"(?m)^#{1,6}\s+chain\b.*$",
                              re.IGNORECASE)
HEADING_RE = re.compile(r"(?m)^#{1,6}\s+\S")

GENERATED_VIEWS = [".claude", ".agents", ".codex-plugin", ".gemini"]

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


def chain_section(body):
    """Body text of the Chain section only (up to the next heading)."""
    match = CHAIN_SECTION_RE.search(body)
    if not match:
        return ""
    rest = body[match.end():]
    nxt = HEADING_RE.search(rest)
    return rest[:nxt.start()] if nxt else rest


def check_command(name):
    """Check one command; return (cost_tier, [failure reasons])."""
    reasons = []
    path = os.path.join(CORE_COMMANDS, name + ".md")
    if not os.path.isfile(path):
        return "unknown", ["command file is missing"]
    text = read_text(path)
    fm, body = parse_frontmatter(text)
    cost = fm.get("cost", "")
    if not fm:
        reasons.append("missing frontmatter block")
    else:
        if not fm.get("name"):
            reasons.append("frontmatter is missing 'name'")
        elif fm["name"] != name:
            reasons.append("frontmatter name %r does not match file name "
                           "%r" % (fm["name"], name))
        if not fm.get("description"):
            reasons.append("frontmatter is missing 'description'")
        if not cost:
            reasons.append("frontmatter is missing 'cost'")
        elif cost not in VALID_COST:
            reasons.append("cost %r is not one of low/medium/high" % cost)
        tier = fm.get("model_tier", "")
        if not tier:
            reasons.append("frontmatter is missing 'model_tier'")
        elif tier not in VALID_TIERS:
            reasons.append("model_tier %r is not one of "
                           "strong/default/fast" % tier)
        group = fm.get("group", "")
        if not group:
            reasons.append("frontmatter is missing 'group'")
        elif group not in VALID_GROUPS:
            reasons.append("group %r is not one of %s"
                           % (group, sorted(VALID_GROUPS)))
    for section in ("chain", "inputs", "done output"):
        if not has_anatomy_section(body, section):
            reasons.append("missing '%s' section" % section)
    if not has_done_checklist(body):
        reasons.append("missing done-checklist section")
    chain = chain_section(body)
    if not chain:
        reasons.append("missing 'chain' section")
    else:
        agents = {f[:-3] for f in os.listdir(os.path.join(ROOT, "core", "agents"))
                  if f.endswith(".md") and f != "INDEX.md"}
        skills = {d for d in os.listdir(CORE_SKILLS)
                  if os.path.isdir(os.path.join(CORE_SKILLS, d))}
        for agent in sorted(set(CHAIN_AGENT_RE.findall(chain))):
            if agent not in agents:
                reasons.append("chain names agent %r, which does not exist"
                               % agent)
        for skill in sorted(set(CHAIN_SKILL_RE.findall(chain))):
            if skill not in skills:
                reasons.append("chain names skill %r, which does not exist"
                               % skill)
        if not CHAIN_AGENT_RE.search(chain) \
                and not CHAIN_SKILL_RE.search(chain):
            reasons.append("chain section names no agent or skill")
    for template in sorted(set(TEMPLATE_MENTION_RE.findall(body))):
        if not os.path.isfile(os.path.join(CORE_TEMPLATES, template)):
            reasons.append("mentions core/templates/%s, which does not "
                           "exist" % template)
    cmd_dir = os.path.dirname(path)
    for target in LINK_RE.findall(body):
        if target.startswith(("http://", "https://", "mailto:", "#", "/")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target.endswith(".md"):
            continue
        resolved = os.path.normpath(os.path.join(cmd_dir, target))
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


# ---------------------------------------------------------------------------
# Golden-run matrix (Phase 13)
# ---------------------------------------------------------------------------

# The four primary harnesses and where each one's skill view lives.
# Codex and Antigravity share the .agents view; Codex additionally
# lists the skill in .codex-plugin/plugin.json, which is what makes
# its row a Codex row. Gemini CLI has its own .gemini/skills/ copy:
# the shared .agents/ files start with the HTML generated header,
# and Gemini CLI parses frontmatter with a regex anchored at the
# start of the file, so it would discover none of them — the copy
# is the core file with the marker as a YAML comment inside the
# frontmatter (see sync_harnesses.py: with_gemini_marker).
HARNESS_VIEWS = {
    "claude-code": os.path.join(".claude", "skills"),
    "codex": os.path.join(".agents", "skills"),
    "antigravity": os.path.join(".agents", "skills"),
    "gemini-cli": os.path.join(".gemini", "skills"),
}
HARNESSES = ("claude-code", "codex", "antigravity", "gemini-cli")
GENERATED_HEADER = ("<!-- DO NOT EDIT — generated by "
                    "scripts/sync_harnesses.py from core/ -->")
# Marker inside Gemini CLI files (a YAML comment in the
# frontmatter). Must match sync_harnesses.py: GENERATED_YAML_COMMENT.
GEMINI_MARKER = ("# DO NOT EDIT — generated by "
                 "scripts/sync_harnesses.py from core/")
MATRIX_PATH = os.path.join(ROOT, "scripts", "eval-matrix.json")
EXCEPTIONS_PATH = os.path.join(ROOT, "scripts",
                              "context-budget-exceptions.json")


def git_head():
    """Short HEAD hash, or "unknown" outside a git checkout."""
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT, capture_output=True, text=True, timeout=10)
        return out.stdout.strip() or "unknown"
    except Exception:  # noqa: BLE001 — any failure means unknown
        return "unknown"


def load_budget_exceptions():
    """Return (exceptions dict skill -> entry, error string or None)."""
    if not os.path.isfile(EXCEPTIONS_PATH):
        return {}, "scripts/context-budget-exceptions.json is missing"
    try:
        data = json.loads(read_text(EXCEPTIONS_PATH))
    except ValueError as exc:
        return {}, ("scripts/context-budget-exceptions.json is not "
                    "valid JSON: %s" % exc)
    exceptions = {}
    for entry in data.get("exceptions", []):
        skill = entry.get("skill")
        if not skill or not entry.get("reason") \
                or entry.get("tokens") is None:
            return {}, ("exception entry %r is missing skill, reason "
                        "or tokens" % (entry,))
        exceptions[skill] = entry
    return exceptions, None


def check_budget_gate(rows):
    """The context-budget gate. rows are context-metrics skill rows.

    Returns True when every over-budget skill is excepted with a
    reason and a token count that matches the measurement, and no
    exception is stale (a skill that is no longer over budget).
    Prints one PASS line, or one FAIL line per problem.
    """
    exceptions, error = load_budget_exceptions()
    if error:
        print("EVAL global: FAIL (context budget gate — %s)" % error)
        return False
    over = {row["name"]: row["full_tokens"]
            for row in rows if row["over_budget"]}
    problems = []
    for name, tokens in sorted(over.items()):
        entry = exceptions.get(name)
        if entry is None:
            problems.append("%s is %d tokens over budget with no "
                            "exception" % (name, tokens))
        elif entry["tokens"] != tokens:
            problems.append("%s exception records %d tokens but the "
                            "measurement is %d — update the exception"
                            % (name, entry["tokens"], tokens))
    for name in sorted(exceptions):
        if name not in over:
            problems.append("stale exception for %s — it is no longer "
                            "over budget; remove the exception" % name)
    if problems:
        for problem in problems:
            print("EVAL global: FAIL (context budget gate — %s)" % problem)
        return False
    if over:
        print("EVAL global: PASS (context budget gate — %d over budget, "
              "all excepted: %s)"
              % (len(over), ", ".join("%s %d" % (name, over[name])
                                     for name in sorted(over))))
    else:
        print("EVAL global: PASS (context budget gate — no skill over "
              "budget)")
    return True


def gemini_expected(core_text):
    """The .gemini/skills/ copy of a core skill file: the core text
    with the generated marker as a YAML comment after the opening
    `---` line. Must match sync's with_gemini_marker exactly
    (test_sync.py asserts the two agree).
    """
    lines = core_text.split("\n")
    if lines and lines[0].strip() == "---":
        lines.insert(1, GEMINI_MARKER)
        return "\n".join(lines)
    return GEMINI_MARKER + "\n" + core_text


def check_harness_parity(name, core_text):
    """One parity row per harness for skill `name`.

    The generated view file must be the core file with the generated
    header prepended (exactly what sync writes) — Gemini CLI's copy
    carries the marker as a YAML comment instead (see
    gemini_expected). Codex additionally requires the skill to be
    listed in .codex-plugin/plugin.json.
    Returns {harness: {"status": "PASS"|"FAIL", "seconds": float,
    "detail": str}}.
    """
    results = {}
    codex_skills = None
    plugin_path = os.path.join(ROOT, ".codex-plugin", "plugin.json")
    if os.path.isfile(plugin_path):
        try:
            codex_skills = set(
                json.loads(read_text(plugin_path)).get("skills", []))
        except ValueError:
            codex_skills = set()
    expected = GENERATED_HEADER + "\n" + core_text
    for harness in HARNESSES:
        start = time.perf_counter()
        view_path = os.path.join(ROOT, HARNESS_VIEWS[harness],
                                 name, "SKILL.md")
        if not os.path.isfile(view_path):
            results[harness] = {
                "status": "FAIL",
                "seconds": round(time.perf_counter() - start, 4),
                "detail": "missing from %s view" % harness}
            continue
        want = (gemini_expected(core_text) if harness == "gemini-cli"
                else expected)
        if read_text(view_path) != want:
            results[harness] = {
                "status": "FAIL",
                "seconds": round(time.perf_counter() - start, 4),
                "detail": "view content differs from core (sync drift)"}
            continue
        if harness == "codex" and codex_skills is not None \
                and name not in codex_skills:
            results[harness] = {
                "status": "FAIL",
                "seconds": round(time.perf_counter() - start, 4),
                "detail": "not listed in .codex-plugin/plugin.json"}
            continue
        results[harness] = {
            "status": "PASS",
            "seconds": round(time.perf_counter() - start, 4),
            "detail": "view matches core"}
    return results


def run_matrix(skill_results, metrics_rows):
    """Build the golden-run matrix for every skill and write it to
    scripts/eval-matrix.json.

    skill_results: {name: {"cost": str, "static_seconds": float,
    "static": "PASS"|"FAIL"}}. metrics_rows: context-metrics skill
    rows. Returns True when every cell passes.
    """
    metrics = {row["name"]: row for row in metrics_rows}
    started = datetime.now(timezone.utc)
    rows = []
    all_ok = True
    for name in sorted(skill_results):
        core_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
        core_text = read_text(core_path) if os.path.isfile(core_path) \
            else ""
        harness = check_harness_parity(name, core_text)
        if any(cell["status"] != "PASS" for cell in harness.values()):
            all_ok = False
        metric = metrics.get(name, {})
        rows.append({
            "name": name,
            "cost": skill_results[name]["cost"],
            "static_eval": skill_results[name]["static"],
            "static_eval_seconds": skill_results[name]["static_seconds"],
            "full_tokens": metric.get("full_tokens"),
            "description_tokens": metric.get("description_tokens"),
            "over_budget": bool(metric.get("over_budget", False)),
            "harness": harness,
        })
    summary = {
        "skills": len(rows),
        "static_pass": sum(1 for r in rows if r["static_eval"] == "PASS"),
        "harness_cells": len(rows) * len(HARNESSES),
        "harness_pass": sum(1 for r in rows for c in r["harness"].values()
                            if c["status"] == "PASS"),
        "over_budget": sorted(r["name"] for r in rows if r["over_budget"]),
        "total_seconds": round(sum(
            r["static_eval_seconds"]
            + sum(c["seconds"] for c in r["harness"].values())
            for r in rows), 3),
    }
    matrix = {
        "generated_by": "scripts/run_evals.py",
        "generated_at": started.isoformat().replace("+00:00", "Z"),
        "git_head": git_head(),
        "mode": "simulated",
        "note": ("Simulated harness runs: each cell proves the skill "
                 "reaches the harness view intact (generated view "
                 "matches core). No live harness was run — Codex CLI "
                 "is not logged in, Claude Code and Antigravity CLIs "
                 "are absent on this machine."),
        "harnesses": list(HARNESSES),
        "budget_tokens": 2000,
        "summary": summary,
        "skills": rows,
    }
    with open(MATRIX_PATH, "w", encoding="utf-8") as handle:
        json.dump(matrix, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print("EVAL matrix: %d/%d skills static-PASS, %d/%d harness cells "
          "PASS, %d over budget, %.3fs total — wrote %s"
          % (summary["static_pass"], summary["skills"],
             summary["harness_pass"], summary["harness_cells"],
             len(summary["over_budget"]), summary["total_seconds"],
             os.path.relpath(MATRIX_PATH, ROOT)))
    return all_ok


def main():
    if not os.path.isdir(CORE_SKILLS):
        print("EVALS: 0/0 skills passed — core/skills/ is missing")
        return 1

    passed = 0
    total = 0
    failures = []
    skill_results = {}
    for name in sorted(os.listdir(CORE_SKILLS)):
        if not os.path.isdir(os.path.join(CORE_SKILLS, name)):
            continue
        total += 1
        start = time.perf_counter()
        cost, reasons = check_skill(name)
        skill_results[name] = {
            "cost": cost,
            "static": "FAIL" if reasons else "PASS",
            "static_seconds": round(time.perf_counter() - start, 4),
        }
        if reasons:
            print("EVAL %s: FAIL (cost: %s) — %s"
                  % (name, cost, "; ".join(reasons)))
            failures.append(name)
        else:
            passed += 1
            print("EVAL %s: PASS (cost: %s)" % (name, cost))

    global_ok = True
    metrics_rows = []

    # The in-run validate skips the report-freshness check: the
    # report is regenerated at the end of this run, so checking the
    # previous run's report against the current inputs here would
    # fail a run that is about to regenerate it (a stale report
    # after a failed run trapped the next run). The report is
    # verified below, after regeneration, and the standalone
    # validate (and CI) always checks it. It also skips the
    # fresh-install check for the same reason in the other
    # direction: the fresh-install record is produced by the
    # fresh-install test, whose gate runs this harness in a clone —
    # a failed or stale committed record must not trap the run that
    # is about to replace it. The standalone validate (and CI)
    # always checks the record.
    ok, _out = run_step("validate_core.py",
                        [sys.executable, VALIDATE_CORE,
                         "--skip-report-check",
                         "--skip-fresh-install-check"])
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

    ok, _out = run_step("peak_memory.py self-test",
                        [sys.executable, PEAK_MEMORY, "self-test"])
    if ok:
        print("EVAL global: PASS (peak_memory.py self-test)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_context.py self-test",
                        [sys.executable, PEAK_CONTEXT, "self-test"])
    if ok:
        print("EVAL global: PASS (peak_context.py self-test)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_research.py self-test",
                        [sys.executable, PEAK_RESEARCH, "self-test"])
    if ok:
        print("EVAL global: PASS (peak_research.py self-test)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_ship.py self-test",
                        [sys.executable, PEAK_SHIP, "self-test"])
    if ok:
        print("EVAL global: PASS (peak_ship.py self-test)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_rag.py self-test",
                        [sys.executable, PEAK_RAG, "self-test"])
    if ok:
        print("EVAL global: PASS (peak_rag.py self-test)")
    global_ok = global_ok and ok

    ok, _out = run_step(
        "peak_rag.py eval",
        [sys.executable, PEAK_RAG, "--root", ROOT, "eval",
         "--eval-set", RAG_EVAL_SET, "--docs", "docs"])
    if ok:
        print("EVAL global: PASS (peak_rag.py eval — 10/10 on docs/)")
    global_ok = global_ok and ok

    # Context metrics: the committed table must match what measure
    # produces now (measure is deterministic — no date in the file),
    # cover every skill on disk, and the top users are printed so a
    # bloated skill is visible. Over-budget is a GATE since Phase 13,
    # not a report: a skill over the 2,000-token full-load budget
    # fails the run unless it is listed in
    # scripts/context-budget-exceptions.json with its reason and its
    # measured token count — and an exception for a skill that is no
    # longer over budget, or whose recorded tokens no longer match
    # the measurement, fails too. The only exception is studio-help
    # (it lists the whole roster; see the eval-standards rule).
    metrics_path = os.path.join(ROOT, "scripts", "context-metrics.json")
    with tempfile.TemporaryDirectory(prefix="devpeak-context-") as tmp:
        fresh = os.path.join(tmp, "context-metrics.json")
        ok, _out = run_step(
            "peak_context.py measure",
            [sys.executable, PEAK_CONTEXT, "--root", ROOT, "measure",
             "--out", fresh])
        if not ok:
            global_ok = False
        elif not os.path.isfile(metrics_path):
            print("EVAL global: FAIL (scripts/context-metrics.json is "
                  "missing — run peak_context.py measure)")
            global_ok = False
        elif read_text(metrics_path) != read_text(fresh):
            print("EVAL global: FAIL (scripts/context-metrics.json is "
                  "stale — run peak_context.py measure and commit it)")
            global_ok = False
        else:
            data = json.loads(read_text(metrics_path))
            rows = sorted(data.get("skills", []),
                          key=lambda row: -row["full_tokens"])
            metrics_rows = rows
            on_disk = {d for d in os.listdir(CORE_SKILLS)
                       if os.path.isdir(os.path.join(CORE_SKILLS, d))}
            covered = {row["name"] for row in rows}
            if covered != on_disk:
                print("EVAL global: FAIL (context metrics cover %d "
                      "skills, %d on disk)"
                      % (len(covered), len(on_disk)))
                global_ok = False
            else:
                over = [row for row in rows if row["over_budget"]]
                print("EVAL global: PASS (context metrics cover all %d "
                      "skills; top: %s; %d over budget)"
                      % (len(rows),
                         ", ".join("%s %d" % (row["name"],
                                             row["full_tokens"])
                                   for row in rows[:5]),
                         len(over)))
                # Budget gate (Phase 13): over-budget skills fail
                # unless excepted, and exceptions must stay true.
                gate_ok = check_budget_gate(rows)
                global_ok = global_ok and gate_ok

    ok, _out = run_step("peak_shield.py --test-fixtures",
                        [sys.executable, PEAK_SHIELD, "--test-fixtures"])
    if ok:
        print("EVAL global: PASS (peak_shield.py --test-fixtures)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_shield.py --check-provenance",
                        [sys.executable, PEAK_SHIELD, "--check-provenance"])
    if ok:
        print("EVAL global: PASS (peak_shield.py --check-provenance)")
    global_ok = global_ok and ok

    # Security depth (Phase 11): the review tool's self-test, then the
    # full Shield + security review pass on all 12 examples. The
    # review runs the example servers, so it needs Node — the CI
    # workflow sets Node up before this step.
    ok, _out = run_step("peak_security.py self-test",
                        [sys.executable, PEAK_SECURITY, "self-test"])
    if ok:
        print("EVAL global: PASS (peak_security.py self-test)")
    global_ok = global_ok and ok

    ok, _out = run_step("peak_security.py review-all",
                        [sys.executable, PEAK_SECURITY, "review-all"])
    if ok:
        print("EVAL global: PASS (peak_security.py review-all — 12/12)")
    global_ok = global_ok and ok

    # Provenance coverage: every skill on disk has a complete row
    # (author, licence, golden run, static eval, harness limits).
    provenance_path = os.path.join(ROOT, "core", "shield", "PROVENANCE.md")
    if not os.path.isfile(provenance_path):
        print("EVAL global: FAIL (core/shield/PROVENANCE.md is missing)")
        global_ok = False
    else:
        rows = {}
        for line in read_text(provenance_path).splitlines():
            if not line.startswith("| "):
                continue
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if len(cells) == 6 and cells[0] not in ("Skill", "---"):
                rows[cells[0]] = cells
        on_disk = {d for d in os.listdir(CORE_SKILLS)
                   if os.path.isdir(os.path.join(CORE_SKILLS, d))}
        missing = sorted(on_disk - set(rows))
        empty = sorted(n for n, c in rows.items()
                       if any(not cell for cell in c))
        if missing:
            print("EVAL global: FAIL (provenance has no row for: %s)"
                  % ", ".join(missing))
            global_ok = False
        elif empty:
            print("EVAL global: FAIL (provenance rows with an empty "
                  "column: %s)" % ", ".join(empty))
            global_ok = False
        else:
            print("EVAL global: PASS (provenance covers all %d skills)"
                  % len(on_disk))

    # Template coverage (Phase 12): every section-12 group at its
    # target, every member present with when-to-use / when-not-to-use,
    # no template in two groups, no template in no group, total 180+.
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        from validate_data import TEMPLATE_GROUPS
        tpl_errors = []
        tpl_seen = {}
        tpl_total = 0
        for group, (target, members) in sorted(TEMPLATE_GROUPS.items()):
            if len(members) != target:
                tpl_errors.append(
                    "group %r lists %d for a target of %d"
                    % (group, len(members), target))
            for member in members:
                if member in tpl_seen:
                    tpl_errors.append(
                        "%s in two groups (%r, %r)"
                        % (member, tpl_seen[member], group))
                tpl_seen[member] = group
                tpl_total += 1
                path = os.path.join(ROOT, "core", "templates", member)
                if not os.path.isfile(path):
                    tpl_errors.append("%s is missing" % member)
                    continue
                text = read_text(path)
                if "When to use:" not in text:
                    tpl_errors.append("%s: no when-to-use note" % member)
                if "When not to use:" not in text:
                    tpl_errors.append("%s: no when-not-to-use note"
                                      % member)
        on_disk_tpl = {f for f in os.listdir(
            os.path.join(ROOT, "core", "templates"))
            if f.endswith(".md")}
        extra_tpl = sorted(on_disk_tpl - set(tpl_seen))
        if extra_tpl:
            tpl_errors.append("templates in no group: %s"
                              % ", ".join(extra_tpl))
        if tpl_total < 180:
            tpl_errors.append("templates total %d, below 180" % tpl_total)
        if tpl_errors:
            print("EVAL global: FAIL (template coverage — %s)"
                  % "; ".join(tpl_errors))
            global_ok = False
        else:
            print("EVAL global: PASS (template coverage — %d templates "
                  "in %d groups, all at target)"
                  % (tpl_total, len(TEMPLATE_GROUPS)))
    except Exception as exc:  # noqa: BLE001 — a broken import is a fail
        print("EVAL global: FAIL (template coverage could not run: %s)"
              % exc)
        global_ok = False

    # Golden-run matrix (Phase 13): every skill x every harness.
    # The views are fresh here — sync ran as a global above — so the
    # parity check reads what the harness would actually receive.
    matrix_ok = run_matrix(skill_results, metrics_rows)

    # Published report (Phase 13): regenerate from the matrix just
    # written and the last studio-tests run. A refusal (no
    # studio-tests run yet, or matrix and tests from different
    # commits) warns but does not fail the evals — the standalone
    # report check in CI catches a stale report. When the report
    # was regenerated, it is verified here with --check before the
    # run exits, so a run never claims green with a report that
    # does not match the run it just made.
    report_check_ok = True
    report_ok, _out = run_step(
        "eval_report.py",
        [sys.executable, os.path.join(ROOT, "scripts", "eval_report.py")])
    if report_ok:
        print("EVAL report: regenerated docs/EVAL-REPORT.md")
        check_ok, _out = run_step(
            "eval_report.py --check",
            [sys.executable, os.path.join(ROOT, "scripts",
                                          "eval_report.py"), "--check"])
        if check_ok:
            print("EVAL report: PASS (matches the latest runs)")
        else:
            print("EVAL report: FAIL (regenerated report does not "
                  "match a fresh render)")
            report_check_ok = False
    else:
        print("EVAL report: could not regenerate (run "
              "studio-tests/run_tests.py on this commit, then "
              "scripts/eval_report.py)")

    print("EVALS: %d/%d skills passed" % (passed, total))
    if failures:
        print("EVALS: failing skills: %s" % ", ".join(failures))

    # --- commands: same treatment as skills, plus index coverage ---
    cmd_passed = 0
    cmd_total = 0
    cmd_failures = []
    if os.path.isdir(CORE_COMMANDS):
        for name in sorted(os.listdir(CORE_COMMANDS)):
            if not name.endswith(".md") or name == "INDEX.md":
                continue
            cmd_total += 1
            stem = name[:-3]
            cost, reasons = check_command(stem)
            if reasons:
                print("EVAL cmd:%s: FAIL (cost: %s) — %s"
                      % (stem, cost, "; ".join(reasons)))
                cmd_failures.append(stem)
            else:
                cmd_passed += 1
                print("EVAL cmd:%s: PASS (cost: %s)" % (stem, cost))
    print("EVALS: %d/%d commands passed" % (cmd_passed, cmd_total))
    if cmd_failures:
        print("EVALS: failing commands: %s" % ", ".join(cmd_failures))

    # The quick reference must list every command on disk, and the
    # index must too (validate_core.py checks the index; the eval
    # checks the quick reference, which lives outside core/).
    quick_ref = os.path.join(ROOT, "docs", "COMMANDS.md")
    if os.path.isdir(CORE_COMMANDS) and cmd_total:
        on_disk = {f[:-3] for f in os.listdir(CORE_COMMANDS)
                   if f.endswith(".md") and f != "INDEX.md"}
        if not os.path.isfile(quick_ref):
            print("EVAL global: FAIL (docs/COMMANDS.md is missing)")
            global_ok = False
        else:
            listed = set(re.findall(r"(?m)^- `/([A-Za-z0-9][A-Za-z0-9\-]*)`",
                                    read_text(quick_ref)))
            if listed != on_disk:
                print("EVAL global: FAIL (docs/COMMANDS.md lists %d "
                      "commands, %d on disk; missing=%s extra=%s)"
                      % (len(listed), len(on_disk),
                         sorted(on_disk - listed), sorted(listed - on_disk)))
                global_ok = False
            else:
                print("EVAL global: PASS (docs/COMMANDS.md lists all "
                      "%d commands)" % len(on_disk))

    if not global_ok:
        print("EVALS: global checks failed (see EVAL global lines above)")
    if not matrix_ok:
        print("EVALS: matrix cells failed (see EVAL matrix line above)")
    if not report_check_ok:
        print("EVALS: report check failed (see EVAL report line above)")
    return 0 if (passed == total and global_ok and matrix_ok
                 and report_check_ok
                 and cmd_passed == cmd_total) else 1


if __name__ == "__main__":
    sys.exit(main())
