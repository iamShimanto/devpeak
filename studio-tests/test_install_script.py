"""Studio tests: the installer (install.sh).

install.sh is the one-command install for every harness view. These
tests run it for real — into fresh temp projects under
~/.tmp-devpeak-tests (never /tmp: 512M tmpfs, wiped on restart) with
a fake HOME, so the Zed global-skills copy lands in the sandbox too —
and prove, per harness, the same things scripts/fresh_install_test.py
proves for the manual copy:

- --list names all 19 harness ids, --help exits 0, an unknown
  harness exits 2;
- every copy in the fresh-install HARNESSES table lands in the
  project, with the roster counts matching core/ live (skills,
  agents, commands, rules — INDEX.md files excluded, they are roster
  indexes, not roster members);
- the hook wiring file the harness actually uses exists;
- for the five pre-commit harnesses (Codex, Zed, Trae, OpenClaw,
  Kilo Code) the git hook is installed as two copies — the shim
  byte-identical and executable, the studio_check package
  byte-identical — exactly as the fresh-install test installs it;
- for Zed, the global skills copy lands in ~/.agents/skills/.

The expectations come from the HARNESSES table itself (imported
from scripts/fresh_install_test.py), so a drift between install.sh
and that table fails here instead of silently.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import fresh_install_test as fresh  # noqa: E402

INSTALL_SH = os.path.join(ROOT, "install.sh")
BASE = os.path.expanduser("~/.tmp-devpeak-tests/install-tests")
PRECOMMIT_MODES = {
    "precommit", "zed-precommit", "trae-precommit",
    "openclaw-precommit", "kilo-precommit",
}


def core_count(kind):
    """Live roster count from core/ (INDEX.md excluded)."""
    if kind == "skills":
        base = os.path.join(ROOT, "core", "skills")
        return sum(1 for _d, _ds, fs in os.walk(base)
                   for f in fs if f == "SKILL.md")
    mapping = {"agents": "agents", "commands": "commands", "rules": "rules"}
    base = os.path.join(ROOT, "core", mapping[kind])
    return sum(1 for _d, _ds, fs in os.walk(base)
               for f in fs if f.endswith(".md") and f != "INDEX.md")


def count_files(base, suffix):
    if not os.path.isdir(base):
        return 0
    return sum(1 for _d, _ds, fs in os.walk(base)
               for f in fs if f.endswith(suffix))


class TestInstallScript(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(dir=BASE)
        self.home = os.path.join(self.tmp, "home")
        os.makedirs(self.home, exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_install(self, args):
        env = dict(os.environ)
        env["HOME"] = self.home
        proc = subprocess.run(
            ["bash", INSTALL_SH] + args,
            cwd=ROOT, env=env, capture_output=True, text=True,
            timeout=300)
        return proc.returncode, proc.stdout + proc.stderr

    def installer_ids(self):
        code, out = self.run_install(["--list"])
        self.assertEqual(code, 0, "--list must exit 0: %s" % out)
        ids = {}
        for line in out.splitlines():
            parts = line.split(None, 1)
            if len(parts) == 2:
                ids[parts[1].strip()] = parts[0].strip()
        return ids

    def test_list_help_unknown(self):
        ids = self.installer_ids()
        self.assertEqual(len(ids), 19,
                         "--list must name 19 harnesses, got %d" % len(ids))
        for harness in fresh.HARNESSES:
            with self.subTest(harness=harness["name"]):
                self.assertIn(harness["name"], ids,
                              "--list is missing %s" % harness["name"])
        code, _out = self.run_install(["--help"])
        self.assertEqual(code, 0, "--help must exit 0")
        code, _out = self.run_install(
            ["--harness", "no-such-harness", "--project",
             os.path.join(self.tmp, "x")])
        self.assertEqual(code, 2, "unknown harness must exit 2")

    def test_install_every_harness(self):
        ids = self.installer_ids()
        want = {"skills": core_count("skills"),
                "agents": core_count("agents"),
                "commands": core_count("commands"),
                "rules": core_count("rules")}
        for harness in fresh.HARNESSES:
            with self.subTest(harness=harness["name"]):
                harness_id = ids[harness["name"]]
                project = os.path.join(
                    self.tmp, "proj-" + harness_id)
                os.makedirs(project, exist_ok=True)
                if harness["hook_mode"] in PRECOMMIT_MODES:
                    subprocess.run(["git", "init", "-q", project],
                                   check=True, timeout=60)
                code, out = self.run_install(
                    ["--harness", harness_id, "--project", project])
                self.assertEqual(
                    code, 0,
                    "install.sh failed for %s: %s" % (harness["name"], out))
                for src, dest in harness["copies"]:
                    self.assertTrue(
                        os.path.exists(os.path.join(project, dest)),
                        "%s: copy %s -> %s missing"
                        % (harness["name"], src, dest))
                for rel, suffix in harness["counts"]:
                    # Kind by the last path component — NOT a substring
                    # test: ".agents/rules" contains "agents" but is a
                    # rules dir, and ".agents/commands" is commands.
                    leaf = os.path.basename(rel)
                    kind = ("skills" if leaf == "skills" else
                            "agents" if leaf == "agents" else
                            "commands" if leaf in ("commands", "prompts")
                            else "rules")
                    got = count_files(os.path.join(project, rel), suffix)
                    self.assertEqual(
                        got, want[kind],
                        "%s: %s has %d, core/ has %d"
                        % (harness["name"], rel, got, want[kind]))
                self.assertTrue(
                    os.path.isfile(
                        os.path.join(project, harness["hook_wiring"])),
                    "%s: hook wiring %s missing"
                    % (harness["name"], harness["hook_wiring"]))
                if harness["hook_mode"] in PRECOMMIT_MODES:
                    installed = os.path.join(
                        project, ".git", "hooks", "pre-commit")
                    self.assertTrue(os.path.isfile(installed),
                                    "%s: .git/hooks/pre-commit missing"
                                    % harness["name"])
                    self.assertTrue(os.access(installed, os.X_OK),
                                    "%s: .git/hooks/pre-commit not executable"
                                    % harness["name"])
                    with open(installed, "rb") as handle:
                        installed_bytes = handle.read()
                    with open(os.path.join(
                            ROOT, "core", "hooks",
                            "studio-check.py"), "rb") as handle:
                        want_bytes = handle.read()
                    self.assertEqual(
                        installed_bytes, want_bytes,
                        "%s: installed pre-commit differs from the shim"
                        % harness["name"])
                    package = os.path.join(
                        project, ".git", "hooks", "studio_check")
                    self.assertTrue(os.path.isdir(package),
                                    "%s: .git/hooks/studio_check missing"
                                    % harness["name"])
                    for name in sorted(os.listdir(os.path.join(
                            ROOT, "core", "hooks", "studio_check"))):
                        if not name.endswith(".py"):
                            continue
                        with open(os.path.join(package, name),
                                  "rb") as handle:
                            got_bytes = handle.read()
                        with open(os.path.join(
                                ROOT, "core", "hooks", "studio_check",
                                name), "rb") as handle:
                            want_bytes = handle.read()
                        self.assertEqual(
                            got_bytes, want_bytes,
                            "%s: studio_check/%s differs"
                            % (harness["name"], name))
                if harness["name"] == "Zed":
                    got = count_files(
                        os.path.join(self.home, ".agents", "skills"),
                        "SKILL.md")
                    self.assertEqual(
                        got, want["skills"],
                        "Zed: global skills copy has %d, core/ has %d"
                        % (got, want["skills"]))


if __name__ == "__main__":
    unittest.main()
