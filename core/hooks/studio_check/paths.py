"""Where the files to check come from.

Either the paths on the command line (directories walked) or,
for the pre-commit case, the files staged for commit.
"""

import os
import subprocess

from .patterns import SKIPPED_DIRS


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


def staged_paths():
    """Files staged for commit, as absolute paths, or [].

    Only used when the hook runs with no file arguments and nothing
    arrives on stdin — the pre-commit case (git runs hooks with
    stdin from /dev/null). Both commands are fixed lists: no shell,
    no user input in them. Any failure (no git, not a repo, no
    staged files) means no staged files, never an exception — the
    caller then reports 0 files checked, as before.
    """
    try:
        root = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, timeout=10)
        if root.returncode != 0:
            return []
        toplevel = root.stdout.strip()
        diff = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, timeout=10)
        if diff.returncode != 0:
            return []
    except (OSError, subprocess.SubprocessError):
        return []
    return [os.path.join(toplevel, line.strip())
            for line in diff.stdout.splitlines() if line.strip()]
