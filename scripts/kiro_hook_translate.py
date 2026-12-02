#!/usr/bin/env python3
"""Translate a Kiro PreToolUse hook event into the DevPeak
studio-check hook's --qoder-hook shape, and the exit code straight
back (Wave 2, Kiro adapter).

Kiro calls the hook with one JSON event on stdin
(kiro.dev/docs/hooks/ + /hooks/types/, checked 2026-12-02).
LIVE shapes (golden run 2026-12-02, parent-verified in the
transcripts — the tools doc does not document the argument
names): fs_write / fs_append send
{"hook_event_name": "PreToolUse", "cwd": ...,
"session_id": ..., "tool_name": "fs_write", "tool_input":
{"path": ..., "text": ...}} — the content field is `text`,
not `content`. str_replace sends {"path": ..., "oldStr": ...,
"newStr": ..., "replace_all": ...} — camelCase. A command
action that exits 2 BLOCKS the triggering event — Kiro's
blocking protocol is the exit code, exactly like
Qoder/Kimi/Qwen — so this translator passes the hook engine's
exit code through (2 blocks with the reason on stderr, 0
allows) and prints nothing on stdout itself.

Kiro's V3 write tools (kiro.dev/docs/tools/ — the `write`
category the hook matcher uses) are fs_write (create or
overwrite), fs_append (append) and str_replace (targeted edit).
They map onto the hook's Write/Edit dispatch: fs_write and
fs_append carry the new content, str_replace carries the old and
new text applied in memory first. The exact str_replace input
field names are NOT documented by Kiro (the tools doc names the
tool but not its arguments, and the CLI source is not public —
github.com/kirodotdev/Kiro holds docs only), so the translator
accepts old_string/new_string, old_str/new_str,
old_text/new_text AND the live camelCase spellings
oldStr/newStr and oldText/newText, and normalises the first
pair found. The camelCase spellings were PROVED live in the
2026-12-02 golden run (transcripts probe-hook-b.jsonl):
the CLI sends {"path": ..., "oldStr": ..., "newStr": ...}.
Write content is likewise read from `text` first (the live
fs_write shape, probe-hook-a.jsonl) with `content` kept as a
fallback for the scripted probes. fs_append's live field name
is `text` too — PROVED live in the 2026-12-02 translator-fix
re-probe (probe C rawInput), so all three write tools send
their content in `text`.

Only write tools reach the hook (the hook file's matcher is the
`write` category); read, shell, web, subagent and MCP tools never
invoke it, and delete_file / code carry no checkable content, so
the translator allows them without invoking the engine. The
translator is fail-open by design: a missing hook file, a
timeout, a crash or malformed input exits 0
(Kiro treats any non-2 exit as allow for PreToolUse).
Diagnostics go to stderr only.

Stdlib only. Usage (wired by .kiro/hooks/devpeak.json):
    python3 scripts/kiro_hook_translate.py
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

# Kiro V3 tool name -> hook dispatch name. fs_write and fs_append
# both carry the proposed content; str_replace carries the old and
# new text. delete_file has no content to check (allow), and the
# `code` tool (AST rewriting, also in the write category) has an
# undocumented input shape — allow, and record it.
KIRO_TO_HOOK = {
    "fs_write": "Write",
    "fs_append": "Write",
    "str_replace": "Edit",
}

# The hook's own timeout is 30 s (see .kiro/hooks/devpeak.json);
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
    """One Kiro PreToolUse event -> (hook_name, tool_input, cwd),
    or None when unusable (the caller allows). hook_name is the
    --qoder-hook dispatch name (Write/Edit), not the Kiro tool
    name."""
    if not isinstance(event, dict):
        return None
    tool_name = event.get("tool_name")
    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict):
        return None
    if not isinstance(tool_name, str) or not tool_name:
        return None
    hook_name = KIRO_TO_HOOK.get(tool_name)
    if hook_name is None:
        # Not a write the hook checks (read, delete, code, shell,
        # web, subagent, MCP tools): nothing to block.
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
        # Live shape (golden run 2026-12-02): content rides in
        # `text`; `content` stays as a fallback for scripted
        # probes and older callers.
        content = _pick(tool_input, "text", "content")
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
        print("kiro_hook_translate: hook not found at %s; allowing"
              % HOOK, file=sys.stderr)
        return False, None
    try:
        proc = subprocess.run(
            [sys.executable, HOOK, "--qoder-hook"],
            input=json.dumps(event), capture_output=True, text=True,
            timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as exc:
        print("kiro_hook_translate: hook call failed (%s); allowing"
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
        print("kiro_hook_translate: cannot read stdin (%s); allowing"
              % exc, file=sys.stderr)
        return 0
    try:
        event = json.loads(raw)
    except ValueError:
        print("kiro_hook_translate: non-JSON stdin; allowing",
              file=sys.stderr)
        return 0
    parsed = _normalise_event(event)
    if parsed is None:
        return 0
    hook_name, tool_input, cwd = parsed
    if "file_path" not in tool_input:
        # No target to check: nothing the hook could block.
        return 0
    qoder_event = {
        "session_id": event.get("session_id") or "kiro-translate",
        "cwd": cwd,
        "hook_event_name": "PreToolUse",
        "tool_name": hook_name,
        "tool_input": tool_input,
    }
    blocked, reason = _run_hook(qoder_event)
    if not blocked:
        return 0
    # Kiro blocks on exit 2; the reason rides on stderr, exactly
    # like the hook engine's own protocol.
    print(reason, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
