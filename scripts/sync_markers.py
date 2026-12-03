"""Frontmatter marker + model-tier transforms for the sync split.

Split out of scripts/sync_harnesses.py (2026-12-02). Moved verbatim
except for the module docstring and imports.

Stdlib only.
"""

import re

from sync_common import GENERATED_YAML_COMMENT


def with_yaml_comment_marker(text):
    """Insert the generated marker as a YAML comment after the opening
    `---` line of a core file, for Gemini CLI, Qoder CLI, Kimi Code
    CLI, Zed, VS Code / Copilot, Qwen Code CLI, Trae, Kiro,
    CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes and Kilo Code
    views. See
    GENERATED_YAML_COMMENT: the file must still start with `---`."""
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        lines.insert(1, GENERATED_YAML_COMMENT)
        return "\n".join(lines)
    return GENERATED_YAML_COMMENT + "\n" + text


def with_gemini_marker(text):
    """Backwards-compatible alias: the Gemini view was the first to
    need the YAML-comment marker; Qoder, Kimi Code, Zed, VS Code /
    Copilot, Qwen Code, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi,
    Adal, Hermes and Kilo Code need
    the same one."""
    return with_yaml_comment_marker(text)


def replace_model_tier(text, model):
    """Replace the `model_tier:` line in frontmatter with `model: <model>`."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return text
    for i in range(1, len(lines)):
        stripped = lines[i].strip()
        if stripped == "---":
            break
        if re.match(r"model_tier\s*:", stripped):
            lines[i] = "model: " + model
            break
    return "\n".join(lines)


def add_kiro_resources(text):
    """Insert the Kiro agent `resources:` block after the `model:` line.

    Kiro custom agents do NOT auto-include steering files or skills
    (kiro.dev/docs/custom-agents/) — a generated agent with no
    resources: would run with neither the studio's rules nor its
    skills. The block names the exact URIs from Kiro's own agent
    docs: file://.kiro/steering/**/*.md for the rules and skill://
    .kiro/skills/**/SKILL.md for the skills. Known limit: Kiro
    stops loading resources at 32 files / 100,000 characters — with
    35 steering files the glob may stop short; the exact runtime
    cutoff is unverified here (see adapters/kiro/adapter.yaml).
    Inserted after model: so the frontmatter keeps its order
    (name, description, model, resources); a file with no model:
    line is left untouched."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return text
    for i in range(1, len(lines)):
        stripped = lines[i].strip()
        if stripped == "---":
            break
        if re.match(r"model\s*:", stripped):
            insert = ["resources:",
                      "  - file://.kiro/steering/**/*.md",
                      "  - skill://.kiro/skills/**/SKILL.md"]
            lines[i + 1:i + 1] = insert
            break
    return "\n".join(lines)
