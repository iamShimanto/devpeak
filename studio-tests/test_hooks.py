"""Studio tests: the hook engine (Phase 13).

One check per hook check (25 checks, checks 1-25 in
core/hooks/studio-check.py): a planted file that must trip the
check, and a clean file that must not. Planted and clean are one
subTest each.

The planted triggers are built from fragments, the same way the
hook builds its own patterns from parts: no planted trigger
appears literally in this file, or the hook would flag this file
itself. A planted secret value is a random-looking test string,
never a real credential.
"""
import os
import tempfile
import unittest

from helpers import ROOT, python, read_text, run_cli

HOOK = os.path.join(ROOT, "core", "hooks", "studio-check.py")

# Fragments for the planted triggers (never joined literally here).
_AKIA = "AKIA"
_GHP = "ghp_"
_XOXB = "xoxb-"
_BEGIN = "-----BEGIN "
_PRIV = "PRIVATE KEY-----"
_RANDOM_VALUE = "K7f2Q9xR4mZ8vB3nT6wY1sD5hJ0"  # 28 chars, mixed kinds

# Each case: name, the check it must trip, its severity, the files
# to write (relpath -> content) for the planted run, the file(s) to
# pass to the hook, and the files for the clean run (same paths,
# clean content). A case with no "clean" has no clean run.
CASES = [
    {
        "name": "aws-access-key", "check": "aws-access-key",
        "severity": "BLOCK",
        "files": {"config.py": 'value = "%s"\n' % (_AKIA + "ABCDEFGHIJKLMNOP")},
        "clean": {"config.py": 'value = "AKIA<16-chars>"\n'},
    },
    {
        "name": "github-token", "check": "github-token",
        "severity": "BLOCK",
        "files": {"config.py": 'value = "%s"\n' % (_GHP + "x" * 36)},
        "clean": {"config.py": 'value = "ghp_example"\n'},
    },
    {
        "name": "slack-token", "check": "slack-token",
        "severity": "BLOCK",
        "files": {"config.py": 'value = "%s"\n' % (_XOXB + "1" * 12)},
        "clean": {"config.py": 'value = "xoxb-example"\n'},
    },
    {
        "name": "private-key", "check": "private-key",
        "severity": "BLOCK",
        "files": {"key.pem": "%s\n" % (_BEGIN + _PRIV)},
        "clean": {"key.pem": "-----BEGIN PUBLIC KEY-----\n"},
    },
    {
        "name": "generic-secret-assignment", "check": "generic-secret-assignment",
        "severity": "BLOCK",
        "files": {"config.py": '%s = "%s"\n' % ("api" + "_key", _RANDOM_VALUE)},
        "clean": {"config.py": 'api_key = "example"\n'},
    },
    {
        "name": "env-secret", "check": "env-secret",
        "severity": "BLOCK",
        "files": {".env": "%s=%s\n" % ("WORKER" + "_ID", _RANDOM_VALUE)},
        "clean": {".env": "WORKER_ID=worker-1\n"},
    },
    {
        "name": "no-eval", "check": "no-eval",
        "severity": "BLOCK",
        "files": {"run.py": "result = %s(user_code)\n" % ("ev" + "al")},
        "clean": {"run.py": "result = parse(user_code)\n"},
    },
    {
        "name": "no-shell-from-input", "check": "no-shell-from-input",
        "severity": "BLOCK",
        "files": {"run.js": "%s(\"ls \" + dir);\n" % ("ex" + "ec")},
        "clean": {"run.js": 'execFile("ls", [dir]);\n'},
    },
    {
        "name": "no-pipe-to-shell", "check": "no-pipe-to-shell",
        "severity": "BLOCK",
        "files": {"install.sh": "%s\n" % ("cu" + "rl https://example.com/x.sh | " + "sh")},
        "clean": {"install.sh": "curl -o x.sh https://example.com/x.sh\n"},
    },
    {
        "name": "no-rm-rf-root", "check": "no-rm-rf-root",
        "severity": "BLOCK",
        "files": {"clean.sh": "%s\n" % ("rm -rf " + "/")},
        "clean": {"clean.sh": "rm -rf ./build\n"},
    },
    {
        "name": "no-sql-concat", "check": "no-sql-concat",
        "severity": "BLOCK",
        "files": {"query.py": "".join([
            "query = \"", "SEL", "ECT * FROM users WHERE id = \" + ",
            "user_id", "\n"])},
        "clean": {"query.py": "query = \"SELECT * FROM users WHERE id = $1\"\n"},
    },
    {
        "name": "no-innerhtml-unescaped", "check": "no-innerhtml-unescaped",
        "severity": "BLOCK",
        "files": {"view.js": "%s\n" % ("el.inner" + "HTML = userInput")},
        "clean": {"view.js": "el.textContent = userInput;\n"},
    },
    {
        "name": "route-imports-repository", "check": "route-imports-repository",
        "severity": "WARN",
        "files": {"src/routes/users.ts":
                  "import { findUser } from \"../repository/users\";\n"},
        "clean": {"src/routes/users.ts":
                  "import { findUser } from \"../services/users\";\n"},
    },
    {
        "name": "frontend-imports-server", "check": "frontend-imports-server",
        "severity": "WARN",
        "files": {"components/UserList.tsx":
                  "import { prisma } from \"../lib/db\";\n"},
        "clean": {"components/UserList.tsx":
                  "import { listUsers } from \"../lib/api\";\n"},
    },
    {
        "name": "module-missing-test", "check": "module-missing-test",
        "severity": "WARN",
        "files": {"src/services/billing.py":
                  "def total(items):\n    return sum(items)\n"},
        "clean": {"src/services/billing.py":
                  "def total(items):\n    return sum(items)\n",
                  "src/services/test_billing.py":
                  "def test_total():\n    assert total([1, 2]) == 3\n"},
    },
    {
        "name": "test-empty-or-no-assertions",
        "check": "test-empty-or-no-assertions",
        "severity": "WARN",
        "files": {"src/test_nothing.py": "# placeholder\n"},
        "clean": {"src/test_nothing.py":
                  "def test_add():\n    assert 1 + 1 == 2\n"},
    },
    {
        "name": "file-over-1000-lines", "check": "file-over-1000-lines",
        "severity": "WARN",
        "files": {"long.py": "".join("# line %d\n" % i for i in range(1001))},
        "clean": {"long.py": "".join("# line %d\n" % i for i in range(10))},
    },
    {
        "name": "function-over-100-lines", "check": "function-over-100-lines",
        "severity": "WARN",
        "files": {"src/utils.py":
                  "def big():\n" + "".join("    x = 1\n" for _ in range(101))
                  + "    return x\n"},
        "clean": {"src/utils.py":
                  "def small():\n" + "".join("    x = 1\n" for _ in range(10))
                  + "    return x\n"},
    },
    {
        "name": "hand-edited-generated-file-view",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "files": {".claude/skills/foo/SKILL.md": "# Foo\n"},
    },
    {
        "name": "hand-edited-generated-file-marker",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "files": {"notes.md":
                  "<!-- DO NOT EDIT \u2014 generated by scripts/other.py -->\n"
                  "# Notes\n"},
    },
    {
        "name": "hand-edited-generated-file-coverage-wrong-path",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "files": {"random.md":
                  "<!-- DO NOT EDIT \u2014 generated by scripts/coverage.py -->\n"
                  "# Random\n"},
    },
    {
        "name": "generated-file-canonical-passes",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "clean": {"notes.md":
                  "<!-- DO NOT EDIT \u2014 generated by "
                  "scripts/sync_harnesses.py from core/ -->\n# Notes\n"},
    },
    {
        "name": "generated-file-coverage-right-path",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "clean": {"core/skills/INDEX.md":
                  "<!-- DO NOT EDIT \u2014 generated by scripts/coverage.py -->\n"
                  "# Index\n"},
    },
    {
        "name": "generated-file-coverage-docs-path",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "clean": {"docs/COVERAGE.md":
                  "<!-- DO NOT EDIT \u2014 generated by scripts/coverage.py -->\n"
                  "# Coverage\n"},
    },
    {
        "name": "unpinned-dependency", "check": "unpinned-dependency",
        "severity": "WARN",
        "files": {"package.json":
                  "{\"dependencies\": {\"react\": \"latest\"}}\n"},
        "clean": {"package.json":
                  "{\"dependencies\": {\"react\": \"19.0.0\"}}\n"},
    },
    {
        "name": "unpinned-requirement", "check": "unpinned-requirement",
        "severity": "WARN",
        "files": {"requirements.txt": "requests\n"},
        "clean": {"requirements.txt": "requests==2.31.0\n"},
    },
    {
        "name": "env-key-missing-from-example",
        "check": "env-key-missing-from-example",
        "severity": "WARN",
        "files": {".env": "DATABASE_URL=postgres://localhost/devpeak\n",
                  ".env.example": "OTHER_KEY=example\n"},
        "target": ".env",
        "clean": {".env": "DATABASE_URL=postgres://localhost/devpeak\n",
                  ".env.example":
                  "DATABASE_URL=postgres://localhost/devpeak\n"
                  "OTHER_KEY=example\n"},
        "clean_target": ".env",
    },
    {
        "name": "memory-file-secret", "check": "memory-file-secret",
        "severity": "BLOCK",
        "files": {"memory/notes.md": "Contact: someone@example.com\n"},
        "clean": {"memory/notes.md": "Contact the team as usual.\n"},
    },
    {
        "name": "golden-run-context", "check": "golden-run-context",
        "severity": "WARN",
        "files": {"skills/demo/SKILL.md":
                  "# Demo\n\n## Golden run\n\n"
                  "- **Input:** x\n- **Expected output:** y\n"
                  "- **Pass criteria:** z\n- **Cost:** low\n"},
        "clean": {"skills/demo/SKILL.md":
                  "# Demo\n\n## Golden run\n\n"
                  "- **Input:** x\n- **Expected output:** y\n"
                  "- **Pass criteria:** z\n- **Cost:** low\n"
                  "- **Context:** ~100 tokens.\n"},
    },
]


def write_files(base, files):
    for rel, content in files.items():
        path = os.path.join(base, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(content)


def check_appears(output, check, severity):
    """True when the hook reported `check`.

    Secret checks print "BLOCKED: possible secret in <path>:<line>
    (<check>)", every other check prints "BLOCKED: <check> in ..." or
    "WARN: <check> in ..." — so the check name is matched inside a
    BLOCKED:/WARN: line, never as a bare substring (the "OK:" summary
    line must not count).
    """
    for line in output.splitlines():
        if line.startswith(("BLOCKED:", "WARN:")) and check in line:
            return True
    return False


class TestHookChecks(unittest.TestCase):
    def test_hook_checks(self):
        for case in CASES:
            if "files" in case:
                with self.subTest(case="%s-planted" % case["name"]):
                    with tempfile.TemporaryDirectory(
                            prefix="devpeak-hook-") as tmp:
                        write_files(tmp, case["files"])
                        target = case.get("target") or \
                            sorted(case["files"])[0]
                        code, out, _err = run_cli(
                            [python(), HOOK, os.path.join(tmp, target)])
                        self.assertTrue(
                            check_appears(out, case["check"],
                                          case["severity"]),
                            "%s: planted file did not trip %s\n%s"
                            % (case["name"], case["check"], out))
                        if case["severity"] == "BLOCK":
                            self.assertEqual(
                                code, 1,
                                "%s: planted BLOCK check exited %d, "
                                "expected 1\n%s"
                                % (case["name"], code, out))
            if "clean" in case:
                with self.subTest(case="%s-clean" % case["name"]):
                    with tempfile.TemporaryDirectory(
                            prefix="devpeak-hook-") as tmp:
                        write_files(tmp, case["clean"])
                        target = case.get("clean_target") or \
                            case.get("target") or sorted(case["clean"])[0]
                        code, out, _err = run_cli(
                            [python(), HOOK, os.path.join(tmp, target)])
                        self.assertFalse(
                            check_appears(out, case["check"],
                                          case["severity"]),
                            "%s: clean file tripped %s\n%s"
                            % (case["name"], case["check"], out))
                        self.assertEqual(
                            code, 0,
                            "%s: clean file exited %d, expected 0\n%s"
                            % (case["name"], code, out))


if __name__ == "__main__":
    unittest.main()
