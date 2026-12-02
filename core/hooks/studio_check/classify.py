"""Classify files and values for the studio check.

The small predicates the scanners ask about a path or a value:
is it a placeholder, does it look random, is it skipped, a
fixture, binary, a route, a component, a test.
"""

import math
import os
import re

from .patterns import (
    PLACEHOLDER_SUBSTRINGS,
    PLACEHOLDER_TOKENS,
    SKIPPED_DIRS,
    SOURCE_DIRS,
)


def _is_placeholder(value):
    """True when a value is obviously a stand-in, not a real secret."""
    lowered = value.lower()
    if any(part in lowered for part in PLACEHOLDER_SUBSTRINGS):
        return True
    tokens = [t for t in re.split(r"[^a-z0-9]+", lowered) if t]
    return any(t in PLACEHOLDER_TOKENS for t in tokens)


def _entropy(value):
    """Shannon entropy per character; random-looking strings score high."""
    if not value:
        return 0.0
    counts = {}
    for ch in value:
        counts[ch] = counts.get(ch, 0) + 1
    total = len(value)
    return -sum((n / total) * math.log2(n / total) for n in counts.values())


def _looks_random(value, min_length=20):
    """True when a value is long and random-looking, not plain text.

    Requires length, a mix of character kinds, and real entropy, so
    ordinary words, sentences and URLs do not trip the check.
    """
    if len(value) < min_length or any(ch.isspace() for ch in value):
        return False
    if _is_placeholder(value):
        return False
    kinds = 0
    if re.search(r"[a-z]", value):
        kinds += 1
    if re.search(r"[A-Z]", value):
        kinds += 1
    if re.search(r"[0-9]", value):
        kinds += 1
    if re.search(r"[^A-Za-z0-9]", value):
        kinds += 1
    entropy = _entropy(value)
    # A long hex string (32+ hex chars is the usual token shape, 20 is
    # the floor) next to a secret name is a token, even though it only
    # uses two character kinds. (Length >= 20 is already guaranteed
    # by the early return above, so it is not re-checked here.)
    if entropy >= 3.0 and re.fullmatch(r"[0-9a-fA-F]+", value):
        return True
    if kinds >= 3 and entropy >= 3.0:
        return True
    if len(value) >= 32 and kinds >= 2 and entropy >= 3.5:
        return True
    return entropy >= 4.2


def _is_env_file(path):
    base = os.path.basename(path)
    return base == ".env" or base.startswith(".env.") or base.endswith(".env")


def _is_skipped(path):
    parts = set(os.path.normpath(path).split(os.sep))
    return bool(parts & SKIPPED_DIRS)


def _is_fixture(path):
    """True for PeakShield test fixtures — intentionally unsafe files.

    They are tested by peak_shield.py --test-fixtures, never by this
    hook, so the hook must not block on them.
    """
    parts = os.path.normpath(path).split(os.sep)
    return "shield" in parts and "fixtures" in parts


def _is_binary(path):
    try:
        with open(path, "rb") as handle:
            return b"\x00" in handle.read(8192)
    except OSError:
        return True


def _is_in_source_tree(path):
    """True when a path sits under a product source tree (check 16/19)."""
    parts = os.path.normpath(path).split(os.sep)
    return bool(set(parts) & SOURCE_DIRS)


def _is_route_file(path):
    """True for a route file: under app/api/ or src/routes/, or named
    route.ts (and friends)."""
    norm = os.path.normpath(path).replace(os.sep, "/")
    base = os.path.basename(norm)
    if "app/api/" in norm or "src/routes/" in norm:
        return True
    return bool(re.search(r"(^|[._-])route\.(ts|tsx|js|jsx|mjs)$", base))


def _is_component_file(path):
    """True for a frontend component file: under components/, or a
    .tsx/.jsx file."""
    norm = os.path.normpath(path).replace(os.sep, "/")
    if "/components/" in norm or norm.startswith("components/"):
        return True
    return os.path.splitext(path)[1].lower() in (".tsx", ".jsx")


def _is_test_file(path):
    """True for a file that looks like a test file."""
    norm = os.path.normpath(path).replace(os.sep, "/")
    base = os.path.basename(norm)
    if ".test." in base or base.startswith("test_") or "_test." in base:
        return True
    return "/test/" in norm or "/tests/" in norm


def _sibling_test_exists(path):
    """True when a sibling test file exists for a module (check 16).

    Same directory, same stem, with a .test. / .spec. suffix or a
    test_ / _test affix.
    """
    directory = os.path.dirname(path)
    stem, ext = os.path.splitext(os.path.basename(path))
    candidates = (
        stem + ".test" + ext,
        stem + ".spec" + ext,
        "test_" + stem + ext,
        stem + "_test" + ext,
    )
    return any(os.path.isfile(os.path.join(directory, name))
               for name in candidates)
