#!/usr/bin/env python3
"""DevPeak studio check — secret scan only (MVP).

Reads the files given on the command line, or one file path per line
from stdin when no files are given, and blocks when a line looks like
it contains a real secret.

Usage:
    python3 core/hooks/studio-check.py [--check] <file...>
    find . -name '*.py' | python3 core/hooks/studio-check.py

On a secret found, prints one BLOCKED line per finding and exits 1.
The secret value itself is never printed. On clean files, prints an
OK line and exits 0.

Binary files and anything under .git/, node_modules/, dist/ or .next/
is skipped. Standard library only, no third-party imports.
"""

import math
import os
import re
import sys

# Directory names that are never scanned, wherever they appear.
SKIPPED_DIRS = {".git", "node_modules", "dist", ".next"}

# Words that mark a value as a placeholder rather than a real secret.
# Deliberately a short list of strong stand-ins only: a real token can
# legitimately contain an ordinary word ("token", "test", "secret") as
# one segment, so those must never excuse a value on their own. Short
# or wordy placeholders are already filtered out by the length and
# entropy checks in _looks_random.
PLACEHOLDER_TOKENS = {
    "example", "placeholder", "changeme", "dummy", "xxx", "todo",
    "insert", "replace",
}
PLACEHOLDER_SUBSTRINGS = (
    "example", "placeholder", "changeme", "dummy", "xxx", "****",
    "your_", "your-", "todo",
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
    # uses two character kinds.
    if (len(value) >= 20 and entropy >= 3.0
            and re.fullmatch(r"[0-9a-fA-F]+", value)):
        return True
    if kinds >= 3 and entropy >= 3.0:
        return True
    if len(value) >= 32 and kinds >= 2 and entropy >= 3.5:
        return True
    return entropy >= 4.2


# Key names that, next to a long random-looking value, mean "secret".
_SECRET_WORDS = (
    r"api[_-]?key", r"apikey", r"api[_-]?token", r"token", r"secret",
    r"password", r"passwd", r"pwd", r"auth[_-]?token",
    r"access[_-]?token", r"private[_-]?key", r"client[_-]?secret",
)
_KEY_ALT = "|".join(_SECRET_WORDS)

# Each entry: (pattern name, compiled regex). The first group the regex
# captures is the candidate value when one needs checking; patterns
# without a value group are definite matches on their own.
PATTERNS = [
    ("aws-access-key",
     re.compile(r"AKIA[0-9A-Z]{16}")),
    ("github-token",
     re.compile(r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("slack-token",
     re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private-key",
     re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("generic-secret-assignment",
     re.compile(
         r"(?i)\b(?:" + _KEY_ALT + r")\s*[:=]\s*[\"']([^\"'\s]{20,})[\"']")),
    ("generic-secret-assignment",
     re.compile(
         r"(?i)\b(?:" + _KEY_ALT + r")\s*[:=]\s*([A-Za-z0-9_\-+/=]{20,})")),
]

_ENV_LINE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(\S+)\s*$")


def _is_env_file(path):
    base = os.path.basename(path)
    return base == ".env" or base.startswith(".env.") or base.endswith(".env")


def _is_skipped(path):
    parts = set(os.path.normpath(path).split(os.sep))
    return bool(parts & SKIPPED_DIRS)


def _is_binary(path):
    try:
        with open(path, "rb") as handle:
            return b"\x00" in handle.read(8192)
    except OSError:
        return True


def scan_file(path):
    """Return a list of (line_number, pattern_name) findings for one file."""
    if _is_skipped(path) or _is_binary(path):
        return []
    findings = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            lines = handle.readlines()
    except OSError as exc:
        print("studio-check: cannot read %s: %s" % (path, exc), file=sys.stderr)
        return []
    is_env = _is_env_file(path)
    for number, line in enumerate(lines, start=1):
        text = line.rstrip("\n")
        matched = False
        for name, pattern in PATTERNS:
            match = pattern.search(text)
            if not match:
                continue
            if match.groups():
                value = match.group(1)
                if value.lower().startswith(("http://", "https://", "${")):
                    continue
                if not _looks_random(value):
                    continue
            findings.append((number, name))
            matched = True
            break
        if matched:
            continue
        # .env-style line with a real-looking value: a name in all caps
        # (or any name, in an actual .env file) holding a long value
        # that is not a placeholder. Short values such as a plain
        # environment name or a public URL are left alone.
        if is_env:
            env_match = _ENV_LINE.match(text)
            if env_match:
                raw_value = env_match.group(2).strip("\"'")
                if _looks_random(raw_value, min_length=16):
                    findings.append((number, "env-secret"))
    return findings


def collect_paths(args):
    """Expand args into file paths, walking directories given directly."""
    paths = []
    for arg in args:
        if os.path.isdir(arg):
            for root, dirs, files in os.walk(arg):
                dirs[:] = [d for d in dirs if d not in SKIPPED_DIRS]
                for name in files:
                    paths.append(os.path.join(root, name))
        else:
            paths.append(arg)
    return paths


def main(argv):
    args = [a for a in argv if a not in ("--check",)]
    if args and args[0] == "--":
        args = args[1:]
    if args:
        paths = collect_paths(args)
    else:
        if sys.stdin.isatty():
            print("usage: studio-check.py [--check] <file...> "
                  "(or pipe file paths on stdin)", file=sys.stderr)
            return 2
        paths = [line.strip() for line in sys.stdin if line.strip()]

    checked = 0
    blocked = False
    for path in paths:
        if _is_skipped(path):
            continue
        if not os.path.isfile(path):
            print("studio-check: not a file, skipping: %s" % path,
                  file=sys.stderr)
            continue
        if _is_binary(path):
            continue
        checked += 1
        for number, name in scan_file(path):
            blocked = True
            print("BLOCKED: possible secret in %s:%d (%s) \u2014 "
                  "remove it, use an env variable" % (path, number, name))
    if blocked:
        return 1
    print("OK: %d file(s) checked, no secrets found" % checked)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
