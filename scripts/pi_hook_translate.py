#!/usr/bin/env python3
"""Translate a Pi tool_call hook event into the DevPeak
studio-check hook's --qoder-hook shape, and the exit code straight
back (Wave 3, Pi adapter).

Pi calls the extension's `pi.on("tool_call", ...)` handler before
a tool executes (docs.pi.dev/latest/extensions, checked
2026-12-02); the DevPeak extension (adapters/pi/
devpeak-secret-scan.ts.tmpl) forwards the event to this
translator as one JSON object on stdin: {"toolName": "write",
"toolInput": {"path": ..., "content": ...}, "cwd": ...} —
toolName / toolInput in the event's own casing, built by the
extension from event.toolName / event.input. The translator
also accepts the snake_case spellings (tool_name / tool_input)
as a fallback, exactly like the Grok translator. Exit 2
blocks the tool call (the extension returns {block: true,
reason} on exit 2); exit 0 allows. Pi's fail-safe is that a
`tool_call` handler error BLOCKS the tool — so the extension
never throws, and this translator is fail-open by design: a
missing hook file, a timeout, a crash or malformed input exits
0. Diagnostics go to stderr only; nothing is printed on
stdout (the reason rides on stderr when exit 2 blocks).

Pi's write tools: `write` and `edit` only (the extension's
handler covers those two; read, bash, powershell, grep, find
and ls never invoke it). Write carries {path, content}; Edit
carries {path, edits: [{oldText, newText}]} in the current
docs — older docs show flat {path, oldText, newText} — so the
translator accepts BOTH: the edits array (one engine call
per entry — the engine verifies each Edit's old text against
the target file, so joining entries would make the joined
old text match no file and the check would be skipped) and
the flat spellings under all five forms (old_string/
new_string, old_str/new_str, old_text/new_text, oldStr/
newStr, oldText/newText), normalising the first pair found. A tool is checked only when it carries
checkable content (the CodeBuddy precedent): a Write with no
content string, or an Edit with no new text, is allowed rather
than blocked on a guess. The live Pi tool_input shape is
unprobed (no Pi install on this machine) — recorded as an
open item in adapters/pi/adapter.yaml.

Stdlib only. Usage (wired by .pi/extensions/
devpeak-secret-scan.ts, which spawns it):
    python3 <repo>/scripts/pi_hook_translate.py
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

# Pi tool name -> hook dispatch name. Pi's built-in tools are
# lowercase ("write", "edit" — extensions doc); the lookup
# lowercases the incoming name, so an extension sending the
# name in any case still maps.
PI_TO_HOOK = {
    "write": "Write",
    "edit": "Edit",
}

# The extension caps the spawn at 25 s (see
# adapters/pi/devpeak-secret-scan.ts.tmpl); the translator must
# answer inside it, so the engine call is capped below that.
HOOK_TIMEOUT_S = 20


def _pick(mapping, *keys):
    """First present key's value, or None."""
    for key in keys:
        if key in mapping:
            return mapping[key]
    return None


def _edit_events(tool_input):
    """One Edit's checkable events -> list of (old, new) pairs.

    Current Pi shape: {path, edits: [{oldText, newText}]} —
    each entry is its own check: the hook engine verifies an
    Edit's old text against the target file before scanning
    the new text, so joining several edits into one string
    would make the joined old text match no file and the
    engine would skip the whole check. One engine call per
    entry keeps the check real. Flat shape (older docs):
    {path, oldText, newText} under all five spellings — one
    pair. The edits array wins when both are present."""
    edits = tool_input.get("edits")
    if isinstance(edits, list) and edits:
        pairs = []
        for entry in edits:
            if not isinstance(entry, dict):
                continue
            old = _pick(entry, "oldText", "old_text", "oldString",
                        "old_string", "oldStr", "old_str")
            new = _pick(entry, "newText", "new_text", "newString",
                        "new_string", "newStr", "new_str")
            if isinstance(new, str):
                pairs.append((old if isinstance(old, str) else None,
                              new))
        if pairs:
            return pairs
    old = _pick(tool_input, "old_string", "old_str", "old_text",
                "oldStr", "oldText")
    new = _pick(tool_input, "new_string", "new_str", "new_text",
                "newStr", "newText")
    if isinstance(new, str):
        return [(old if isinstance(old, str) else None, new)]
    return []


def _normalise_event(event):
    """One Pi tool_call event -> list of (hook_name, tool_input,
    cwd) checks, or None when unusable (the caller allows).
    hook_name is the --qoder-hook dispatch name (Write/Edit),
    not the Pi tool name. The extension sends toolName /
    toolInput; the snake_case spellings are accepted as a
    fallback. A Write is one check; an Edit is one check per
    edits-array entry (see _edit_events) — a single flat Edit
    is one check."""
    if not isinstance(event, dict):
        return None
    tool_name = _pick(event, "toolName", "tool_name")
    tool_input = _pick(event, "toolInput", "tool_input")
    if not isinstance(tool_input, dict):
        return None
    if not isinstance(tool_name, str) or not tool_name:
        return None
    hook_name = PI_TO_HOOK.get(tool_name.lower())
    if hook_name is None:
        # Not a write the hook checks (read, bash, powershell,
        # grep, find, ls): nothing to block.
        return None
    cwd = _pick(event, "cwd") or os.getcwd()
    path = _pick(tool_input, "file_path", "path")
    if path is not None:
        if not isinstance(path, str):
            return None
        if not os.path.isabs(path):
            path = os.path.join(cwd, path)
    checks = []
    if hook_name == "Write":
        # Pi shape: content rides in `content`; `text` stays
        # as a fallback (the Kiro live shape) for callers that
        # send it that way.
        content = _pick(tool_input, "content", "text")
        if content is None or not isinstance(content, str):
            # No checkable content (or a non-string one — a
            # malformed event must not crash the translator):
            # nothing to check.
            return []
        normalised_input = {"content": content}
        if path is not None:
            normalised_input["file_path"] = path
        checks.append((hook_name, normalised_input, cwd))
    else:
        for old, new in _edit_events(tool_input):
            normalised_input = {"new_string": new}
            if old is not None:
                normalised_input["old_string"] = old
            if path is not None:
                normalised_input["file_path"] = path
            checks.append((hook_name, normalised_input, cwd))
    return checks


def _run_hook(event):
    """Feed one --qoder-hook event to the hook engine.

    Returns (blocked, reason): blocked True only when the hook
    exits 2 with a reason on stderr. Any other exit, a missing
    hook file, a timeout or a crash means allow (fail open)."""
    if not os.path.isfile(HOOK):
        print("pi_hook_translate: hook not found at %s; allowing"
              % HOOK, file=sys.stderr)
        return False, None
    try:
        proc = subprocess.run(
            [sys.executable, HOOK, "--qoder-hook"],
            input=json.dumps(event), capture_output=True, text=True,
            timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as exc:
        print("pi_hook_translate: hook call failed (%s); allowing"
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
        print("pi_hook_translate: cannot read stdin (%s); allowing"
              % exc, file=sys.stderr)
        return 0
    try:
        event = json.loads(raw)
    except ValueError:
        print("pi_hook_translate: non-JSON stdin; allowing",
              file=sys.stderr)
        return 0
    checks = _normalise_event(event)
    if not checks:
        # Unusable event, a non-write tool, or a write with no
        # checkable content: nothing to check.
        return 0
    session_id = (_pick(event, "sessionId", "session_id")
                  or "pi-translate")
    for hook_name, tool_input, cwd in checks:
        if "file_path" not in tool_input:
            # No target to check: nothing the hook could block.
            continue
        qoder_event = {
            "session_id": session_id,
            "cwd": cwd,
            "hook_event_name": "PreToolUse",
            "tool_name": hook_name,
            "tool_input": tool_input,
        }
        blocked, reason = _run_hook(qoder_event)
        if blocked:
            # Pi blocks when the extension returns {block: true}
            # on exit 2; the reason rides on stderr (the
            # fallback when stdout is empty), exactly like the
            # hook engine's own protocol.
            print(reason, file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
