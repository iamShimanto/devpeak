#!/usr/bin/env python3
"""Translate a Hermes pre_tool_call shell-hook event into the
DevPeak studio-check hook's --qoder-hook shape, and the exit
code straight back (Wave 3, Hermes adapter).

Hermes calls the hook with one JSON event on stdin (the Event
Hooks doc's JSON wire protocol, docs/.../user-guide/features/
hooks, "Shell Hooks", checked 2026-12-02): {"hook_event_name":
"pre_tool_call", "tool_name": "write_file", "tool_input":
{"path": ..., "content": ...}, "session_id": ..., "cwd": ...,
"profile": "default", "extra": {...}} — snake_case, with
`tool_name` / `tool_input` null for non-tool events. A
pre_tool_call hook that exits 2 blocks the tool call even
with no JSON on stdout (the block message resolves from
stdout block JSON first, then the first 400 chars of
stderr, then a generic default); exit 0 allows. This
translator prints nothing on stdout itself and lets the
exit code do the denying, exactly like the Grok /
CodeBuddy / Kiro / Adal translators. Everything else —
timeouts, crashes, malformed output — is fail-open by
Hermes ("malformed JSON, ordinary non-zero exit codes,
and timeouts fail open by default"), so this translator
passes the hook engine's exit code through (2 blocks
with the reason on stderr, 0 allows). `fail_closed: true`
would invert that for pre_tool_call; it is deliberately
NOT set in the hook template (see
adapters/hermes/adapter.yaml) — the studio's translators
are fail-open by design.

Hermes's write tools (the matcher "write_file|patch" is a
regex over tool names, per the hooks doc — the doc's own
worked example uses "terminal|write_file|patch"):
`write_file` carries `path` + `content` (the hooks doc's
auto-format example reads `.tool_input.path`, and the
tool reference lists `write_file(path, content)`); `patch`
in replace mode carries `path` + `old_string` +
`new_string` (optional `replace_all`, `mode: replace` —
the tool reference lists `patch(mode, path, old_string?,
new_string?)`). Those field names ARE documented for
Hermes, unlike Adal — but the translator still accepts
the fallbacks: `file_path` / `filePath` for the path, `text`
for Write content (the Kiro live shape), old/new under all
six spellings for patch, and an `edits` array (one engine
call per entry — the Pi lesson: the engine verifies each
Edit's old text against the target file, and patch's
fuzzy matcher does the same, so joining entries into one
string would make the joined old text match no file and
the check would be skipped). Patch also has multi-file /
V4A forms whose exact arg shape is NOT documented — the
`edits` array entries may carry their own `path`, which
overrides the tool-level path per entry; the live shape
is unprobed, re-probe with the real CLI. A tool is
checked only when it carries checkable content (the
CodeBuddy precedent): a write_file with no content
string, or a patch with no new text, is allowed rather
than blocked on a guess. Only write tools reach the hook
(the hook template's matcher); read, terminal, web,
subagent and MCP tools never invoke it. The translator
is fail-open by design: a missing hook file, a timeout,
a crash or malformed input exits 0. Diagnostics go to
stderr only.

Stdlib only. Usage (wired by the `hooks:` block in
~/.hermes/config.yaml, see
adapters/hermes/hooks-config.yaml.tmpl):
    python3 scripts/hermes_hook_translate.py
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

# Hermes tool name -> hook dispatch name. write_file carries the
# proposed content; patch carries the old and new text. `patch`
# in replace mode is the documented shape; multi-file / V4A
# patch forms are undocumented, so their entries are checked
# only when they carry checkable content (see
# _normalise_event).
HERMES_TO_HOOK = {
    "write_file": "Write",
    "patch": "Edit",
}

# The hook's own timeout is 30 s (see
# adapters/hermes/hooks-config.yaml.tmpl); the translator must
# answer inside it, so the engine call is capped below that.
# (Hermes's pre_tool_call default timeout is 60 s — the hook
# template sets 30 explicitly.)
HOOK_TIMEOUT_S = 25

EDIT_OLD_SPELLINGS = ("old_string", "old_str", "old_text",
                      "oldStr", "oldText", "oldString")
EDIT_NEW_SPELLINGS = ("new_string", "new_str", "new_text",
                      "newStr", "newText", "newString")


def _first(mapping, *names):
    """Return the first present, non-None value under any name."""
    for name in names:
        value = mapping.get(name)
        if value is not None:
            return value
    return None


def _normalise_event(event):
    """Map a Hermes event to a list of studio-check jobs.

    Returns a list of (hook_name, tool_input, cwd) triples — one
    job per patch entry when the event carries an ``edits`` array
    (one engine call per entry, the Pi lesson), otherwise a
    single job. Returns an empty list when the event is not a
    checked tool, so the caller allows it without invoking the
    hook.
    """
    if not isinstance(event, dict):
        return []
    # Hermes sends snake_case per the hooks doc's wire protocol;
    # camelCase is a fallback, the same tolerance the Grok / Adal
    # translators keep.
    tool_name = event.get("tool_name") or event.get("toolName")
    hook_name = HERMES_TO_HOOK.get(tool_name)
    if hook_name is None:
        return []
    tool_input = event.get("tool_input") or event.get("toolInput")
    if not isinstance(tool_input, dict):
        return []
    cwd = event.get("cwd") or ""
    if hook_name == "Edit":
        edits = tool_input.get("edits")
        if isinstance(edits, list) and edits:
            jobs = []
            for entry in edits:
                if not isinstance(entry, dict):
                    continue
                old = _first(entry, *EDIT_OLD_SPELLINGS)
                new = _first(entry, *EDIT_NEW_SPELLINGS)
                if old is None or new is None:
                    continue
                # A multi-file patch entry may carry its own
                # path; it overrides the tool-level path for
                # that entry only.
                entry_input = dict(tool_input)
                entry_path = _first(entry, "path", "file_path",
                                    "filePath")
                if entry_path is not None:
                    entry_input["path"] = entry_path
                jobs.append(
                    (hook_name, dict(entry_input, old_string=old,
                                     new_string=new), cwd))
            if jobs:
                return jobs
    return [(hook_name, tool_input, cwd)]


def _check(tool_name, tool_input, cwd):
    """Run the studio check for one tool event.

    Returns (exit_code, stderr) where exit_code is 0 (allow) or
    2 (block). The tool path comes from `path` with `file_path`
    (and the camelCase `filePath`) as fallbacks; the Write content
    from `content` with `text` as a fallback; the Edit content
    from the old/new spellings (normalised to old_string/new_string
    by _normalise_event).
    An event with no checkable content allows the tool — the
    CodeBuddy precedent, recorded in the adapter.
    """
    path = _first(tool_input, "path", "file_path", "filePath")
    if not isinstance(path, str) or not path:
        return 0, ""
    if tool_name == "Write":
        content = _first(tool_input, "content", "text")
        if not isinstance(content, str):
            return 0, ""
        payload = {
            "tool_name": tool_name,
            "tool_input": {"file_path": path, "content": content},
            "cwd": cwd,
        }
    else:  # Edit
        old = _first(tool_input, *EDIT_OLD_SPELLINGS)
        new = _first(tool_input, *EDIT_NEW_SPELLINGS)
        if not isinstance(new, str):
            return 0, ""
        payload = {
            "tool_name": tool_name,
            "tool_input": {
                "file_path": path,
                "old_string": old,
                "new_string": new,
            },
            "cwd": cwd,
        }
    if not os.path.isfile(HOOK):
        print("hermes_hook_translate: hook not found at %s; allowing"
              % HOOK, file=sys.stderr)
        return 0, ""
    try:
        result = subprocess.run(
            [sys.executable, HOOK, "--qoder-hook"],
            input=json.dumps(payload),
            capture_output=True, text=True, timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as exc:
        print("hermes_hook_translate: hook call failed (%s); allowing"
              % exc, file=sys.stderr)
        return 0, ""
    return result.returncode, result.stderr


def main(argv=None):
    """Translate one Hermes hook event to a studio-check exit code."""
    try:
        event = json.load(sys.stdin)
    except (ValueError, TypeError):
        # A malformed event must not block the tool — fail open.
        return 0
    jobs = _normalise_event(event)
    for hook_name, tool_input, cwd in jobs:
        code, stderr = _check(hook_name, tool_input, cwd)
        if code == 2:
            # Block, with the reason on stderr (Hermes falls
            # back to the first 400 chars of stderr when no
            # stdout block JSON is present).
            sys.stderr.write(stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
