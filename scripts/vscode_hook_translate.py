#!/usr/bin/env python3
"""Translate a VS Code / Copilot preToolUse hook event into the
DevPeak studio-check hook's --qoder-hook shape, and the answer
back into Copilot's permissionDecision JSON (Wave 2, VS Code /
Copilot adapter).

Copilot calls the hook with one JSON event on stdin and reads one
JSON object on stdout: {"permissionDecision": "allow" | "deny" |
"ask", "permissionDecisionReason": "..."} — the reason is required
when the decision is deny, and {} means no decision. Copilot hooks
are fail-closed on errors: a crash or non-zero exit denies the
tool call even when stdout says allow — so this translator ALWAYS
exits 0 and prints exactly one JSON object, failing open on engine
errors, timeouts and malformed input. Diagnostics go to stderr
only (stdout is parsed as one JSON document).

Two event shapes arrive (Copilot hooks reference, 2026-12-01):
- PascalCase PreToolUse: snake_case fields (hook_event_name,
  session_id, timestamp, cwd, tool_name, tool_input); tool_name is
  the Claude name (Write, Edit, Bash, ...).
- camelCase preToolUse: camelCase fields (hookEventName, sessionId,
  timestamp, cwd, toolName, toolInput); toolName is the runtime
  name (create, edit, bash, ...) and the target field is filePath.

Both are normalised to the hook's --qoder-hook event: Claude tool
names through the reference's runtime -> Claude table, the target
as file_path, Edit's old_string/new_string in either spelling.
Only Write/Edit reach the hook; every other tool answers {} without
invoking it. The exact Copilot create/edit argument field names are
NOT in the reference (tool_input is only "Tool arguments") — marked
VERIFY AT BUILD TIME; the translator accepts file_path, path and
filePath, and old_string/new_string in either case.

Stdlib only. Usage (wired by .github/hooks/devpeak.json):
    python3 scripts/vscode_hook_translate.py
"""

import json
import os
import subprocess
import sys

# The studio-check hook, resolved from this script's own location
# (scripts/ -> repo root -> core/hooks/), so the translator works
# from any working directory — the hook is run from the studio
# repo, not from the project the event came from.
HOOK = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "core", "hooks", "studio-check.py")

# Copilot hooks reference, 2026-12-01: runtime tool name -> Claude
# tool name. PascalCase PreToolUse applies Claude's matcher
# semantics, so the hook config matches on the Claude names
# (Write|Edit) and the translator maps runtime names here.
RUNTIME_TO_CLAUDE = {
    "bash": "Bash",
    "powershell": "Bash",
    "view": "Read",
    "create": "Write",
    "edit": "Edit",
    "str_replace_editor": "Edit",
    "apply_patch": "Edit",
    "grep": "Grep",
    "rg": "Grep",
    "glob": "Glob",
    "web_fetch": "WebFetch",
    "web_search": "WebSearch",
    "ask_user": "AskUserQuestion",
    "update_todo": "TodoWrite",
    "task": "Agent",
}

# Claude tool names arrive already normalised (PascalCase events).
CLAUDE_NAMES = set(RUNTIME_TO_CLAUDE.values()) | {"Task"}

# The hook's own timeout is 30 s (see .github/hooks/devpeak.json);
# the translator must answer inside it, so the engine call is
# capped below that.
HOOK_TIMEOUT_S = 25


def _pick(mapping, *keys):
    """First present key's value, or None."""
    for key in keys:
        if key in mapping:
            return mapping[key]
    return None


def _normalise_event(event):
    """One Copilot preToolUse event -> (tool_name, tool_input, cwd),
    or None when unusable (the caller allows)."""
    if not isinstance(event, dict):
        return None
    tool_name = _pick(event, "tool_name", "toolName")
    tool_input = _pick(event, "tool_input", "toolInput")
    if isinstance(tool_input, str):
        # The reference says tool_input is "parsed from JSON string
        # when possible" — sometimes it arrives as a string.
        try:
            tool_input = json.loads(tool_input)
        except ValueError:
            return None
    if not isinstance(tool_input, dict):
        return None
    if not isinstance(tool_name, str) or not tool_name:
        return None
    if tool_name in CLAUDE_NAMES:
        claude_name = tool_name
    else:
        claude_name = RUNTIME_TO_CLAUDE.get(tool_name.lower())
        if claude_name is None:
            # Unknown tool: pass the name through — the hook only
            # acts on Write/Edit and allows everything else.
            claude_name = tool_name
    cwd = _pick(event, "cwd") or os.getcwd()
    normalised_input = {}
    path = _pick(tool_input, "file_path", "path", "filePath")
    if path is not None:
        if not isinstance(path, str):
            return None
        if not os.path.isabs(path):
            path = os.path.join(cwd, path)
        normalised_input["file_path"] = path
    content = tool_input.get("content")
    if content is not None:
        normalised_input["content"] = content
    old = _pick(tool_input, "old_string", "oldString")
    if old is not None:
        normalised_input["old_string"] = old
    new = _pick(tool_input, "new_string", "newString")
    if new is not None:
        normalised_input["new_string"] = new
    return claude_name, normalised_input, cwd


def _run_hook(event):
    """Feed one --qoder-hook event to the hook engine.

    Returns (blocked, reason): blocked True only when the hook
    exits 2 with a reason on stderr. Any other exit, a missing
    hook file, a timeout or a crash means allow (fail open)."""
    if not os.path.isfile(HOOK):
        print("vscode_hook_translate: hook not found at %s; allowing"
              % HOOK, file=sys.stderr)
        return False, None
    try:
        proc = subprocess.run(
            [sys.executable, HOOK, "--qoder-hook"],
            input=json.dumps(event), capture_output=True, text=True,
            timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as exc:
        print("vscode_hook_translate: hook call failed (%s); allowing"
              % exc, file=sys.stderr)
        return False, None
    if proc.returncode != 2:
        return False, None
    reason = proc.stderr.strip()
    if not reason:
        reason = ("DevPeak studio-check blocked this write — no reason "
                  "given; remove any secret and use an env variable")
    return True, reason


def _answer(decision):
    """Print exactly one JSON object on stdout, nothing else."""
    print(json.dumps(decision))


def main():
    try:
        raw = sys.stdin.read()
    except OSError as exc:
        print("vscode_hook_translate: cannot read stdin (%s); allowing"
              % exc, file=sys.stderr)
        _answer({})
        return 0
    try:
        event = json.loads(raw)
    except ValueError:
        print("vscode_hook_translate: non-JSON stdin; allowing",
              file=sys.stderr)
        _answer({})
        return 0
    parsed = _normalise_event(event)
    if parsed is None:
        _answer({})
        return 0
    tool_name, tool_input, cwd = parsed
    if tool_name not in ("Write", "Edit"):
        # Not a write: no decision — the hook is never invoked.
        _answer({})
        return 0
    if "file_path" not in tool_input:
        # No target to check: nothing the hook could block.
        _answer({})
        return 0
    qoder_event = {
        "session_id": _pick(event, "session_id", "sessionId")
        or "vscode-translate",
        "cwd": cwd,
        "hook_event_name": "PreToolUse",
        "tool_name": tool_name,
        "tool_input": tool_input,
    }
    blocked, reason = _run_hook(qoder_event)
    if not blocked:
        _answer({})
        return 0
    _answer({"permissionDecision": "deny",
             "permissionDecisionReason": reason})
    return 0


if __name__ == "__main__":
    sys.exit(main())
