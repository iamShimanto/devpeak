"""The command-line entry point: main(argv).

Dispatches the JSON hook modes, then checks the files given
on the command line (or piped on stdin, or staged for commit
when there is nothing on stdin — the pre-commit case).
"""

import os
import sys

from .classify import _is_binary, _is_fixture, _is_skipped
from .hook_modes import _json_hook_main, _qoder_hook_main
from .paths import collect_paths, staged_paths
from .patterns import SECRET_CHECKS
from .scanners import scan_file


def main(argv):
    if "--json-hook" in argv:
        return _json_hook_main()
    if "--qoder-hook" in argv:
        return _qoder_hook_main()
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
        if not paths:
            # No files on stdin: git runs pre-commit hooks with
            # stdin from /dev/null, so a bare hook installed as
            # .git/hooks/pre-commit would otherwise check nothing
            # and pass every commit. Fall back to the staged files.
            paths = staged_paths()

    checked = 0
    blocked = False
    warns = 0
    for path in paths:
        if _is_skipped(path) or _is_fixture(path):
            continue
        if not os.path.isfile(path):
            print("studio-check: not a file, skipping: %s" % path,
                  file=sys.stderr)
            continue
        if _is_binary(path):
            continue
        checked += 1
        for number, name, severity, advice in scan_file(path):
            if severity == "BLOCK":
                blocked = True
                if name in SECRET_CHECKS:
                    # Original MVP line, kept exactly.
                    print("BLOCKED: possible secret in %s:%d (%s) \u2014 "
                          "remove it, use an env variable"
                          % (path, number, name))
                else:
                    print("BLOCKED: %s in %s:%d \u2014 %s"
                          % (name, path, number, advice))
            else:
                warns += 1
                print("WARN: %s in %s:%d \u2014 %s"
                      % (name, path, number, advice))
    if blocked:
        return 1
    print("OK: %d file(s) checked, no secrets found (%d warning(s))"
          % (checked, warns))
    return 0
