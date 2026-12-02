#!/usr/bin/env python3
"""Translate a Grok PreToolUse hook event into the DevPeak
studio-check hook's --qoder-hook shape, and the exit code straight
back (Wave 3, Grok adapter).

Grok calls the hook with one JSON event on stdin
(docs.grok.com/build/features/hooks, checked 2026-12-02). The
event is camelCase: {"hookEventName": "PreToolUse", "sessionId":
..., "cwd": ..., "workspaceRoot": ..., "toolName": "Write",
"toolInput": {"file_path": ..., "content": ...}} — the hooks doc
names the fields (hookEventName, sessionId, cwd, workspaceRoot,
toolName, toolInput) but shows NO Write example: its only hook
example is a Bash matcher. The translator therefore accepts the
camelCase shape first AND the snake_case shape (hook_event_name
/ session_id / tool_name / tool_input) as a fallback — Grok
also reads Claude Code hook files, so a Claude-shaped event is
a real possibility, and accepting both costs nothing.
A command action that exits 2 DENIES the tool call (the hooks
doc: "Exit code 0 allows, exit code 2 denies"; a PreToolUse hook
may also write {"decision": "deny", "reason": ...} to stdout —
this translator prints nothing on stdout itself and lets the
exit code do the denying, exactly like the CodeBuddy and Kiro
translators); everything else — timeouts, crashes, malformed
output — is fail-open by Grok ("Only an explicit `deny`
blocks"), so this translator passes the hook engine's exit code
through (2 blocks with the reason on stderr, 0 allows).

Grok's write tools (the matcher "Write|Edit|write|
search_replace" is a regex over tool names): the Claude names
Write / Edit (+ NotebookWrite / NotebookEdit, which contain
them) are mapped to Grok's automatically (the hooks doc:
"Claude tool names such as Bash, Read, and Edit are mapped to
Grok's automatically"), and the native tools are `write`
(GROK_WRITE_FILE disables "the `write` tool", settings
reference) and `search_replace` (the native edit tool — the
file_toolset naming; third-party user guide only, verify with
the real CLI). Write carries the new content, Edit /
search_replace carries the old and new text applied in memory
first. The native tools' tool_input field names are NOT
documented (the hooks doc shows no Write example at all), so
the translator accepts the Claude shapes — Write content from
`content` first (the Claude shape) with `text` as fallback
(the Kiro live shape), Edit old/new under all five spellings
(old_string/new_string, old_str/new_str, old_text/new_text,
oldStr/newStr, oldText/newText) — for BOTH the Claude names
and the native names, and normalises the first pair found.
A tool is checked only when it carries checkable content (the
CodeBuddy precedent): a Write with no content string, or an
Edit with no new text, is allowed rather than blocked on a
guess. Only write tools reach the hook (the hook file's
matcher); read, shell, web, subagent and MCP tools never
invoke it. The translator is fail-open by design: a missing
hook file, a timeout, a crash or malformed input exits 0
(Grok treats any non-2 exit as allow for PreToolUse — and
Grok's "failClosed": true, which would deny on failure, is
deliberately NOT set in the hook file; see
adapters/grok/adapter.yaml). Diagnostics go to stderr only.

Stdlib only. Usage (wired by .grok/hooks/devpeak.json):
    python3 "$GROK_WORKSPACE_ROOT"/scripts/grok_hook_translate.py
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

# Grok tool name -> hook dispatch name. Write carries the
# proposed content; Edit / search_replace carries the old and new
# text. NotebookWrite / NotebookEdit are the notebook variants
# the "Write|Edit" matcher also catches (the matcher is a regex
# over tool names — "Write" matches any name containing it);
# their input shapes are undocumented, so they are checked only
# when they carry checkable content (see _normalise_event).
# `write` is Grok's native write tool and `search_replace` its
# native edit tool (see the module docstring); their input shapes
# are likewise undocumented, so the same checkable-content rule
# applies to them.
GROK_TO_HOOK = {
    "Write": "Write",
    "NotebookWrite": "Write",
    "write": "Write",
    "Edit": "Edit",
    "NotebookEdit": "Edit",
    "search_replace": "Edit",
}

# The hook's own timeout is 30 s (see
# .grok/hooks/devpeak.json); the translator must answer inside
# it, so the engine call is capped below that. (Grok's
# PreToolUse default timeout is 5 s — the hook file sets 30
# explicitly.)
HOOK_TIMEOUT_S = 25


def _pick(mapping, *keys):
    """First present key's value, or None."""
    for key in keys:
        if key in mapping:
            return mapping[key]
    return None


def _normalise_event(event):
    """One Grok PreToolUse event -> (hook_name, tool_input, cwd),
    or None when unusable (the caller allows). hook_name is the
    --qoder-hook dispatch name (Write/Edit), not the Grok tool
    name. Grok sends camelCase fields (hookEventName, sessionId,
    toolName, toolInput); the snake_case spellings are accepted
    as a fallback for Claude-shaped events."""
    if not isinstance(event, dict):
        return None
    tool_name = _pick(event, "toolName", "tool_name")
    tool_input = _pick(event, "toolInput", "tool_input")
    if not isinstance(tool_input, dict):
        return None
    if not isinstance(tool_name, str) or not tool_name:
        return None
    hook_name = GROK_TO_HOOK.get(tool_name)
    if hook_name is None:
        # Not a write the hook checks (read, shell, web, subagent,
        # MCP tools): nothing to block.
        return None
    cwd = (_pick(event, "cwd") or _pick(event, "workspaceRoot")
           or os.getcwd())
    normalised_input = {}
    path = _pick(tool_input, "file_path", "path")
    if path is not None:
        if not isinstance(path, str):
            return None
        if not os.path.isabs(path):
            path = os.path.join(cwd, path)
        normalised_input["file_path"] = path
    if hook_name == "Write":
        # Claude shape: content rides in `content`; `text` stays
        # as a fallback (the Kiro live shape) for callers — and
        # for Grok's native `write` tool, whose field name is
        # undocumented — that send it that way.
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
        print("grok_hook_translate: hook not found at %s; allowing"
              % HOOK, file=sys.stderr)
        return False, None
    try:
        proc = subprocess.run(
            [sys.executable, HOOK, "--qoder-hook"],
            input=json.dumps(event), capture_output=True, text=True,
            timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as exc:
        print("grok_hook_translate: hook call failed (%s); allowing"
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
        print("grok_hook_translate: cannot read stdin (%s); allowing"
              % exc, file=sys.stderr)
        return 0
    try:
        event = json.loads(raw)
    except ValueError:
        print("grok_hook_translate: non-JSON stdin; allowing",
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
        # or a native `write` whose input shape is undocumented):
        # nothing to check.
        return 0
    if hook_name == "Edit" and "new_string" not in tool_input:
        # An Edit with no new text to check: nothing to check.
        return 0
    session_id = (_pick(event, "sessionId", "session_id")
                  or "grok-translate")
    qoder_event = {
        "session_id": session_id,
        "cwd": cwd,
        "hook_event_name": "PreToolUse",
        "tool_name": hook_name,
        "tool_input": tool_input,
    }
    blocked, reason = _run_hook(qoder_event)
    if not blocked:
        return 0
    # Grok blocks on exit 2; the reason rides on stderr
    # (the fallback when stdout is empty), exactly like the hook
    # engine's own protocol.
    print(reason, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
