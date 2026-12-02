#!/usr/bin/env python3
"""Adal hook translator — AdaL lifecycle-hook event to a studio check.

AdaL reads hooks from ``~/.adal/settings.json`` (user scope only —
project/plugin hook scopes are not available; hooks doc:
docs.sylph.ai/customize/lifecycle-hooks). The PreToolUse hook in
``adapters/adal/hooks-settings.json.tmpl`` runs this translator on
``create_file | replace_by_string | rewrite_file | edit_file`` with
the event as one JSON object on stdin (``session_id``, ``cwd``,
``hook_event_name``, ``transcript_path``, and for tool events
``tool_name`` + ``tool_input`` — snake_case per the hooks doc; a
camelCase spelling is accepted as a fallback in case the event
arrives in that shape, the same tolerance the Grok translator
keeps). The translator maps the AdaL event onto the studio check
(``core/hooks/studio-check.py --qoder-hook``) and passes the exit
code straight through: exit 2 blocks the tool (reason on stderr),
exit 0 allows it (stdout silent).

Mapping: ``create_file`` and ``rewrite_file`` -> Write,
``replace_by_string`` and ``edit_file`` -> Edit. Write content
comes from ``content`` with ``text`` as a fallback. Edit content
comes from the ``edits`` array (``[{oldText, newText}]`` — one
engine call per entry, because the engine verifies each Edit's
old text against the target file and joining entries would make
the joined old text match no file and the check would be skipped;
the Pi lesson) plus the flat old/new spellings under all five
forms this translator accepts. ``delete_lines`` is deliberately
NOT in the matcher (a deletion carries no new content, so no
secret can be introduced by it) and any other tool — ``read_file``,
``bash``, ``grep``, ... — is allowed without invoking the hook.

Fail-open, like every studio translator: a malformed event, a
missing path, content that is not a string, or a missing engine
allows the tool. AdaL itself is fail-open on hook failure
("Script failures and timeouts are intentionally fail-open: they
do not block the agent"), and the translator caps its engine call
at 25 s inside the 30 s hook timeout so a slow engine never eats
the hook window.

The write/edit tools' ``tool_input`` field names are NOT
documented by AdaL (the hooks doc names no Write example at
all — its examples are a Bash matcher and an ``edit_file``
PostToolUse matcher), so the translator accepts the Claude
shapes plus the ``edits`` array and re-probes are recorded in
adapters/adal/adapter.yaml. If a future AdaL version names
other spellings, add them here — the matcher in the template
is the only other place that names tool names.
"""

import json
import os
import subprocess
import sys

# The hook timeout in the template is 30 s; the engine call is
# capped inside it so a slow check never eats the hook window.
HOOK_TIMEOUT_S = 25

# AdaL tool name -> studio-check --qoder-hook event name.
ADAL_TO_HOOK = {
    "create_file": "Write",
    "rewrite_file": "Write",
    "replace_by_string": "Edit",
    "edit_file": "Edit",
}

# The five old/new spellings accepted for an Edit's old and new
# text (the same set the Qoder/Kiro/Grok translators accept —
# AdaL's own field names are undocumented, see the module
# docstring). The first spelling that is present wins.
EDIT_OLD_SPELLINGS = (
    "old_string",
    "old_str",
    "old_text",
    "oldStr",
    "oldText",
)
EDIT_NEW_SPELLINGS = (
    "new_string",
    "new_str",
    "new_text",
    "newStr",
    "newText",
)


def _first(tool_input, *names):
    """Return the first present, non-None value under any name."""
    for name in names:
        value = tool_input.get(name)
        if value is not None:
            return value
    return None


def _normalise_event(event):
    """Map an AdaL event to a list of studio-check jobs.

    Returns a list of (hook_name, tool_input, cwd) triples — one
    job per Edit entry when the event carries an ``edits`` array
    (one engine call per entry, the Pi lesson), otherwise a
    single job. Returns an empty list when the event is not a
    checked tool, so the caller allows it without invoking the
    hook.
    """
    if not isinstance(event, dict):
        return []
    # AdaL sends snake_case per the hooks doc; camelCase is a
    # fallback, the same tolerance the Grok translator keeps.
    tool_name = event.get("tool_name") or event.get("toolName")
    hook_name = ADAL_TO_HOOK.get(tool_name)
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
                jobs.append(
                    (hook_name, dict(tool_input, old_string=old,
                                     new_string=new), cwd))
            if jobs:
                return jobs
    return [(hook_name, tool_input, cwd)]


def _check(tool_name, tool_input, cwd):
    """Run the studio check for one tool event.

    Returns (exit_code, stderr) where exit_code is 0 (allow) or
    2 (block). The tool path comes from `path` with `file_path`
    as a fallback; the Write content from `content` with `text`
    as a fallback; the Edit content from the old/new spellings
    (normalised to old_string/new_string by _normalise_event).
    An event with no checkable content allows the tool — the
    CodeBuddy precedent, recorded in the adapter.
    """
    path = _first(tool_input, "path", "file_path")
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
    engine = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "core", "hooks", "studio-check.py")
    if not os.path.isfile(engine):
        return 0, ""
    try:
        result = subprocess.run(
            ["python3", engine, "--qoder-hook"],
            input=json.dumps(payload),
            capture_output=True, text=True, timeout=HOOK_TIMEOUT_S)
    except (OSError, subprocess.TimeoutExpired):
        return 0, ""
    return result.returncode, result.stderr


def main(argv=None):
    """Translate one AdaL hook event to a studio-check exit code."""
    try:
        event = json.load(sys.stdin)
    except (ValueError, TypeError):
        # A malformed event must not block the tool — fail open.
        return 0
    jobs = _normalise_event(event)
    for hook_name, tool_input, cwd in jobs:
        code, stderr = _check(hook_name, tool_input, cwd)
        if code == 2:
            # Block, with the reason on stderr (the hook doc
            # says the message appears "in the agent output",
            # i.e. the agent gets the reason).
            sys.stderr.write(stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
