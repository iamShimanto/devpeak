"""Studio tests: the hook engine (Phase 13).

One check per hook check (25 checks, checks 1-25 in
core/hooks/studio-check.py): a planted file that must trip the
check, and a clean file that must not. Planted and clean are one
subTest each. Plus the staged-files fallback (3 checks): with no
file arguments and nothing on stdin, the hook checks the files
staged for commit — a staged secret blocks, a staged clean file
passes, nothing staged passes with 0 files checked. Plus the
Gemini CLI --json-hook JSON mode (5 checks): a write_file event
carrying a planted secret in its proposed content is denied, a
clean write_file is allowed, a replace event whose new_string
carries a planted secret is denied, a malformed event is allowed,
and a write_file event with non-string content is allowed without
crashing — stdout is exactly one JSON object with a decision, exit
0 in every case. Plus the run-log exemption (1 check): a
studio-tests/last-run.json whose failure tracebacks quote a
generated marker is a log, not a hand edit, and passes.
Plus the Grok translator (18 checks): Grok's camelCase
PreToolUse events — Write content secret/clean, Write text
secret/clean, Edit secret under all five spellings, NotebookWrite /
NotebookEdit secret, native `write` / `search_replace` secret,
read_file and bash allow, a snake_case Write secret (the fallback
for a Claude-shaped event) — plus malformed JSON allows and
non-string content allows, stdout empty, stderr naming
generic-secret-assignment on blocks.
Plus the Adal translator (21 checks): Adal's snake_case
PreToolUse events — create_file content secret/clean, create_file
text secret/clean, rewrite_file secret, replace_by_string secret
under all five spellings, edit_file secret, replace_by_string via
the edits array (secret, clean, secret in the second entry),
read_file, bash and delete_lines allow, a camelCase write secret
(the fallback), a create_file with no content allows — plus
malformed JSON allows and non-string content allows, stdout empty,
stderr naming generic-secret-assignment on blocks.
Plus the Hermes translator (20 checks): Hermes's snake_case
pre_tool_call events — write_file content secret/clean,
write_file text secret/clean, patch secret under all six
spellings, patch via the edits array (secret, clean, secret in
the second entry), read_file and terminal allow, a camelCase
write secret and a camelCase patch secret (the fallback), a
write_file with no content allows — plus malformed JSON allows
and non-string content allows, stdout empty, stderr naming
generic-secret-assignment on blocks.

The planted triggers are built from fragments, the same way the
hook builds its own patterns from parts: no planted trigger
appears literally in this file, or the hook would flag this file
itself. A planted secret value is a random-looking test string,
never a real credential.
"""
import json
import os
import secrets
import subprocess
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
        # A test-run log, not a hand edit: when a run has failures,
        # its tracebacks quote other files' generated markers (as
        # escaped JSON). The hook must not flag the log for quoting
        # them — see core/hooks/studio-check.py: _scan_generated.
        "name": "generated-marker-quoted-in-run-log",
        "check": "hand-edited-generated-file",
        "severity": "BLOCK",
        "clean": {"studio-tests/last-run.json":
                  '{\n  "failed": 1,\n  "failures": [\n    {\n      "error": "AssertionError: '
                  '<!-- DO NOT EDIT \u2014 generated by scripts/'
                  'sync_harnesses.py from core/ -->\n"\n    }\n  ]\n}\n'},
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


class TestStagedFallback(unittest.TestCase):
    """No files + nothing on stdin -> the staged files (Phase 14).

    Git runs pre-commit hooks with stdin from /dev/null, so a bare
    hook installed as .git/hooks/pre-commit used to check nothing
    and pass every commit. The hook now falls back to `git diff
    --cached --name-only`. These tests stage files with `git add`
    (which runs no hook) and invoke the hook directly with
    stdin=DEVNULL — no repo hook is ever installed or executed.
    The planted secret is built from fragments at runtime, so no
    trigger appears literally in this file.
    """

    def _run_hook_no_args(self, tmp):
        proc = subprocess.run(
            [python(), HOOK], cwd=tmp, stdin=subprocess.DEVNULL,
            capture_output=True, text=True, timeout=60)
        return proc.returncode, proc.stdout

    def test_staged_fallback(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        cases = (
            ("staged-secret-blocks",
             {"planted.py": planted, "clean.py": "print(\"hello\")\n"},
             1, "BLOCKED:"),
            ("staged-clean-passes",
             {"clean.py": "print(\"hello\")\n"},
             0, "OK: 1 file(s) checked"),
            ("nothing-staged-passes",
             {},
             0, "OK: 0 file(s) checked"),
        )
        for name, files, expected_code, expected_line in cases:
            with self.subTest(case=name):
                with tempfile.TemporaryDirectory(
                        prefix="devpeak-hook-staged-") as tmp:
                    code, _out, _err = run_cli(["git", "init", "-q", tmp],
                                               cwd=tmp)
                    self.assertEqual(code, 0, "git init failed")
                    for rel, content in files.items():
                        with open(os.path.join(tmp, rel), "w",
                                  encoding="utf-8") as handle:
                            handle.write(content)
                    if files:
                        code, _out, _err = run_cli(
                            ["git", "add"] + sorted(files), cwd=tmp)
                        self.assertEqual(code, 0, "git add failed")
                    code, out = self._run_hook_no_args(tmp)
                    self.assertEqual(
                        code, expected_code,
                        "staged case %s exited %d, expected %d:\n%s"
                        % (name, code, expected_code, out))
                    self.assertIn(expected_line, out,
                                  "staged case %s did not print %r:\n%s"
                                  % (name, expected_line, out))


class TestGeminiHookMode(unittest.TestCase):
    """--json-hook: the BeforeTool JSON protocol (Wave 1 Gemini).

    Gemini CLI calls the hook with one JSON event on stdin and
    reads exactly one JSON object on stdout. A BLOCK finding must
    answer {"decision": "deny"} and exit 0; everything else
    answers {"decision": "allow"} and exits 0 — the CLI blocks on
    a deny, and a non-zero exit would only be a warning. The
    planted secret is built from fragments at runtime, so no
    trigger appears literally in this file.
    """

    def _run_gemini_hook(self, event_text, tmp):
        proc = subprocess.run(
            [python(), HOOK, "--json-hook"], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input):
        return {
            "session_id": "studio-test",
            "transcript_path": "/tmp/devpeak-test-transcript.json",
            "cwd": "/tmp",
            "hook_event_name": "BeforeTool",
            "timestamp": "2026-12-01T00:00:00Z",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_gemini_hook_mode(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-gemini-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            cases = (
                ("write-file-secret-denies", "write_file",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": planted}, "deny"),
                ("write-file-clean-allows", "write_file",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": "print(\"hello devpeak\")\n"}, "allow"),
                ("replace-secret-denies", "replace",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, "deny"),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    code, out, _err = self._run_gemini_hook(
                        json.dumps(self._event(tool, tool_input)), tmp)
                    self.assertEqual(code, 0,
                                     "%s exited %d, expected 0:\n%s"
                                     % (name, code, out))
                    try:
                        answer = json.loads(out)
                    except ValueError:
                        self.fail("%s: stdout is not one JSON object:\n%s"
                                  % (name, out))
                    self.assertEqual(
                        answer.get("decision"), want,
                        "%s answered %r, expected %r:\n%s"
                        % (name, answer.get("decision"), want, out))
                    if want == "deny":
                        self.assertTrue(
                            answer.get("reason"),
                            "%s denied without a reason:\n%s" % (name, out))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_gemini_hook("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0:\n%s"
                                 % (code, out))
                self.assertEqual(json.loads(out).get("decision"), "allow",
                                 "malformed event was not allowed:\n%s" % out)
            with self.subTest(case="non-string-content-allows"):
                # A write_file event whose content is not a string
                # must not crash the hook — allow, exit 0.
                event = self._event("write_file",
                                    {"file_path": os.path.join(tmp, "new.py"),
                                     "content": 42})
                code, out, _err = self._run_gemini_hook(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0:\n%s"
                                 % (code, out))
                self.assertEqual(json.loads(out).get("decision"), "allow",
                                 "non-string content was not allowed:\n%s"
                                 % out)


class TestQoderHookMode(unittest.TestCase):
    """--qoder-hook: the PreToolUse exit-code protocol (Wave 1 Qoder).

    Qoder CLI calls the hook with one JSON event on stdin. A BLOCK
    finding must exit 2 with the reason on stderr (the CLI feeds
    stderr back to the agent and blocks the call); everything else
    exits 0 and stays silent on stdout. The planted secret is built
    from fragments at runtime, so no trigger appears literally in
    this file.
    """

    def _run_qoder_hook(self, event_text, tmp):
        proc = subprocess.run(
            [python(), HOOK, "--qoder-hook"], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input):
        return {
            "session_id": "studio-test",
            "transcript_path": "/tmp/devpeak-test-transcript.json",
            "cwd": "/tmp",
            "hook_event_name": "PreToolUse",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_qoder_hook_mode(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-qoder-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            cases = (
                ("write-secret-blocks", "Write",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": planted}, 2),
                ("write-clean-allows", "Write",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": "print(\"hello devpeak\")\n"}, 0),
                ("edit-secret-blocks", "Edit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    code, out, err = self._run_qoder_hook(
                        json.dumps(self._event(tool, tool_input)), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_qoder_hook("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0:\n%s"
                                 % (code, _err))
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string must
                # not crash the hook — allow, exit 0.
                event = self._event("Write",
                                    {"file_path": os.path.join(tmp, "new.py"),
                                     "content": 42})
                code, out, _err = self._run_qoder_hook(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0:\n%s"
                                 % (code, _err))


class TestKimiHookMode(unittest.TestCase):
    """--qoder-hook, fed Kimi Code CLI PreToolUse events (Wave 1 Kimi).

    Kimi Code has no project-level hook file, so the hook reaches
    it as a snippet the user appends to ~/.kimi-code/config.toml
    (adapters/kimi/hooks-config.toml.tmpl) — and it reuses the
    --qoder-hook mode verbatim, because Kimi's PreToolUse JSON
    shape (hook_event_name, session_id, client_type, cwd,
    tool_name, tool_input) and its exit-2-blocks / exit-0-allows
    protocol match Qoder's exactly. The one difference is the
    target field: Kimi's Write takes `path`, not `file_path`,
    and its Edit takes `path`, `old_string`, `new_string`
    (official tools reference, 2026-12-01). _read_hook_event
    accepts `path` as the fallback — without it these events
    would resolve no path and be allowed, so the hook would
    silently never fire for Kimi. The planted secret is built
    from fragments at runtime, so no trigger appears literally
    in this file.
    """

    def _run_kimi_hook(self, event_text, tmp):
        proc = subprocess.run(
            [python(), HOOK, "--qoder-hook"], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input):
        # Kimi's event shape: no transcript_path, client_type
        # present, and the target field is `path`.
        return {
            "session_id": "studio-test",
            "client_type": "cli",
            "cwd": "/tmp",
            "hook_event_name": "PreToolUse",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_kimi_hook_mode(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-kimi-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            cases = (
                ("write-secret-blocks", "Write",
                 {"path": os.path.join(tmp, "new.py"),
                  "content": planted}, 2),
                ("write-clean-allows", "Write",
                 {"path": os.path.join(tmp, "new.py"),
                  "content": "print(\"hello devpeak\")\n"}, 0),
                ("edit-secret-blocks", "Edit",
                 {"path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    code, out, err = self._run_kimi_hook(
                        json.dumps(self._event(tool, tool_input)), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_kimi_hook("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0:\n%s"
                                 % (code, _err))
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string must
                # not crash the hook — allow, exit 0.
                event = self._event("Write",
                                    {"path": os.path.join(tmp, "new.py"),
                                     "content": 42})
                code, out, _err = self._run_kimi_hook(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0:\n%s"
                                 % (code, _err))
            with self.subTest(case="file_path-still-works"):
                # The fallback must not break the Qoder shape: an
                # event carrying file_path still resolves and blocks.
                event = self._event("Write",
                                    {"file_path": os.path.join(tmp, "new.py"),
                                     "content": planted})
                code, _out, err = self._run_kimi_hook(
                    json.dumps(event), tmp)
                self.assertEqual(code, 2,
                                 "file_path event exited %d, expected 2:\n%s"
                                 % (code, err))


class TestVscodeTranslator(unittest.TestCase):
    """scripts/vscode_hook_translate.py: Copilot preToolUse -> --qoder-hook.

    VS Code / Copilot calls the hook with one JSON event on stdin
    and reads one JSON object on stdout (permissionDecision). The
    translator normalises the event — PascalCase PreToolUse with
    snake_case fields and Claude tool names, or camelCase
    preToolUse with runtime tool names (create/edit/bash) and
    filePath — into the hook's --qoder-hook shape, and translates
    the exit code back: exit 2 blocks (deny + the hook's reason),
    exit 0 allows ({} — no decision). Copilot hooks are fail-closed
    on errors, so the translator ALWAYS exits 0 and prints exactly
    one JSON object, failing open on engine errors, timeouts and
    malformed input; diagnostics go to stderr only. The planted
    secret is built from fragments at runtime, so no trigger
    appears literally in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "vscode_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _pascal_event(tool_name, tool_input, tmp):
        return {
            "session_id": "studio-test",
            "cwd": tmp,
            "hook_event_name": "PreToolUse",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    @staticmethod
    def _camel_event(tool_name, tool_input, tmp):
        # Copilot's camelCase shape: runtime tool names, filePath.
        return {
            "sessionId": "studio-test",
            "cwd": tmp,
            "hookEventName": "preToolUse",
            "toolName": tool_name,
            "toolInput": tool_input,
        }

    def test_vscode_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-vscode-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            new_file = os.path.join(tmp, "new.py")
            cases = (
                ("write-secret-blocks", "pascal", "Write",
                 {"file_path": new_file, "content": planted}, "deny"),
                ("write-clean-allows", "pascal", "Write",
                 {"file_path": new_file,
                  "content": "print(\"hello devpeak\")\n"}, None),
                ("edit-secret-blocks", "pascal", "Edit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, "deny"),
                ("write-secret-path-spelling", "pascal", "Write",
                 {"path": new_file, "content": planted}, "deny"),
                ("camelcase-create-secret-blocks", "camel", "create",
                 {"filePath": new_file, "content": planted}, "deny"),
                ("bash-tool-allows", "pascal", "Bash",
                 {"command": "ls"}, None),
                ("read-tool-allows", "pascal", "Read",
                 {"file_path": target}, None),
            )
            for name, shape, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    event = (self._pascal_event(tool, tool_input, tmp)
                             if shape == "pascal"
                             else self._camel_event(tool, tool_input, tmp))
                    code, out, err = self._run_translator(
                        json.dumps(event), tmp)
                    self.assertEqual(code, 0,
                                     "%s exited %d, expected 0:\\n%s"
                                     % (name, code, err))
                    self.assertEqual(len(out.strip().splitlines()), 1,
                                     "%s printed more than one JSON "
                                     "object on stdout:\\n%s" % (name, out))
                    answer = json.loads(out)
                    self.assertIsInstance(answer, dict,
                                          "%s stdout is not a JSON "
                                          "object:\\n%s" % (name, out))
                    decision = answer.get("permissionDecision")
                    self.assertEqual(decision, want,
                                     "%s answered %r, expected %r:\\n%s"
                                     % (name, decision, want, out))
                    if want == "deny":
                        self.assertIn("generic-secret-assignment",
                                      answer.get("permissionDecisionReason",
                                                 ""),
                                      "%s denied but its reason did not "
                                      "name the check:\\n%s" % (name, out))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(json.loads(out), {},
                                 "malformed event did not answer {}:\\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string must
                # not crash the translator — allow, exit 0.
                event = self._pascal_event(
                    "Write", {"file_path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(json.loads(out), {},
                                 "non-string content did not answer {}:\\n%s"
                                 % out)


class TestQwenHookMode(unittest.TestCase):
    """--qoder-hook, fed Qwen Code CLI PreToolUse events (Wave 2 Qwen).

    Qwen Code's PreToolUse JSON shape (hook_event_name, session_id,
    transcript_path, cwd, tool_name, tool_input) and its exit-2-blocks
    / exit-0-allows protocol match Qoder's exactly — but its tools
    are named write_file / edit / replace (the legacy edit name),
    not Write / Edit (official tools reference, packages/core/src/
    tools/tool-names.ts, 2026-12-01). The hook's --qoder-hook mode
    maps them onto Write/Edit before the dispatch — without the
    alias these events would fall through to the allow branch and
    the hook would silently never fire for Qwen. The planted secret
    is built from fragments at runtime, so no trigger appears
    literally in this file. The 8 cases below are the durable form
    of the 8/8 hand probe in
    workspace/devpeak-live-tests-proof/wave2-qwen/hook-qwen-runs.log.
    """

    def _run_qwen_hook(self, event_text, tmp):
        proc = subprocess.run(
            [python(), HOOK, "--qoder-hook"], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input):
        # Qwen's event shape: transcript_path present, and the
        # target field is `file_path` (like Qoder, unlike Kimi).
        return {
            "session_id": "studio-test",
            "transcript_path": "/tmp/t.json",
            "cwd": "/tmp",
            "hook_event_name": "PreToolUse",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_qwen_hook_mode(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-qwen-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            cases = (
                ("write_file-secret-blocks", "write_file",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": planted}, 2),
                ("write_file-clean-allows", "write_file",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": "print(\"hello devpeak\")\n"}, 0),
                ("edit-secret-blocks", "edit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("replace-secret-blocks", "replace",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("Write-regression", "Write",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": planted}, 2),
                ("Edit-regression", "Edit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("write_file-non-string-content-allows", "write_file",
                 {"file_path": os.path.join(tmp, "new.py"),
                  "content": 42}, 0),
                ("unknown-tool-allows", "read_file",
                 {"file_path": os.path.join(tmp, "new.py")}, 0),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    code, out, err = self._run_qwen_hook(
                        json.dumps(self._event(tool, tool_input)), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_qwen_hook("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0:\n%s"
                                 % (code, _err))


class TestKiroTranslator(unittest.TestCase):
    """scripts/kiro_hook_translate.py: Kiro PreToolUse -> --qoder-hook.

    Kiro calls the hook with one JSON event on stdin
    (hook_event_name, cwd, session_id, tool_name, tool_input —
    kiro.dev/docs/hooks/types/) and blocks on the exit code: exit 2
    blocks the triggering event, exit 0 allows. The translator maps
    Kiro's V3 write tools — fs_write / fs_append onto Write,
    str_replace onto Edit (the old and new text applied in memory
    first) — and passes the hook engine's exit code straight through,
    with the reason on stderr and nothing on stdout. Kiro's tools
    doc names str_replace but not its input fields, so the
    translator accepts old_string/new_string, old_str/new_str,
    old_text/new_text and the LIVE camelCase spellings
    oldStr/newStr and oldText/newText (golden run 2026-12-02:
    the CLI sends oldStr/newStr) and normalises the first pair
    found — all five spellings are probed here. Write content
    is read from `text` (the live fs_write/fs_append shape)
    with `content` as a fallback. Only write tools reach the
    hook; read_file and delete_file allow without invoking it. The
    translator is fail-open by design: malformed input, a missing
    hook file, a timeout or a crash exits 0. The planted secret is
    built from fragments at runtime, so no trigger appears
    literally in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "kiro_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input, tmp):
        return {
            "hook_event_name": "PreToolUse",
            "cwd": tmp,
            "session_id": "studio-test",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_kiro_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-kiro-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            new_file = os.path.join(tmp, "new.py")
            cases = (
                ("fs-write-secret-blocks", "fs_write",
                 {"path": new_file, "content": planted}, 2),
                ("fs-write-clean-allows", "fs_write",
                 {"path": new_file,
                  "content": "print(\"hello devpeak\")\n"}, 0),
                # Live shapes (golden run 2026-12-02, transcripts
                # probe-hook-a/b.jsonl): fs_write/fs_append carry
                # the content in `text`, str_replace in camelCase
                # `oldStr`/`newStr` — a secret in any of them must
                # block, a clean write in `text` must allow.
                ("fs-write-text-secret-blocks", "fs_write",
                 {"path": new_file, "text": planted}, 2),
                ("fs-write-text-clean-allows", "fs_write",
                 {"path": new_file,
                  "text": "print(\"hello devpeak\")\n"}, 0),
                ("fs-append-text-secret-blocks", "fs_append",
                 {"path": target, "text": planted}, 2),
                ("str-replace-oldStr-secret-blocks", "str_replace",
                 {"path": target, "oldStr": "x = 1\n",
                  "newStr": planted}, 2),
                ("str-replace-oldText-secret-blocks", "str_replace",
                 {"path": target, "oldText": "x = 1\n",
                  "newText": planted}, 2),
                ("fs-append-secret-blocks", "fs_append",
                 {"path": target, "content": planted}, 2),
                ("str-replace-old-string-secret-blocks", "str_replace",
                 {"path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("str-replace-old-str-secret-blocks", "str_replace",
                 {"path": target, "old_str": "x = 1\n",
                  "new_str": planted}, 2),
                ("str-replace-old-text-secret-blocks", "str_replace",
                 {"path": target, "old_text": "x = 1\n",
                  "new_text": planted}, 2),
                ("fs-write-secret-file-path-spelling", "fs_write",
                 {"file_path": new_file, "content": planted}, 2),
                ("read-file-allows", "read_file",
                 {"path": target}, 0),
                ("delete-file-allows", "delete_file",
                 {"path": target}, 0),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    code, out, err = self._run_translator(
                        json.dumps(self._event(tool, tool_input, tmp)),
                        tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
                    if want == 0:
                        self.assertEqual(err, "",
                                         "%s allowed but printed on "
                                         "stderr:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "malformed event printed on stdout:\\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A fs_write event whose content is not a string
                # must not crash the translator — allow, exit 0.
                event = self._event(
                    "fs_write", {"path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "non-string content printed on stdout:\\n%s"
                                 % out)


class TestCodeBuddyTranslator(unittest.TestCase):
    """scripts/codebuddy_hook_translate.py: CodeBuddy PreToolUse
    -> --qoder-hook.

    CodeBuddy calls the hook with one JSON event on stdin
    (hook_event_name, cwd, session_id, tool_name, tool_input —
    workbuddy.ai/docs/cli/hooks) and blocks on the exit code:
    exit 2 blocks the triggering event, exit 0 allows. The
    translator maps CodeBuddy's Write / Edit (and the notebook
    variants NotebookWrite / NotebookEdit, which the "Write|Edit"
    matcher also catches — the matcher is a regex over tool names)
    onto the hook's Write / Edit and passes the hook engine's exit
    code straight through, with the reason on stderr and nothing
    on stdout. Write content is read from `content` (the hooks
    reference's own PreToolUse example shows Write's tool_input
    as {file_path, content}) with `text` as a fallback. Edit's
    input fields are NOT documented — the hooks reference shows
    only Write's shape — so the translator accepts
    old_string/new_string, old_str/new_str, old_text/new_text
    and the camelCase spellings oldStr/newStr and oldText/newText
    and normalises the first pair found; all five spellings are
    probed here. Only write tools reach the hook; Read and Bash
    allow without invoking it. The translator is fail-open by
    design: malformed input, a missing hook file, a timeout or a
    crash exits 0. The planted secret is built from fragments at
    runtime, so no trigger appears literally in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "codebuddy_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input, tmp):
        return {
            "hook_event_name": "PreToolUse",
            "cwd": tmp,
            "session_id": "studio-test",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_codebuddy_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-codebuddy-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            new_file = os.path.join(tmp, "new.py")
            cases = (
                ("write-content-secret-blocks", "Write",
                 {"file_path": new_file, "content": planted}, 2),
                ("write-content-clean-allows", "Write",
                 {"file_path": new_file,
                  "content": "print(\"hello devpeak\")\n"}, 0),
                # The hooks reference's PreToolUse example shows
                # Write's tool_input as {file_path, content} — the
                # `text` spelling is the translator's fallback,
                # probed the same way.
                ("write-text-secret-blocks", "Write",
                 {"file_path": new_file, "text": planted}, 2),
                ("write-text-clean-allows", "Write",
                 {"file_path": new_file,
                  "text": "print(\"hello devpeak\")\n"}, 0),
                # Edit's input fields are NOT documented (the
                # hooks reference shows only Write's shape), so
                # all five spellings the translator accepts are
                # probed — a secret in any of them must block.
                ("edit-old-string-secret-blocks", "Edit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("edit-old-str-secret-blocks", "Edit",
                 {"file_path": target, "old_str": "x = 1\n",
                  "new_str": planted}, 2),
                ("edit-old-text-secret-blocks", "Edit",
                 {"file_path": target, "old_text": "x = 1\n",
                  "new_text": planted}, 2),
                ("edit-oldStr-secret-blocks", "Edit",
                 {"file_path": target, "oldStr": "x = 1\n",
                  "newStr": planted}, 2),
                ("edit-oldText-secret-blocks", "Edit",
                 {"file_path": target, "oldText": "x = 1\n",
                  "newText": planted}, 2),
                # The "Write|Edit" matcher is a regex over tool
                # names, so NotebookWrite / NotebookEdit are
                # caught too — and must block when they carry
                # checkable content.
                ("notebook-write-secret-blocks", "NotebookWrite",
                 {"file_path": new_file, "content": planted}, 2),
                ("notebook-edit-secret-blocks", "NotebookEdit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("read-allows", "Read",
                 {"file_path": target}, 0),
                ("bash-allows", "Bash",
                 {"command": "ls"}, 0),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    code, out, err = self._run_translator(
                        json.dumps(self._event(tool, tool_input, tmp)),
                        tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
                    if want == 0:
                        self.assertEqual(err, "",
                                         "%s allowed but printed on "
                                         "stderr:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "malformed event printed on stdout:\\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string
                # must not crash the translator — allow, exit 0.
                event = self._event(
                    "Write", {"file_path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "non-string content printed on stdout:\\n%s"
                                 % out)


class TestGrokTranslator(unittest.TestCase):
    """scripts/grok_hook_translate.py: Grok PreToolUse
    -> --qoder-hook.

    Grok calls the hook with one JSON event on stdin
    (hookEventName, sessionId, cwd, workspaceRoot, toolName,
    toolInput — docs.grok.com/build/features/hooks, camelCase)
    and blocks on the exit code: exit 2 blocks the triggering
    event, exit 0 allows; anything else (timeout, crash,
    malformed output) is fail-open by Grok. The translator
    maps Grok's Write / Edit (and the notebook variants
    NotebookWrite / NotebookEdit, which the "Write|Edit"
    matcher also catches — the matcher is a regex over tool
    names) plus Grok's native `write` and `search_replace`
    tools onto the hook's Write / Edit and passes the hook
    engine's exit code straight through, with the reason on
    stderr and nothing on stdout. Write content is read from
    `content` with `text` as a fallback — Grok's hooks doc
    shows NO Write example at all (its only hook example is a
    Bash matcher), so the native tools' tool_input field names
    are UNVERIFIED and every spelling is covered. Edit's input
    fields are likewise NOT documented, so the translator
    accepts old_string/new_string, old_str/new_str,
    old_text/new_text and the camelCase spellings oldStr/newStr
    and oldText/newText and normalises the first pair found;
    all five spellings are probed here. The translator also
    accepts the snake_case event shape (hook_event_name /
    session_id / tool_name / tool_input) as a fallback for a
    Claude-shaped event — Grok reads Claude Code hook files
    too, so that shape is a real possibility. Only write tools
    reach the hook; read_file and bash allow without invoking
    it. The translator is fail-open by design: malformed input,
    a missing hook file, a timeout or a crash exits 0. The
    planted secret is built from fragments at runtime, so no
    trigger appears literally in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "grok_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input, tmp):
        return {
            "hookEventName": "PreToolUse",
            "cwd": tmp,
            "workspaceRoot": tmp,
            "sessionId": "studio-test",
            "toolName": tool_name,
            "toolInput": tool_input,
        }

    @staticmethod
    def _snake_event(tool_name, tool_input, tmp):
        return {
            "hook_event_name": "PreToolUse",
            "cwd": tmp,
            "session_id": "studio-test",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    def test_grok_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-grok-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write("x = 1\n")
            new_file = os.path.join(tmp, "new.py")
            cases = (
                ("write-content-secret-blocks", "Write",
                 {"file_path": new_file, "content": planted}, 2),
                ("write-content-clean-allows", "Write",
                 {"file_path": new_file,
                  "content": "print(\"hello devpeak\")\n"}, 0),
                # Grok's hooks doc shows NO Write example — the
                # `text` spelling is the translator's fallback,
                # probed the same way.
                ("write-text-secret-blocks", "Write",
                 {"file_path": new_file, "text": planted}, 2),
                ("write-text-clean-allows", "Write",
                 {"file_path": new_file,
                  "text": "print(\"hello devpeak\")\n"}, 0),
                # Edit's input fields are NOT documented (the
                # hooks doc shows only a Bash-matcher example), so
                # all five spellings the translator accepts are
                # probed — a secret in any of them must block.
                ("edit-old-string-secret-blocks", "Edit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("edit-old-str-secret-blocks", "Edit",
                 {"file_path": target, "old_str": "x = 1\n",
                  "new_str": planted}, 2),
                ("edit-old-text-secret-blocks", "Edit",
                 {"file_path": target, "old_text": "x = 1\n",
                  "new_text": planted}, 2),
                ("edit-oldStr-secret-blocks", "Edit",
                 {"file_path": target, "oldStr": "x = 1\n",
                  "newStr": planted}, 2),
                ("edit-oldText-secret-blocks", "Edit",
                 {"file_path": target, "oldText": "x = 1\n",
                  "newText": planted}, 2),
                # The "Write|Edit" matcher is a regex over tool
                # names, so NotebookWrite / NotebookEdit are
                # caught too — and must block when they carry
                # checkable content.
                ("notebook-write-secret-blocks", "NotebookWrite",
                 {"file_path": new_file, "content": planted}, 2),
                ("notebook-edit-secret-blocks", "NotebookEdit",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                # Grok's native tools, named explicitly in the
                # hook file's matcher — their input shapes are
                # likewise undocumented, so the same spellings
                # are probed for them.
                ("native-write-secret-blocks", "write",
                 {"file_path": new_file, "content": planted}, 2),
                ("native-search-replace-secret-blocks",
                 "search_replace",
                 {"file_path": target, "old_string": "x = 1\n",
                  "new_string": planted}, 2),
                ("read-file-allows", "read_file",
                 {"file_path": target}, 0),
                ("bash-allows", "bash",
                 {"command": "ls"}, 0),
                # The snake_case fallback: a Claude-shaped event
                # must block the same way.
                ("snake-case-write-secret-blocks", "Write",
                 {"file_path": new_file, "content": planted}, 2,
                 True),
            )
            for case in cases:
                name, tool, tool_input, want = case[:4]
                snake = len(case) > 4 and case[4]
                with self.subTest(case=name):
                    event = (self._snake_event(tool, tool_input, tmp)
                             if snake
                             else self._event(tool, tool_input, tmp))
                    code, out, err = self._run_translator(
                        json.dumps(event), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
                    if want == 0:
                        self.assertEqual(err, "",
                                         "%s allowed but printed on "
                                         "stderr:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "malformed event printed on stdout:\\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string
                # must not crash the translator — allow, exit 0.
                event = self._event(
                    "Write", {"file_path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "non-string content printed on stdout:\\n%s"
                                 % out)


class TestPiTranslator(unittest.TestCase):
    """scripts/pi_hook_translate.py: Pi tool_call
    -> --qoder-hook.

    Pi calls the extension's `pi.on("tool_call", ...)` handler
    before a tool executes (docs.pi.dev/latest/extensions), and
    the DevPeak extension forwards the event to this translator
    as one JSON object on stdin (toolName, toolInput, cwd —
    built by the extension from event.toolName / event.input).
    The translator maps Pi's lowercase `write` / `edit` tools
    onto the hook's Write / Edit and passes the hook engine's
    exit code straight through (exit 2 blocks, 0 allows), with
    the reason on stderr and nothing on stdout. Write content
    is read from `content` with `text` as a fallback. Edit's
    current input is {path, edits: [{oldText, newText}]} — the
    translator runs one engine call per edits entry (the engine
    verifies each Edit's old text against the target file, so
    joining entries would make the joined old text match no
    file and the check would be skipped) — and the flat
    old/new spellings under all five forms are accepted too,
    for the older {path, oldText, newText} shape. The live Pi
    tool_input shape is unprobed (no Pi install on this
    machine), so every spelling is covered. Only write/edit
    reach the translator; read, bash, grep and the rest allow
    without invoking it. The translator is fail-open by
    design: malformed input, a missing hook file, a timeout or
    a crash exits 0. The planted secret is built from fragments
    at runtime, so no trigger appears literally in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "pi_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input, tmp):
        return {
            "toolName": tool_name,
            "toolInput": tool_input,
            "cwd": tmp,
        }

    def test_pi_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-pi-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                # Both lines: the edits-array case edits the
                # second line too, and each entry's old text
                # must be in the file for the engine to check it.
                handle.write('print("hello devpeak")\n'
                             'print("goodbye devpeak")\n')
            new_file = os.path.join(tmp, "new.py")
            old = 'print("hello devpeak")\n'
            old2 = 'print("goodbye devpeak")\n'
            cases = (
                ("write-content-secret-blocks", "write",
                 {"path": new_file, "content": planted}, 2),
                ("write-content-clean-allows", "write",
                 {"path": new_file,
                  "content": 'print("hello devpeak")\n'}, 0),
                # The `text` spelling is the translator's
                # fallback, probed the same way.
                ("write-text-secret-blocks", "write",
                 {"path": new_file, "text": planted}, 2),
                ("write-text-clean-allows", "write",
                 {"path": new_file,
                  "text": 'print("hello devpeak")\n'}, 0),
                # Edit's current input is the edits array — one
                # engine call per entry, so a secret in the
                # second entry must block too.
                ("edit-edits-array-secret-blocks", "edit",
                 {"path": target,
                  "edits": [{"oldText": old, "newText": planted}]},
                 2),
                ("edit-edits-array-clean-allows", "edit",
                 {"path": target,
                  "edits": [{"oldText": old,
                             "newText": 'print("hello pi")\n'}]},
                 0),
                ("edit-edits-array-second-secret-blocks", "edit",
                 {"path": target,
                  "edits": [{"oldText": old,
                             "newText": 'print("hello pi")\n'},
                            {"oldText": old2, "newText": planted}]},
                 2),
                # The flat shape (older docs) under all five
                # spellings the translator accepts — a secret in
                # any of them must block.
                ("edit-old-string-secret-blocks", "edit",
                 {"path": target, "old_string": old,
                  "new_string": planted}, 2),
                ("edit-old-str-secret-blocks", "edit",
                 {"path": target, "old_str": old,
                  "new_str": planted}, 2),
                ("edit-old-text-secret-blocks", "edit",
                 {"path": target, "old_text": old,
                  "new_text": planted}, 2),
                ("edit-oldStr-secret-blocks", "edit",
                 {"path": target, "oldStr": old,
                  "newStr": planted}, 2),
                ("edit-oldText-secret-blocks", "edit",
                 {"path": target, "oldText": old,
                  "newText": planted}, 2),
                # Non-write tools allow without invoking the hook.
                ("read-allows", "read",
                 {"path": target}, 0),
                ("bash-allows", "bash",
                 {"command": "ls"}, 0),
                ("grep-allows", "grep",
                 {"pattern": "x"}, 0),
                # A write with no checkable content, and an edit
                # with no new text, allow rather than blocking
                # on a guess.
                ("write-no-content-allows", "write",
                 {"path": new_file}, 0),
                ("edit-no-new-allows", "edit",
                 {"path": target,
                  "edits": [{"oldText": old}]}, 0),
            )
            for name, tool, tool_input, want in cases:
                with self.subTest(case=name):
                    event = self._event(tool, tool_input, tmp)
                    code, out, err = self._run_translator(
                        json.dumps(event), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
                    if want == 0:
                        self.assertEqual(err, "",
                                         "%s allowed but printed on "
                                         "stderr:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "malformed event printed on stdout:\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string
                # must not crash the translator — allow, exit 0.
                event = self._event(
                    "write", {"path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "non-string content printed on stdout:\n%s"
                                 % out)


class TestAdalTranslator(unittest.TestCase):
    """scripts/adal_hook_translate.py: Adal PreToolUse
    -> --qoder-hook.

    AdaL calls the hook with one JSON event on stdin
    (session_id, cwd, hook_event_name, transcript_path,
    tool_name, tool_input — docs.sylph.ai/customize/
    lifecycle-hooks, snake_case) and blocks on the exit
    code: exit 2 blocks the tool (the message appears in
    the agent output), exit 0 allows; any other exit,
    timeout or launch failure is fail-open by AdaL ("Script
    failures and timeouts are intentionally fail-open: they
    do not block the agent"). The translator maps AdaL's
    create_file / rewrite_file / replace_by_string /
    edit_file onto the hook's Write / Edit and passes the
    hook engine's exit code straight through, with the
    reason on stderr and nothing on stdout. Write content
    is read from `content` with `text` as a fallback —
    AdaL's hooks doc shows NO Write example at all (its
    examples are a Bash matcher and an `edit_file`
    PostToolUse matcher), so the write/edit tools'
    tool_input field names are UNVERIFIED and every
    spelling is covered. Edit's input is the `edits` array
    ([{oldText, newText}] — one engine call per entry,
    because the engine verifies each Edit's old text
    against the target file and joining entries would make
    the joined old text match no file and the check would
    be skipped; the Pi lesson) plus the flat old/new
    spellings under all five forms the translator accepts.
    `delete_lines` is deliberately NOT in the matcher (a
    deletion carries no new content, so no secret can be
    introduced by it) and any other tool — read_file,
    bash, grep — allows without invoking the hook. The
    translator also accepts the camelCase event shape as
    a fallback, the same tolerance the Grok translator
    keeps. The translator is fail-open by design: malformed
    input, a missing hook file, a timeout or a crash exits
    0. The planted secret is built from fragments at
    runtime, so no trigger appears literally in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "adal_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input, tmp):
        return {
            "session_id": "studio-test",
            "cwd": tmp,
            "hook_event_name": "PreToolUse",
            "transcript_path": os.path.join(tmp, "transcript.jsonl"),
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    @staticmethod
    def _camel_event(tool_name, tool_input, tmp):
        return {
            "sessionId": "studio-test",
            "cwd": tmp,
            "hookEventName": "PreToolUse",
            "toolName": tool_name,
            "toolInput": tool_input,
        }

    def test_adal_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-adal-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                # Both lines: the edits-array case edits the
                # second line too, and each entry's old text
                # must be in the file for the engine to check it.
                handle.write('print("hello devpeak")\n'
                             'print("goodbye devpeak")\n')
            new_file = os.path.join(tmp, "new.py")
            old = 'print("hello devpeak")\n'
            old2 = 'print("goodbye devpeak")\n'
            cases = (
                ("create-file-content-secret-blocks", "create_file",
                 {"path": new_file, "content": planted}, 2),
                ("create-file-content-clean-allows", "create_file",
                 {"path": new_file,
                  "content": 'print("hello devpeak")\n'}, 0),
                # AdaL's hooks doc shows NO Write example — the
                # `text` spelling is the translator's fallback,
                # probed the same way.
                ("create-file-text-secret-blocks", "create_file",
                 {"path": new_file, "text": planted}, 2),
                ("create-file-text-clean-allows", "create_file",
                 {"path": new_file,
                  "text": 'print("hello devpeak")\n'}, 0),
                ("rewrite-file-secret-blocks", "rewrite_file",
                 {"path": new_file, "content": planted}, 2),
                # The flat shape under all five spellings the
                # translator accepts — a secret in any of them
                # must block. (replace_by_string is the Edit
                # spelling; edit_file is probed separately below.)
                ("replace-old-string-secret-blocks",
                 "replace_by_string",
                 {"path": target, "old_string": old,
                  "new_string": planted}, 2),
                ("replace-old-str-secret-blocks",
                 "replace_by_string",
                 {"path": target, "old_str": old,
                  "new_str": planted}, 2),
                ("replace-old-text-secret-blocks",
                 "replace_by_string",
                 {"path": target, "old_text": old,
                  "new_text": planted}, 2),
                ("replace-oldStr-secret-blocks",
                 "replace_by_string",
                 {"path": target, "oldStr": old,
                  "newStr": planted}, 2),
                ("replace-oldText-secret-blocks",
                 "replace_by_string",
                 {"path": target, "oldText": old,
                  "newText": planted}, 2),
                ("edit-file-secret-blocks", "edit_file",
                 {"path": target, "old_string": old,
                  "new_string": planted}, 2),
                # Edit's current input is the edits array — one
                # engine call per entry, so a secret in the
                # second entry must block too.
                ("replace-edits-array-secret-blocks",
                 "replace_by_string",
                 {"path": target,
                  "edits": [{"oldText": old, "newText": planted}]},
                 2),
                ("replace-edits-array-clean-allows",
                 "replace_by_string",
                 {"path": target,
                  "edits": [{"oldText": old,
                             "newText": 'print("hello adal")\n'}]},
                 0),
                ("replace-edits-array-second-secret-blocks",
                 "replace_by_string",
                 {"path": target,
                  "edits": [{"oldText": old,
                             "newText": 'print("hello adal")\n'},
                            {"oldText": old2, "newText": planted}]},
                 2),
                # Non-write tools allow without invoking the
                # hook — delete_lines carries no new content,
                # so no secret can be introduced by it.
                ("read-file-allows", "read_file",
                 {"path": target}, 0),
                ("bash-allows", "bash",
                 {"command": "ls"}, 0),
                ("delete-lines-allows", "delete_lines",
                 {"path": target, "lines": [1]}, 0),
                # The camelCase fallback: a camelCase-shaped
                # event must block the same way.
                ("camel-case-write-secret-blocks", "create_file",
                 {"path": new_file, "content": planted}, 2,
                 True),
                # A write with no checkable content allows
                # rather than blocking on a guess.
                ("create-file-no-content-allows", "create_file",
                 {"path": new_file}, 0),
            )
            for case in cases:
                name, tool, tool_input, want = case[:4]
                camel = len(case) > 4 and case[4]
                with self.subTest(case=name):
                    event = (self._camel_event(tool, tool_input, tmp)
                             if camel
                             else self._event(tool, tool_input, tmp))
                    code, out, err = self._run_translator(
                        json.dumps(event), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
                    if want == 0:
                        self.assertEqual(err, "",
                                         "%s allowed but printed on "
                                         "stderr:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "malformed event printed on stdout:\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string
                # must not crash the translator — allow, exit 0.
                event = self._event(
                    "create_file",
                    {"path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "non-string content printed on stdout:\n%s"
                                 % out)


class TestHermesTranslator(unittest.TestCase):
    """scripts/hermes_hook_translate.py: Hermes pre_tool_call
    -> --qoder-hook.

    Hermes calls the hook with one JSON event on stdin
    (hook_event_name, tool_name, tool_input, session_id, cwd,
    profile, extra — docs/.../user-guide/features/hooks,
    "Shell Hooks", snake_case) and blocks on the exit code:
    exit 2 blocks the tool (stderr, first 400 chars, becomes
    the reason when no stdout block JSON is present), exit 0
    allows; any other exit, timeout or launch failure is
    fail-open by Hermes ("malformed JSON, ordinary non-zero
    exit codes, and timeouts fail open by default"). The
    translator maps Hermes's write_file / patch onto the hook's
    Write / Edit and passes the hook engine's exit code
    straight through, with the reason on stderr and nothing on
    stdout. Write content is read from `content` with `text`
    as a fallback — the hooks doc's auto-format example reads
    `.tool_input.path`, and the tool reference lists
    `write_file(path, content)` / `patch(mode, path,
    old_string?, new_string?)`, so the write/edit tools'
    tool_input field names ARE documented for Hermes (unlike
    Adal) — but the translator still accepts the fallbacks:
    `file_path` / `filePath` for the path, `text` for Write
    content, and old/new under all six spellings. Edit's input
    is the `edits` array ([{oldText, newText}] — one engine
    call per entry, because the engine verifies each Edit's
    old text against the target file and joining entries would
    make the joined old text match no file and the check would
    be skipped; the Pi lesson) plus the flat old/new spellings
    under all six forms the translator accepts. `terminal` is
    deliberately NOT in the matcher (a terminal call carries a
    shell command, not file content, and the studio's hook
    checks write/edit content only) and any other tool —
    read_file, terminal, web, subagent, MCP — allows without
    invoking the hook. The translator also accepts the
    camelCase event shape as a fallback, the same tolerance
    the Grok / Adal translators keep. The translator is
    fail-open by design: malformed input, a missing hook file,
    a timeout or a crash exits 0. The planted secret is built
    from fragments at runtime, so no trigger appears literally
    in this file.
    """

    TRANSLATOR = os.path.join(ROOT, "scripts",
                              "hermes_hook_translate.py")

    def _run_translator(self, event_text, tmp):
        proc = subprocess.run(
            [python(), self.TRANSLATOR], cwd=tmp,
            input=event_text, capture_output=True, text=True,
            timeout=60)
        return proc.returncode, proc.stdout, proc.stderr

    @staticmethod
    def _event(tool_name, tool_input, tmp):
        return {
            "session_id": "studio-test",
            "cwd": tmp,
            "hook_event_name": "pre_tool_call",
            "tool_name": tool_name,
            "tool_input": tool_input,
        }

    @staticmethod
    def _camel_event(tool_name, tool_input, tmp):
        return {
            "sessionId": "studio-test",
            "cwd": tmp,
            "hookEventName": "pre_tool_call",
            "toolName": tool_name,
            "toolInput": tool_input,
        }

    def test_hermes_translator(self):
        planted = ("api_" + "key" + " = \"sk-live-"
                   + secrets.token_hex(24) + "\"\n")
        with tempfile.TemporaryDirectory(
                prefix="devpeak-hook-hermes-") as tmp:
            target = os.path.join(tmp, "config.py")
            with open(target, "w", encoding="utf-8") as handle:
                # Both lines: the edits-array case edits the
                # second line too, and each entry's old text
                # must be in the file for the engine to check it.
                handle.write('print("hello devpeak")\n'
                             'print("goodbye devpeak")\n')
            new_file = os.path.join(tmp, "new.py")
            old = 'print("hello devpeak")\n'
            old2 = 'print("goodbye devpeak")\n'
            cases = (
                ("write-file-content-secret-blocks", "write_file",
                 {"path": new_file, "content": planted}, 2),
                ("write-file-content-clean-allows", "write_file",
                 {"path": new_file,
                  "content": 'print("hello devpeak")\n'}, 0),
                # The `text` spelling is the translator's
                # fallback, probed the same way.
                ("write-file-text-secret-blocks", "write_file",
                 {"path": new_file, "text": planted}, 2),
                ("write-file-text-clean-allows", "write_file",
                 {"path": new_file,
                  "text": 'print("hello devpeak")\n'}, 0),
                # The flat shape under all six spellings the
                # translator accepts — a secret in any of them
                # must block.
                ("patch-old-string-secret-blocks",
                 "patch",
                 {"path": target, "old_string": old,
                  "new_string": planted}, 2),
                ("patch-old-str-secret-blocks",
                 "patch",
                 {"path": target, "old_str": old,
                  "new_str": planted}, 2),
                ("patch-old-text-secret-blocks",
                 "patch",
                 {"path": target, "old_text": old,
                  "new_text": planted}, 2),
                ("patch-oldStr-secret-blocks",
                 "patch",
                 {"path": target, "oldStr": old,
                  "newStr": planted}, 2),
                ("patch-oldText-secret-blocks",
                 "patch",
                 {"path": target, "oldText": old,
                  "newText": planted}, 2),
                ("patch-oldString-secret-blocks",
                 "patch",
                 {"path": target, "oldString": old,
                  "newString": planted}, 2),
                # Patch's current input is the edits array — one
                # engine call per entry, so a secret in the
                # second entry must block too.
                ("patch-edits-array-secret-blocks",
                 "patch",
                 {"path": target,
                  "edits": [{"oldText": old, "newText": planted}]},
                 2),
                ("patch-edits-array-clean-allows",
                 "patch",
                 {"path": target,
                  "edits": [{"oldText": old,
                             "newText": 'print("hello hermes")\n'}]},
                 0),
                ("patch-edits-array-second-secret-blocks",
                 "patch",
                 {"path": target,
                  "edits": [{"oldText": old,
                             "newText": 'print("hello hermes")\n'},
                            {"oldText": old2, "newText": planted}]},
                 2),
                # Non-write tools allow without invoking the
                # hook — terminal carries a shell command, not
                # file content, so no secret can be introduced
                # by it.
                ("read-file-allows", "read_file",
                 {"path": target}, 0),
                ("terminal-allows", "terminal",
                 {"command": "ls"}, 0),
                # The camelCase fallback: a camelCase-shaped
                # event must block the same way.
                ("camel-case-write-secret-blocks", "write_file",
                 {"filePath": new_file, "text": planted}, 2,
                 True),
                ("camel-case-patch-secret-blocks", "patch",
                 {"filePath": target, "oldString": old,
                  "newString": planted}, 2,
                 True),
                # A write with no checkable content allows
                # rather than blocking on a guess.
                ("write-file-no-content-allows", "write_file",
                 {"path": new_file}, 0),
            )
            for case in cases:
                name, tool, tool_input, want = case[:4]
                camel = len(case) > 4 and case[4]
                with self.subTest(case=name):
                    event = (self._camel_event(tool, tool_input, tmp)
                             if camel
                             else self._event(tool, tool_input, tmp))
                    code, out, err = self._run_translator(
                        json.dumps(event), tmp)
                    self.assertEqual(code, want,
                                     "%s exited %d, expected %d:\n%s"
                                     % (name, code, want, err))
                    self.assertEqual(out, "",
                                     "%s printed on stdout:\n%s"
                                     % (name, out))
                    if want == 2:
                        self.assertIn("generic-secret-assignment", err,
                                      "%s blocked but stderr did not name "
                                      "the check:\n%s" % (name, err))
                    if want == 0:
                        self.assertEqual(err, "",
                                         "%s allowed but printed on "
                                         "stderr:\n%s" % (name, err))
            with self.subTest(case="malformed-json-allows"):
                code, out, _err = self._run_translator("not json {", tmp)
                self.assertEqual(code, 0,
                                 "malformed event exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "malformed event printed on stdout:\n%s"
                                 % out)
            with self.subTest(case="non-string-content-allows"):
                # A Write event whose content is not a string
                # must not crash the translator — allow, exit 0.
                event = self._event(
                    "write_file",
                    {"path": new_file, "content": 42}, tmp)
                code, out, _err = self._run_translator(
                    json.dumps(event), tmp)
                self.assertEqual(code, 0,
                                 "non-string content exited %d, expected 0"
                                 % code)
                self.assertEqual(out, "",
                                 "non-string content printed on stdout:\n%s"
                                 % out)


if __name__ == "__main__":
    unittest.main()
