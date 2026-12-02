"""File I/O + small format helpers for the sync_harnesses split.

Split out of scripts/sync_harnesses.py (2026-12-02). Moved verbatim
except for the module docstring and imports.

Stdlib only.
"""

import json
import os
import shutil

from sync_common import GENERATED_JSON


def read_text(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def write_text(path, content):
    """Write only when the content changed, so a re-run is a no-op."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if os.path.exists(path) and read_text(path) == content:
        return False
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    return True


def write_json(path, data):
    return write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def with_generated_key(data):
    """Put the DO NOT EDIT marker first in a generated JSON file."""
    marked = {"$generated": GENERATED_JSON}
    marked.update(data)
    return marked


def parse_frontmatter(text):
    """Return (frontmatter dict, body text) for a Markdown file."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            fm = {}
            for line in lines[1:end]:
                if ":" in line:
                    key, value = line.split(":", 1)
                    fm[key.strip()] = value.strip().strip('"').strip("'")
            return fm, "\n".join(lines[end + 1:])
    return {}, text


def load_simple_yaml(path):
    """Parse a flat `key: value` YAML file; comments and blanks ignored."""
    data = {}
    if not os.path.exists(path):
        return data
    for line in read_text(path).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def load_json_template(path, fallback):
    """Load a JSON template file; fall back to a built-in default."""
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as handle:
                return json.load(handle)
        except ValueError as exc:
            print("sync: WARNING — %s is not valid JSON (%s); using built-in default"
                  % (path, exc))
    else:
        print("sync: WARNING — template %s missing; using built-in default" % path)
    return fallback


def prune_dir(base, expected):
    """Delete generated entries under base/ that are not in expected.

    expected holds directory names (for skills) or file names (for agents
    and rules). Anything else is a stale copy from a rename or removal.
    """
    if not os.path.isdir(base):
        return []
    removed = []
    for entry in sorted(os.listdir(base)):
        if entry not in expected:
            path = os.path.join(base, entry)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
            removed.append(path)
    return removed
