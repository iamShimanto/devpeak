#!/usr/bin/env python3
"""Translate a CodeBuddy PreToolUse hook event into the DevPeak
studio-check hook's --qoder-hook shape, and the exit code straight
back (Wave 3, CodeBuddy adapter).

CodeBuddy calls the hook with one JSON event on stdin
(workbuddy.ai/docs/cli/hooks, "Hook Input" + "Hook Output",
checked 2026-12-02). The PreToolUse example shows Write's input
as {"hook_event_name": "PreToolUse", "cwd": ...,
"session_id": ..., "tool_name": "Write", "tool_input":
{"file_path": ..., "content": ...}} — the content field is
`content`, like Claude Code's. Edit's input fields are NOT
documented (the reference shows only Write's example), so the
translator accepts all five spellings — old_string/new_string,
old_str/new_str, old_text/new_text, oldStr/newStr,
oldText/newText — and normalises the first pair found, the Kiro
precedent. A command action that exits 2 BLOCKS the tool call
(the exit-code table's PreToolUse row — message from stdout JSON
reason/stopReason or plain text, stderr only as fallback), exit
0 allows, any other exit is a non-blocking error — so this
translator passes the hook engine's exit code through (2 blocks
with the reason on stderr, 0 allows) and prints nothing on
stdout itself.

CodeBuddy's write tools (the matcher "Write|Edit" is a regex
over tool names, case-sensitive — "Write" matches Write and
NotebookWrite, "Edit" matches Edit and NotebookEdit): Write
carries the new content, Edit carries the old and new text
applied in memory first. NotebookWrite / NotebookEdit input
shapes are NOT documented either — the translator checks them
only when they carry a string content (Write) or an old+new
pair (Edit), and allows them otherwise, rather than failing
open on a shape it cannot read or blocking on a guess. Only
write tools reach the hook (the hook file's matcher is
Write|Edit); read, shell, web, subagent and MCP tools never
invoke it. The translator is fail-open by design: a missing
hook file, a timeout, a crash or malformed input exits 0
(CodeBuddy treats any non-2 exit as allow for PreToolUse).
Diagnostics go to stderr only.

Stdlib only. Usage (wired by .codebuddy/settings.json):
    python3 "$CODEBUDDY_PROJECT_DIR"/scripts/codebuddy_hook_translate.py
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

# CodeBuddy tool name -> hook dispatch name. Write carries the
# proposed content; Edit carries the old and new text.
# NotebookWrite / NotebookEdit are the notebook variants the
# "Write|Edit" matcher also catches (the matcher is a regex over
# tool names — "Write" matches any name containing it); their
# input shapes are undocumented, so they are checked only when
# they carry checkable content (see _normalise_event).
CODEBUDDY_TO_HOOK = {
    "Write": "Write",
    "NotebookWrite": "Write",
    "Edit": "Edit",
    "NotebookEdit": "Edit",
}

# The hook's own timeout is 30 s (see
# .codebuddy/settings.json); the translator must answer inside
# it, so the engine call is capped below that.
HOOK_TIMEOUT_S = 25


def _pick(mapping, *keys):
    """First present key's value, or None."""
    for key in keys:
        if key in mapping:
            return mapping[key]
    return None


def _normalise_event(event):
    """One CodeBuddy PreToolUse event -> (hook_name, tool_input, cwd),
    or None when unusable (the caller allows). hook_name is the
    --qoder-hook dispatch name (Write/Edit), not the CodeBuddy tool
    name."""
    if not isinstance(event, dict):
        return None
    tool_name = event.get("tool_name")
    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict):
        return None
    if not isinstance(tool_name, str) or not tool_name:
        return None
    hook_name = CODEBUDDY_TO_HOOK.get(tool_name)
    if hook_name is None:
        # Not a write the hook checks (read, shell, web, subagent,
        # MCP tools): nothing to block.
        return None
    cwd = event.get("cwd") or os.getcwd()
    normalised_input = {}
    path = _pick(tool_input, "file_path", "path")
    if path is not None:
        if not isinstance(path, str):
            return None
        if not os.path.isabs(path):
            path = os.path.join(cwd, path)
        normalised_input["file_path"] = path
    if hook_name == "Write":
        # Documented shape (hooks reference PreToolUse example):
        # content rides in `content`; `text` stays as a fallback
        # for callers that send it that way.
        content = _pick(tool_input, "content", "text")
        if content is not None:
            normalised_input["content"] = content
    else:
        old = _pick(tool_input, "old_string", "old_str", "old_text",
                    "oldStr", "oldText")
        if old is not None:
            normalised_input["old_string"] = old
        new = _pick(tool_input, "new_string", "new_str", "new_text",
                    "newStr", "newText")
        if new is not None:
            normalised_input["new_string"] = new
    return hook_name, normalised_input, cwd


def _run_hook(event):
    """Feed one --qoder-hook event to the hook engine.

    Returns (blocked, reason): blocked True only when the hook
    exits 2 with a reason on stderr. Any other exit, a missing
    hook file, a timeout or a crash means allow (fail open)."""
    if not os.path.isfile(HOOK):
        print("codebuddy_hook_translate: hook not found at %s; allowing"
              % HOOK, file=sys.stderr)
        return False, None
    try:
        proc = subprocess.run(
            [sys.executable, HOOK, "--qoder-hook"],
            input=json.dumps(event), capture_output=True, text=True,
            timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as exc:
        print("codebuddy_hook_translate: hook call failed (%s); allowing"
              % exc, file=sys.stderr)
        return False, None
    if proc.returncode != 2:
        return False, None
    reason = proc.stderr.strip()
    if not reason:
        reason = ("DevPeak studio-check blocked this write — no reason "
                  "given; remove any secret and use an env variable")
    return True, reason


def main():
    try:
        raw = sys.stdin.read()
    except OSError as exc:
        print("codebuddy_hook_translate: cannot read stdin (%s); allowing"
              % exc, file=sys.stderr)
        return 0
    try:
        event = json.loads(raw)
    except ValueError:
        print("codebuddy_hook_translate: non-JSON stdin; allowing",
              file=sys.stderr)
        return 0
    parsed = _normalise_event(event)
    if parsed is None:
        return 0
    hook_name, tool_input, cwd = parsed
    if "file_path" not in tool_input:
        # No target to check: nothing the hook could block.
        return 0
    if hook_name == "Write" and "content" not in tool_input:
        # A Write with no checkable content (e.g. a NotebookWrite
        # whose input shape is undocumented): nothing to check.
        return 0
    if hook_name == "Edit" and "new_string" not in tool_input:
        # An Edit with no new text to check: nothing to check.
        return 0
    qoder_event = {
        "session_id": event.get("session_id") or "codebuddy-translate",
        "cwd": cwd,
        "hook_event_name": "PreToolUse",
        "tool_name": hook_name,
        "tool_input": tool_input,
    }
    blocked, reason = _run_hook(qoder_event)
    if not blocked:
        return 0
    # CodeBuddy blocks on exit 2; the reason rides on stderr
    # (the fallback when stdout is empty), exactly like the hook
    # engine's own protocol.
    print(reason, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
