#!/usr/bin/env python3
"""The golden-run matrix (Phase 13) — one parity row per skill per harness.

Split out of scripts/run_evals.py in Harness Wave 1 (Qoder): that
file had grown to 999 lines and the studio-check hook warns over
1,000, so the matrix lives here now and run_evals.py imports it.
Nothing about the matrix changed in the move except the Qoder
column; Wave 1 (Kimi Code) adds the sixth column the same way,
and Wave 1 (Zed) adds the seventh, and Wave 2 (VS Code / Copilot) adds the eighth,
and Wave 2 (Qwen Code) adds the ninth, and Wave 2 (Trae) adds the tenth,
and Wave 2 (Kiro) adds the eleventh, and Wave 3 (CodeBuddy) adds
the twelfth, and Wave 3 (Grok) adds the thirteenth, and Wave 3
(OpenClaw) adds the fourteenth, and Wave 3 (Pi) adds the
fifteenth, and Wave 3 (Adal) adds the sixteenth, and Wave 3
(Hermes) adds the seventeenth.

For every skill, each cell proves the skill reaches that harness's
generated view intact (the view file is the core file with the
generated header prepended — for Gemini CLI, Qoder CLI, Kimi
Code CLI, Zed, VS Code / Copilot, Qwen Code CLI and Trae the
marker is a YAML comment inside the
frontmatter, see sync_harnesses.py: with_yaml_comment_marker).
The cells are labelled "mode": "simulated" everywhere: a parity
check, not a live harness run — live runs are proved separately
(Gemini CLI ran its golden run on the real model 2026-12-01,
PASS; Kimi Code CLI ran its golden run via LLMSwitch +
Step-5-Preview 2026-12-01, PASS — harness mechanics, not the
Kimi model; Codex CLI ran its golden run logged in 2026-12-02,
loop complete, release BLOCKED by the review; Qwen Code CLI ran
its golden run via LLMSwitch + Step-5-Preview 2026-12-01–02,
loop complete, release NOT green — the review returned NEEDS
CHANGES with 1 blocking finding; Qoder CLI 1.1.103
is installed but not logged in, Claude Code and Antigravity CLIs
are absent, Zed 1.30.2 is installed and runs headless under
Xvfb but no model is configured — its golden run is blocked on
a Zed plan or an Anthropic key — and Trae is not installed and
has no individual-plan headless path, so its golden run is
blocked on Sir's go to install the IDE plus a Trae account
sign-in, and Kiro CLI 3.8.1 ran its golden run logged in
2026-12-02, loop complete, release NOT green — and CodeBuddy
CLI is not installed, so its golden run is blocked on Sir's go
to install it plus a CodeBuddy sign-in, and Grok CLI is not
installed either, so its golden run is blocked on Sir's go to
install it plus a Grok sign-in, and OpenClaw is not installed
either, so its golden run is blocked on Sir's go to install it
plus a provider API key, and Pi CLI is not installed either,
so its golden run is blocked on Sir's go to install it plus a
/login sign-in or provider env vars, and Adal CLI is not
installed either, so its golden run is blocked on Sir's go to
install it (the native installer from the AdaL site — the npm
package is NOT a live route, its own description says AdaL is
no longer distributed through npm) plus a browser sign-in on
first run or /byoak keys, and Hermes CLI is not installed
either, so its golden run is blocked on Sir's go to install it
(the POSIX source installer from the Hermes site — there is no
npm package and no PyPI route in the official install guide)
plus a Nous Portal sign-in (`hermes setup --portal`) or
provider API keys in ~/.hermes/.env).

Stdlib only.
"""

import json
import os
import subprocess
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE_SKILLS = os.path.join(ROOT, "core", "skills")


def read_text(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


# ---------------------------------------------------------------------------
# Golden-run matrix (Phase 13)
# ---------------------------------------------------------------------------

# The seventeen harnesses and where each one's skill view lives.
# Codex and Antigravity share the .agents view; Codex additionally
# lists the skill in .codex-plugin/plugin.json, which is what makes
# its row a Codex row. Gemini CLI has its own .gemini/skills/ copy:
# the shared .agents/ files start with the HTML generated header,
# and Gemini CLI parses frontmatter with a regex anchored at the
# start of the file, so it would discover none of them — the copy
# is the core file with the marker as a YAML comment inside the
# frontmatter (see sync_harnesses.py: with_yaml_comment_marker).
# Qoder CLI has its own .qoder/skills/ copy for the same reason:
# it does not parse frontmatter past a leading HTML comment
# either (verified 2026-12-01 with the installed CLI 1.1.103 —
# a skill with the HTML header is discovered with the comment
# as its description, and an agent file with it fails to load).
# The Qoder copy carries the same YAML-comment marker.
# Kimi Code CLI has its own .kimi-code/skills/ copy for the same
# reason, on the same treatment: its frontmatter parsing against
# a leading HTML comment is unverified (no CLI on this machine),
# so the copy carries the YAML-comment marker until the real CLI
# can prove otherwise.
# Zed has its own .zed/skills/ copy for the same reason — but for
# Zed it is PROVED, not assumed: Zed's own loader
# (crates/agent_skills/agent_skills.rs, extract_frontmatter)
# requires the file to start with `---`, and the shared .agents/
# copies start with the HTML generated header, so Zed rejects
# every one of the 316 outright. The .zed copy carries the same
# YAML-comment marker. Zed loads skills only from
# <worktree>/.agents/skills/ and ~/.agents/skills/, so the copy
# is an install source (`cp -r .zed/skills/* ~/.agents/skills/`),
# not a live directory.
# VS Code / Copilot has its own .github/skills/ copy on the same
# treatment: its frontmatter parsing against a leading HTML comment
# is unverified (no CLI on this machine), so the copy carries the
# YAML-comment marker until the real CLI can prove otherwise.
# Qwen Code CLI has its own .qwen/skills/ copy for the same
# reason, on the same treatment — but proved, not assumed: its
# frontmatter parser is a regex anchored at the start of the file
# (packages/core/src/skills/skill-load.ts, parseSkillContent),
# so a leading HTML comment throws "Invalid format: missing YAML
# frontmatter" and the skill is silently undiscovered.
# Trae has its own .trae/skills/ copy for the same reason: the
# skills doc (docs.trae.ai/ide/skills) shows SKILL.md starting
# with `---` frontmatter carrying name: + description:, so the
# shared .agents/ copy (leading HTML comment) would fail the
# frontmatter parse. The .trae copy carries the same
# YAML-comment marker.
# Kiro has its own .kiro/skills/ copy for the same reason: the
# skills doc (kiro.dev/docs/skills/) shows SKILL.md starting with
# `---` frontmatter carrying name: + description:, so the shared
# .agents/ copy (leading HTML comment) would fail the
# frontmatter parse. The .kiro copy carries the same
# YAML-comment marker. (Kiro CLI 3.7.1+ also reads
# .agents/skills/, but .kiro/skills/ wins on clash.)
# CodeBuddy has its own .codebuddy/skills/ copy for the same
# reason: the skills doc (codebuddy.cn/docs/cli/skills/) shows
# SKILL.md starting with `---` frontmatter carrying name: +
# description:, so the shared .agents/ copy (leading HTML
# comment) would fail the frontmatter parse. The .codebuddy copy
# carries the same YAML-comment marker.
# Grok has its own .grok/skills/ copy for the same reason: the
# skills doc (docs.grok.com/build/features/
# skills-plugins-marketplaces) shows SKILL.md starting with
# `---` frontmatter carrying name: + description:, so the shared
# .agents/ copy (leading HTML comment) would fail the
# frontmatter parse. The .grok copy carries the same YAML-comment
# marker. (Grok accepts `model`, `effort`, `license` and
# `compatibility` in a SKILL.md and does not apply them — the
# core skill files carry none of those.)
# OpenClaw has its own skills/ copy for the same reason: the
# skill docs (openclaw.cc/en/tools/skills, clawdocs.org/guides/
# skill-development) show SKILL.md starting with `---`
# frontmatter carrying name: + description: on line 1, with
# single-line frontmatter keys only, so the shared .agents/
# copy (leading HTML comment) would fail the frontmatter parse
# and be silently undiscovered. The skills/ copy carries the
# same YAML-comment marker. It lives at the repo root (the
# workspace skill root, highest precedence — above
# <workspace>/.agents/skills), not under a dot-dir, so the
# HARNESS_VIEWS entry is plain "skills". (OpenClaw has no
# agent, command or rule file surface — only the skills view
# is in the matrix; see adapters/openclaw/adapter.yaml.)
# Pi has its own .pi/skills/ copy for the same reason: the
# skills doc (docs.pi.dev/latest/skills) shows SKILL.md
# starting with `---` frontmatter carrying name: +
# description: (description is REQUIRED — files without it
# are not loaded), so the shared .agents/ copy (leading HTML
# comment) would fail the frontmatter parse and be silently
# undiscovered. The .pi copy carries the same YAML-comment
# marker. (Pi descriptions are capped at 1024 chars; the
# longest core description was measured at 227 chars during
# the Pi landing, so nothing is trimmed.)
# Adal has its own .adal/skills/ copy for the same reason:
# AdaL skills are "compatible with Claude Code skills" —
# "You can use any Claude Code skill repository with AdaL"
# (skills doc: docs.sylph.ai/customize/plugins-and-skills),
# and every Claude Code skill file carries `---` frontmatter
# with name: + description:, so the shared .agents/ copy
# (leading HTML comment) would fail the frontmatter parse
# and be silently undiscovered. The .adal copy carries the
# same YAML-comment marker. OPEN ITEM: the skills doc's own
# example omits the `---` fences — the `---` shape is used
# here on the Claude Code compatibility evidence (see
# adapters/adal/adapter.yaml); if the real CLI rejects it,
# the view must be rebuilt to the doc's bare shape. (AdaL
# loads skills from ~/.adal/skills/, .adal/skills/ and
# ~/.adal/plugin-cache/ — NOT from .agents/skills/ — so its
# own copies are required, not optional. No description
# length cap is documented for AdaL skills; the longest core
# description was measured at 227 chars during the Adal
# landing, 0 of 316 over any cap Pi's 1024-char cap would
# impose.)
# Hermes has its own .hermes/skills/ copy for the same
# reason: Hermes skills are SKILL.md files starting with
# `---` frontmatter carrying name: + description: (skills
# doc: hermes-agent.nousresearch.com/docs/user-guide/
# features/skills, "SKILL.md Format" — name: +
# description: are the only two required fields), and the
# loader's validator requires `---` as the first bytes
# (tools/skill_manager_tool.py::_validate_frontmatter), so
# the shared .agents/ copy (leading HTML comment) would
# fail the frontmatter parse and be silently undiscovered.
# The .hermes copy carries the same YAML-comment marker.
# The view is FLAT (.hermes/skills/<name>/SKILL.md) — the
# skills doc's "Project-Local Skills" lists the project
# dirs with NO required category level (skills are
# addressed by relative path; a category folder is
# optional nesting) and the core skills carry no category
# field. (Hermes loads project skills from
# .hermes/skills/ (highest precedence) and .agents/skills/
# — NOT from .agents/skills/ as a Hermes view, so its own
# copies are required, not optional. Description ceiling
# is 1024 chars (the ≤60-char rule is the house authoring
# standard, NOT the loader cap); the longest core
# description was measured at 227 chars during the Hermes
# landing, 0 of 316 over 1024. Full SKILL.md cap is
# 100,000 chars; the largest core skill file was measured
# at 60,379 bytes during the Hermes landing, 0 of 316
# over the cap. Project skills need one `hermes skills
# trust` in the repo before they load — see
# adapters/hermes/adapter.yaml.)
# Kilo Code has its own .kilo/skills/ copy for the same
# reason: Kilo implements Agent Skills natively (SKILL.md
# with YAML frontmatter + Markdown body; name: required,
# max 64 chars, must match the parent directory name;
# description: required, max 1024 chars), and its
# frontmatter parse needs `---` on line 1, so the shared
# .agents/ copy (leading HTML comment) would fail the
# frontmatter parse and be silently undiscovered. PROVED
# 2026-12-03 with the installed 7.8.40: `kilo debug skill`
# in the repo listed 0 of the 316 core skills from the
# shared copies (only the builtin kilo-config skill); a
# discriminating probe in a scratch project then showed a
# .agents/skills/ copy WITH the HTML header is NOT
# discovered, the same skill with the header stripped IS
# discovered, and a .kilo/skills/ copy with the
# YAML-comment marker IS discovered. The .kilo copy
# carries the same YAML-comment marker. (Kilo DOES scan
# project .agents/skills/ — the location is not the
# problem, the header is. Description ceiling is 1024
# chars; the longest core description was measured at 156
# chars during the Kilo landing, 0 of 316 over the cap.
# Largest core skill file 60,379 bytes. No discovery cap
# is documented — `kilo debug skill` in the repo lists
# 317 entries: the 316 project skills + the builtin
# kilo-config skill. See adapters/kilocode/adapter.yaml.)
HARNESS_VIEWS = {
    "claude-code": os.path.join(".claude", "skills"),
    "codex": os.path.join(".agents", "skills"),
    "antigravity": os.path.join(".agents", "skills"),
    "gemini-cli": os.path.join(".gemini", "skills"),
    "qoder": os.path.join(".qoder", "skills"),
    "kimi-code": os.path.join(".kimi-code", "skills"),
    "zed": os.path.join(".zed", "skills"),
    "vscode": os.path.join(".github", "skills"),
    "qwen-code": os.path.join(".qwen", "skills"),
    "trae": os.path.join(".trae", "skills"),
    "kiro": os.path.join(".kiro", "skills"),
    "codebuddy": os.path.join(".codebuddy", "skills"),
    "grok": os.path.join(".grok", "skills"),
    "openclaw": os.path.join("skills"),
    "pi": os.path.join(".pi", "skills"),
    "adal": os.path.join(".adal", "skills"),
    "hermes": os.path.join(".hermes", "skills"),
    "kilocode": os.path.join(".kilo", "skills"),
}
HARNESSES = ("claude-code", "codex", "antigravity", "gemini-cli",
             "qoder", "kimi-code", "zed", "vscode", "qwen-code",
             "trae", "kiro", "codebuddy", "grok", "openclaw", "pi",
             "adal", "hermes", "kilocode")
GENERATED_HEADER = ("<!-- DO NOT EDIT — generated by "
                    "scripts/sync_harnesses.py from core/ -->")
# Marker inside Gemini CLI, Qoder CLI, Kimi Code CLI, Zed, VS Code /
# Copilot, Qwen Code CLI, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal and Hermes files (a YAML comment in the
# frontmatter). Must match sync_harnesses.py:
# GENERATED_YAML_COMMENT.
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


def yaml_marker_expected(core_text):
    """The .gemini/skills/, .qoder/skills/, .kimi-code/skills/,
    .zed/skills/, .github/skills/, .qwen/skills/, .trae/skills/,
    .kiro/skills/, .codebuddy/skills/, .grok/skills/,
    .pi/skills/, .adal/skills/, .hermes/skills/ or skills/ copy of a core skill file: the core text with the
    generated marker as a YAML comment after the opening `---` line.
    Must match sync's with_yaml_comment_marker exactly (test_sync.py
    asserts the two agree).
    """
    lines = core_text.split("\n")
    if lines and lines[0].strip() == "---":
        lines.insert(1, GEMINI_MARKER)
        return "\n".join(lines)
    return GEMINI_MARKER + "\n" + core_text


def gemini_expected(core_text):
    """Backwards-compatible alias: the Gemini view was the first
    to need the YAML-comment marker; Qoder, Kimi Code, Zed, VS Code /
    Copilot, Qwen Code, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal and Hermes need the same one.
    """
    return yaml_marker_expected(core_text)


def check_harness_parity(name, core_text):
    """One parity row per harness for skill `name`.

    The generated view file must be the core file with the generated
    header prepended (exactly what sync writes) — the Gemini CLI,
    Qoder CLI, Kimi Code CLI, Zed, VS Code / Copilot, Qwen Code CLI,
    Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal and Hermes copies carry the marker as a YAML comment instead
    (see yaml_marker_expected). Codex additionally
    requires the skill to be listed in .codex-plugin/plugin.json.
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
        want = (yaml_marker_expected(core_text)
                if harness in ("gemini-cli", "qoder", "kimi-code", "zed",
                               "vscode", "qwen-code", "trae", "kiro",
                               "codebuddy", "grok", "openclaw", "pi",
                               "adal", "hermes", "kilocode")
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
                 "matches core). No live harness was run for these "
                 "cells — they are parity checks, not runs. Live runs "
                 "are proved separately: Gemini CLI ran its golden "
                 "run on the real model (API key, 2026-12-01, PASS); "
                 "Kimi Code CLI ran its golden run via LLMSwitch + "
                 "Step-5-Preview (2026-12-01, PASS — harness "
                 "mechanics, not the Kimi model); Codex CLI ran its "
                 "golden run logged in (2026-12-02, loop complete, "
                 "release BLOCKED by the review). Qoder CLI 1.1.103 "
                 "is installed but not logged in, Claude Code and "
                 "Antigravity CLIs are absent, and Zed 1.30.2 is "
                 "installed and runs headless under Xvfb but no model "
                 "is configured — its golden run is blocked on a Zed "
                 "plan or an Anthropic key; VS Code and the Copilot "
                 "CLI are not installed at all, and the VS Code "
                 "golden run also needs a GitHub login with a "
                 "Copilot subscription."),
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
