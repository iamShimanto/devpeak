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

Two more things are proved here:

- the hook engine: the settings files name a hook the installer
  must also copy, or the wired hook fails on a missing file.
  "direct" harnesses call core/hooks/studio-check.py straight from
  their settings; "translator:*" harnesses call a scripts/<file>
  translator, which resolves the engine as scripts/ -> repo root ->
  core/hooks/ — so both land in the project. The ENGINE map below
  mirrors install.sh; its source of truth is the wiring files
  themselves (.claude/settings.json, .codebuddy/settings.json,
  .kiro/hooks/devpeak.json, .grok/hooks/devpeak.json,
  .qwen/settings.json, .qoder/settings.json, .gemini/settings.json,
  .github/hooks/devpeak.json, .pi/extensions/devpeak-secret-scan.ts,
  the kimi/adal/hermes hook templates, .agents/hooks.json).
  Pre-commit harnesses get the .git hook instead; Cursor/OpenCode
  wires no hook file and gets no engine copy.
- --global: for the four harnesses whose global location is proved
  (Claude Code, Kilo Code, OpenClaw, Zed) the view lands in the
  harness's global dir with the full roster; the user's own files
  in those dirs survive (global copies MERGE, never wipe); Claude
  Code's settings file is never overwritten and the engine lands at
  ~/.devpeak/hooks/ with the hooks snippet printed; Kilo Code's
  rules snippet is printed for ~/.config/kilo/kilo.jsonc. Any other
  harness with --global exits 2, and --global with --project exits 2.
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
# What the hook wiring actually calls, by harness id. Mirrors the
# ENGINE variable in install.sh — see the module docstring for the
# source of truth (the wiring files themselves).
ENGINE = {
    "claude": "direct",
    "codex": "precommit",
    "antigravity": "direct",
    "gemini": "direct",
    "qoder": "direct",
    "kimi": "direct",
    "zed": "precommit",
    "vscode": "translator:vscode_hook_translate.py",
    "qwen": "direct",
    "trae": "precommit",
    "kiro": "translator:kiro_hook_translate.py",
    "codebuddy": "translator:codebuddy_hook_translate.py",
    "grok": "translator:grok_hook_translate.py",
    "openclaw": "precommit",
    "pi": "translator:pi_hook_translate.py",
    "adal": "translator:adal_hook_translate.py",
    "hermes": "translator:hermes_hook_translate.py",
    "kilocode": "precommit",
    "cursor-opencode": "none",
}
# --global is proved only for these four; the rest must exit 2.
GLOBAL_HARNESSES = ("claude", "kilocode", "openclaw", "zed")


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

    def assert_file_bytes(self, got_path, want_path, label):
        with open(got_path, "rb") as handle:
            got = handle.read()
        with open(want_path, "rb") as handle:
            want = handle.read()
        self.assertEqual(got, want, "%s differs" % label)

    def assert_engine_installed(self, project, harness_id):
        """The hook engine the wiring calls must be in the project."""
        mode = ENGINE[harness_id]
        engine_dir = os.path.join(project, "core", "hooks")
        if mode in ("direct",) or mode.startswith("translator:"):
            shim = os.path.join(engine_dir, "studio-check.py")
            self.assertTrue(os.path.isfile(shim),
                            "%s: core/hooks/studio-check.py missing"
                            % harness_id)
            self.assert_file_bytes(
                shim, os.path.join(ROOT, "core", "hooks",
                                   "studio-check.py"),
                "%s: installed studio-check.py" % harness_id)
            package = os.path.join(engine_dir, "studio_check")
            self.assertTrue(os.path.isdir(package),
                            "%s: core/hooks/studio_check missing"
                            % harness_id)
            for name in sorted(os.listdir(os.path.join(
                    ROOT, "core", "hooks", "studio_check"))):
                if not name.endswith(".py"):
                    continue
                self.assert_file_bytes(
                    os.path.join(package, name),
                    os.path.join(ROOT, "core", "hooks", "studio_check",
                                 name),
                    "%s: studio_check/%s" % (harness_id, name))
        if mode.startswith("translator:"):
            translator = mode.split(":", 1)[1]
            installed = os.path.join(project, "scripts", translator)
            self.assertTrue(os.path.isfile(installed),
                            "%s: scripts/%s missing"
                            % (harness_id, translator))
            self.assert_file_bytes(
                installed, os.path.join(ROOT, "scripts", translator),
                "%s: scripts/%s" % (harness_id, translator))
        if mode == "none":
            self.assertFalse(os.path.exists(engine_dir),
                             "%s: no hook is wired, core/hooks must not "
                             "be copied" % harness_id)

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
                self.assert_engine_installed(project, harness_id)


    def test_global_install(self):
        want = {"skills": core_count("skills"),
                "agents": core_count("agents"),
                "commands": core_count("commands"),
                "rules": core_count("rules")}
        # Global skills dirs per harness id (the merge target).
        global_skills = {
            "claude": os.path.join(self.home, ".claude", "skills"),
            "kilocode": os.path.join(self.home, ".kilo", "skills"),
            "openclaw": os.path.join(self.home, ".openclaw", "skills"),
            "zed": os.path.join(self.home, ".agents", "skills"),
        }
        for harness_id in GLOBAL_HARNESSES:
            with self.subTest(harness=harness_id):
                skills_dir = global_skills[harness_id]
                user_skill = os.path.join(skills_dir, "my-own-skill")
                os.makedirs(user_skill, exist_ok=True)
                with open(os.path.join(user_skill, "SKILL.md"),
                          "w") as handle:
                    handle.write("my stuff\n")
                if harness_id == "claude":
                    with open(os.path.join(self.home, ".claude",
                                           "settings.json"),
                              "w") as handle:
                        handle.write('{\n  "mcpServers": {"mine": {}}\n}\n')
                code, out = self.run_install(
                    ["--global", "--harness", harness_id])
                self.assertEqual(
                    code, 0,
                    "--global failed for %s: %s" % (harness_id, out))
                # The user's own skill survives the merge, next to
                # the full DevPeak roster.
                self.assertTrue(os.path.isfile(os.path.join(
                    user_skill, "SKILL.md")),
                    "%s: user skill lost by the global install"
                    % harness_id)
                got = count_files(skills_dir, "SKILL.md")
                self.assertEqual(
                    got, want["skills"] + 1,
                    "%s: global skills has %d, core/ has %d + 1 user"
                    % (harness_id, got, want["skills"]))
                if harness_id == "claude":
                    self.assertEqual(
                        count_files(os.path.join(
                            self.home, ".claude", "agents"), ".md"),
                        want["agents"],
                        "claude: global agents mismatch")
                    self.assertEqual(
                        count_files(os.path.join(
                            self.home, ".claude", "commands"), ".md"),
                        want["commands"],
                        "claude: global commands mismatch")
                    self.assertTrue(os.path.isfile(os.path.join(
                        self.home, ".claude", "CLAUDE.md")),
                        "claude: ~/.claude/CLAUDE.md missing")
                    self.assertFalse(os.path.exists(os.path.join(
                        self.home, ".claude", "AGENTS.md")),
                        "claude: AGENTS.md stays per-project")
                    engine = os.path.join(self.home, ".devpeak", "hooks")
                    self.assertTrue(os.path.isfile(os.path.join(
                        engine, "studio-check.py")),
                        "claude: global hook engine missing")
                    self.assertTrue(os.path.isdir(os.path.join(
                        engine, "studio_check")),
                        "claude: global hook engine package missing")
                    self.assertIn(
                        os.path.join(engine, "studio-check.py"), out,
                        "claude: hooks snippet must print the absolute "
                        "engine path")
                    self.assertIn("~/.claude/settings.json", out,
                                  "claude: must print the settings step")
                    with open(os.path.join(self.home, ".claude",
                                           "settings.json")) as handle:
                        settings = handle.read()
                    self.assertIn("mcpServers", settings,
                                  "claude: user settings.json must not "
                                  "be overwritten")
                if harness_id == "kilocode":
                    self.assertEqual(
                        count_files(os.path.join(
                            self.home, ".kilo", "agents"), ".md"),
                        want["agents"],
                        "kilocode: global agents mismatch")
                    self.assertEqual(
                        count_files(os.path.join(
                            self.home, ".kilo", "commands"), ".md"),
                        want["commands"],
                        "kilocode: global commands mismatch")
                    self.assertEqual(
                        count_files(os.path.join(
                            self.home, ".kilo", "rules"), ".md"),
                        want["rules"],
                        "kilocode: global rules mismatch")
                    self.assertIn("~/.config/kilo/kilo.jsonc", out,
                                  "kilocode: must print the rules step")
                    snippet_lines = sum(
                        1 for line in out.splitlines()
                        if os.path.join(self.home, ".kilo", "rules")
                        in line)
                    self.assertEqual(
                        snippet_lines, want["rules"],
                        "kilocode: snippet must list %d rule paths, got %d"
                        % (want["rules"], snippet_lines))
        code, out = self.run_install(["--global", "--harness", "pi"])
        self.assertEqual(code, 2,
                         "--global for an unverified harness must exit 2")
        self.assertIn("--harness pi --project", out,
                      "unverified --global must print the per-project "
                      "command")
        code, _out = self.run_install(
            ["--global", "--harness", "claude", "--project",
             os.path.join(self.tmp, "x")])
        self.assertEqual(code, 2,
                         "--global with --project must exit 2")

    def test_reinstall_is_idempotent(self):
        # Per-project: a second install over the first must stay exact
        # (no nested copy) — the cp -r src dest trap.
        project = os.path.join(self.tmp, "proj-reinstall")
        for _ in range(2):
            code, out = self.run_install(
                ["--harness", "claude", "--project", project])
            self.assertEqual(code, 0, "re-install failed: %s" % out)
        self.assertEqual(
            count_files(os.path.join(project, ".claude", "skills"),
                        "SKILL.md"),
            core_count("skills"),
            "re-install changed the skills roster")
        # Global: a second install must not nest and must keep the
        # user's own skill.
        user_skill = os.path.join(self.home, ".claude", "skills",
                                  "my-own-skill")
        os.makedirs(user_skill, exist_ok=True)
        with open(os.path.join(user_skill, "SKILL.md"), "w") as handle:
            handle.write("my stuff\n")
        for _ in range(2):
            code, out = self.run_install(
                ["--global", "--harness", "claude"])
            self.assertEqual(code, 0, "global re-install failed: %s" % out)
        self.assertFalse(os.path.isdir(os.path.join(
            self.home, ".claude", "skills", "skills")),
            "global re-install nested the skills dir")
        self.assertTrue(os.path.isfile(os.path.join(
            user_skill, "SKILL.md")),
            "global re-install lost the user skill")


if __name__ == "__main__":
    unittest.main()
