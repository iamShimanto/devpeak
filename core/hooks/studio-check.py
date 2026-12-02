#!/usr/bin/env python3
"""DevPeak studio check — thin entry point for the studio_check package.

The engine lives in the studio_check/ package next to this file
(see core/hooks/studio_check/__init__.py for the full 25-check
documentation). This shim only finds its package — from its own
directory, so it works both as core/hooks/studio-check.py in the
repo and as .git/hooks/pre-commit with studio_check/ copied
alongside it — and hands off to studio_check.cli.main.

Usage:
    python3 core/hooks/studio-check.py [--check] <file...>
    cp core/hooks/studio-check.py .git/hooks/pre-commit
    cp -r core/hooks/studio_check .git/hooks/studio_check
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from studio_check.cli import main

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
