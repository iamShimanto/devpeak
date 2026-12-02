"""The JSON hook modes: --json-hook and --qoder-hook.

Both check PROPOSED content (not yet written) from one JSON
event on stdin; only their answer protocol differs.
"""

import json
import os
import sys

from .classify import _is_fixture, _is_skipped
from .scanners import scan_lines


def _proposed_blocks(path, content):
    """BLOCK findings in proposed (not yet written) content.

    Returns the deny reason for the first BLOCK finding, or None
    when the content is clean, skipped, or a fixture. The reason
    names the check and the line, never the value: the secret
    itself is never printed, in any mode. Shared by the JSON and
    Qoder hook modes — only their answer protocol differs.
    """
    if content is None or _is_skipped(path) or _is_fixture(path):
        return None
    blocks = [f for f in scan_lines(path, content.splitlines(keepends=True))
              if f[2] == "BLOCK"]
    if not blocks:
        return None
    number, name, _severity, advice = blocks[0]
    return ("DevPeak studio-check blocked this write: %s in %s:%d — %s"
            % (name, path, number, advice))


def _json_allow():
    """The JSON hook's allow answer: one JSON object, nothing else."""
    print(json.dumps({"decision": "allow"}))
    return 0


def _read_hook_event(flag):
    """Read one hook JSON event from stdin.

    Returns (tool_name, tool_input, path), or None when unusable
    (the caller allows). path is file_path, or `path` for Kimi.
    """
    try:
        event = json.loads(sys.stdin.read())
    except ValueError:
        print("studio-check: %s got non-JSON stdin; allowing"
              % flag, file=sys.stderr)
        return None
    if not isinstance(event, dict):
        return None
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return None
    cwd = event.get("cwd") or os.getcwd()
    path = tool_input.get("file_path") or tool_input.get("path", "")
    if not path:
        return None
    if not os.path.isabs(path):
        path = os.path.join(cwd, path)
    return event.get("tool_name", ""), tool_input, path


def _apply_replace(path, tool_input):
    """The content an edit tool would write, or None to allow.

    Applies old_string -> new_string to the on-disk file in
    memory. None means the tool itself would fail (old_string not
    found, file unreadable, or non-string operands) — nothing new
    to check.
    """
    old = tool_input.get("old_string")
    new = tool_input.get("new_string")
    if (old is None or new is None
            or not isinstance(old, str)
            or not isinstance(new, str)):
        return None
    try:
        with open(path, "r", encoding="utf-8", errors="replace") \
                as handle:
            current = handle.read()
    except OSError:
        return None
    if old not in current:
        return None
    if tool_input.get("allow_multiple"):
        return current.replace(old, new)
    return current.replace(old, new, 1)


def _json_hook_main():
    """BeforeTool JSON hook mode (--json-hook).

    Reads one BeforeTool JSON event on stdin, checks the PROPOSED
    content, and prints exactly one JSON object on stdout. Silence
    is mandatory: nothing but the final JSON may reach stdout, or
    the CLI cannot parse the decision — diagnostics go to stderr.
    """
    parsed = _read_hook_event("--json-hook")
    if parsed is None:
        return _json_allow()
    tool_name, tool_input, path = parsed
    content = None
    if tool_name == "write_file":
        content = tool_input.get("content")
        if content is not None and not isinstance(content, str):
            return _json_allow()
    elif tool_name == "replace":
        content = _apply_replace(path, tool_input)
        if content is None:
            return _json_allow()
    else:
        return _json_allow()
    reason = _proposed_blocks(path, content)
    if reason is None:
        return _json_allow()
    print(json.dumps({"decision": "deny", "reason": reason,
                      "systemMessage": reason}))
    return 0


def _qoder_hook_main():
    """PreToolUse JSON hook mode (--qoder-hook).

    Reads one Qoder CLI / Kimi Code CLI / Qwen Code CLI PreToolUse
    JSON event on stdin, checks the PROPOSED content, and answers
    by exit code — their shared blocking protocol: exit 2 with the
    reason on stderr blocks the tool, exit 0 allows it, stdout
    stays silent. Write carries the new content, Edit carries
    old_string and new_string (applied in memory first, like the
    JSON mode's replace). Qwen Code sends the same event with its
    own tool names (write_file / edit / replace) — they are mapped
    onto Write/Edit below before the dispatch.
    """
    parsed = _read_hook_event("--qoder-hook")
    if parsed is None:
        return 0
    tool_name, tool_input, path = parsed
    # Qwen Code CLI tool names (packages/core/src/tools/
    # tool-names.ts): write_file carries the new content, edit /
    # replace carry old_string and new_string.
    if tool_name == "write_file":
        tool_name = "Write"
    elif tool_name in ("edit", "replace"):
        tool_name = "Edit"
    content = None
    if tool_name == "Write":
        content = tool_input.get("content")
        if content is not None and not isinstance(content, str):
            return 0
    elif tool_name == "Edit":
        content = _apply_replace(path, tool_input)
        if content is None:
            return 0
    else:
        return 0
    reason = _proposed_blocks(path, content)
    if reason is None:
        return 0
    print(reason, file=sys.stderr)
    return 2
