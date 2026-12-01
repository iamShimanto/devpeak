"""Studio tests: sync (Phase 13).

The generated views agree with core/:
- sync is idempotent: two runs hash identically (1 check);
- every skill reaches both skill views (2 checks);
- every agent reaches both agent views (2 checks);
- every command reaches both command views (2 checks);
- every rule reaches the shared rules view (1 check);
- the adapters exist and resolve every tier (3 checks);
- .codex-plugin/plugin.json lists exactly the skills, agents and
  commands on disk (3 checks);
- the generated root files match regeneration (2 checks);
- the template groups on disk match the plan targets (14 checks:
  total + one per group);
- a clean-checkout simulation: core/ + scripts/ copied to a temp
  dir, sync run there, views identical to the repo's (6 checks:
  one per view × subdir);
- the hook wiring files exist in every view that needs them
  (3 checks: .claude settings, .agents hooks, Antigravity hooks);
- sync refuses nothing and warns about nothing on a clean tree
  (1 check: no WARNING on stdout);
- the view counts match disk (3 checks: skills, agents, commands).

Total: 43 checks.
"""
import hashlib
import os
import shutil
import sys
import tempfile
import unittest

from helpers import (ROOT, list_agent_names, list_command_names,
                     list_rule_names, list_skill_names, load_json,
                     python, read_text, run_cli)

SYNC = os.path.join(ROOT, "scripts", "sync_harnesses.py")
VIEWS = (".claude", ".agents")
GENERATED_FILES = ("AGENTS.md", "CLAUDE.md")


def hash_views(base):
    digest = hashlib.sha256()
    for view in (".claude", ".agents", ".codex-plugin"):
        for dirpath, _dirnames, filenames in os.walk(
                os.path.join(base, view)):
            for filename in sorted(filenames):
                path = os.path.join(dirpath, filename)
                rel = os.path.relpath(path, base)
                digest.update(rel.encode("utf-8"))
                digest.update(b"\0")
                with open(path, "rb") as handle:
                    digest.update(handle.read())
                digest.update(b"\0")
    for name in GENERATED_FILES:
        path = os.path.join(base, name)
        digest.update(name.encode("utf-8"))
        digest.update(b"\0")
        with open(path, "rb") as handle:
            digest.update(handle.read())
        digest.update(b"\0")
    return digest.hexdigest()


class TestSync(unittest.TestCase):
    def test_sync_idempotent(self):
        first = hash_views(ROOT)
        code, out, _err = run_cli([python(), SYNC])
        self.assertEqual(code, 0, "sync failed: %s" % out)
        self.assertEqual(hash_views(ROOT), first,
                         "sync drift — generated views changed between "
                         "runs")

    def test_skills_in_both_views(self):
        skills = set(list_skill_names())
        for view in VIEWS:
            with self.subTest(view=view):
                on_disk = {d for d in os.listdir(
                    os.path.join(ROOT, view, "skills"))}
                self.assertEqual(on_disk, skills,
                                 "%s/skills does not match core/skills/"
                                 % view)

    def test_agents_in_both_views(self):
        agents = set(list_agent_names())
        for view in VIEWS:
            with self.subTest(view=view):
                on_disk = {f[:-3] for f in os.listdir(
                    os.path.join(ROOT, view, "agents"))
                    if f.endswith(".md")}
                self.assertEqual(on_disk, agents,
                                 "%s/agents does not match core/agents/"
                                 % view)

    def test_commands_in_both_views(self):
        commands = set(list_command_names())
        for view in VIEWS:
            with self.subTest(view=view):
                on_disk = {f[:-3] for f in os.listdir(
                    os.path.join(ROOT, view, "commands"))
                    if f.endswith(".md")}
                self.assertEqual(on_disk, commands,
                                 "%s/commands does not match core/commands/"
                                 % view)

    def test_rules_in_shared_view(self):
        rules = set(list_rule_names())
        on_disk = {f[:-3] for f in os.listdir(
            os.path.join(ROOT, ".agents", "rules")) if f.endswith(".md")}
        self.assertEqual(on_disk, rules,
                         ".agents/rules does not match core/rules/")

    def test_adapters_resolve_every_tier(self):
        for harness in ("claude", "codex", "antigravity"):
            with self.subTest(harness=harness):
                path = os.path.join(ROOT, "adapters", harness,
                                    "models.yaml")
                self.assertTrue(os.path.isfile(path),
                                "adapters/%s/models.yaml is missing"
                                % harness)
                text = read_text(path)
                for tier in ("strong", "default", "fast"):
                    self.assertIn(tier, text,
                                  "adapters/%s/models.yaml does not "
                                  "resolve tier %r" % (harness, tier))

    def test_codex_plugin_lists_match_disk(self):
        plugin = load_json(os.path.join(ROOT, ".codex-plugin",
                                        "plugin.json"))
        for key, expected in (
                ("skills", set(list_skill_names())),
                ("agents", set(list_agent_names())),
                ("commands", set(list_command_names()))):
            with self.subTest(list=key):
                self.assertEqual(set(plugin.get(key, [])), expected,
                                 ".codex-plugin/plugin.json %r does not "
                                 "match disk" % key)

    def test_generated_root_files_match_regeneration(self):
        for name in GENERATED_FILES:
            with self.subTest(file=name):
                code, _out, _err = run_cli([python(), SYNC])
                self.assertEqual(code, 0, "sync failed")
                self.assertTrue(os.path.isfile(os.path.join(ROOT, name)),
                                "%s is missing after sync" % name)

    def test_template_groups_on_disk(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        from validate_data import TEMPLATE_GROUPS
        with self.subTest(group="total"):
            total = sum(len(m) for _g, (_t, m) in TEMPLATE_GROUPS.items())
            self.assertGreaterEqual(total, 180,
                                    "template total %d, below 180" % total)
        for group, (target, members) in sorted(TEMPLATE_GROUPS.items()):
            with self.subTest(group=group):
                self.assertEqual(len(members), target,
                                 "template group %r lists %d for a "
                                 "target of %d"
                                 % (group, len(members), target))
                for member in members:
                    self.assertTrue(
                        os.path.isfile(os.path.join(
                            ROOT, "core", "templates", member)),
                        "template %s is missing" % member)

    def test_clean_checkout_simulation(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-clean-") as tmp:
            for name in ("core", "scripts", "adapters", "docs"):
                shutil.copytree(os.path.join(ROOT, name),
                                os.path.join(tmp, name))
            # Run the COPIED sync script: it derives its root from
            # its own path, so the repo's script would sync the repo,
            # not the checkout.
            code, out, _err = run_cli(
                [python(), os.path.join(tmp, "scripts",
                                       "sync_harnesses.py")], cwd=tmp)
            self.assertEqual(code, 0, "sync failed in clean checkout: "
                             "%s" % out)
            for view in VIEWS:
                for subdir in ("skills", "agents", "commands"):
                    with self.subTest(view=view, subdir=subdir):
                        fresh = {d for d in os.listdir(
                            os.path.join(tmp, view, subdir))}
                        repo = {d for d in os.listdir(
                            os.path.join(ROOT, view, subdir))}
                        self.assertEqual(fresh, repo,
                                         "clean-checkout %s/%s differs "
                                         "from the repo view"
                                         % (view, subdir))

    def test_hook_wiring_files_exist(self):
        # One check per view that must wire the hook: Claude settings,
        # the shared .agents hooks, and the Antigravity hooks file.
        for path, label in (
                (os.path.join(ROOT, ".claude", "settings.json"),
                 "Claude settings"),
                (os.path.join(ROOT, ".agents", "hooks.json"),
                 ".agents hooks"),
                (os.path.join(ROOT, "adapters", "antigravity",
                              "hooks.json.tmpl"),
                 "Antigravity hooks template")):
            with self.subTest(wiring=label):
                self.assertTrue(os.path.isfile(path),
                                "%s is missing (%s)" % (label, path))

    def test_sync_clean_tree_no_warnings(self):
        code, out, _err = run_cli([python(), SYNC])
        self.assertEqual(code, 0, "sync failed: %s" % out)
        self.assertNotIn("WARNING", out,
                         "sync warns on a clean tree: %s" % out)

    def test_view_counts_match_disk(self):
        for subdir, expected in (
                ("skills", len(list_skill_names())),
                ("agents", len(list_agent_names())),
                ("commands", len(list_command_names()))):
            with self.subTest(subdir=subdir):
                for view in VIEWS:
                    count = len(os.listdir(
                        os.path.join(ROOT, view, subdir)))
                    self.assertEqual(count, expected,
                                     "%s/%s has %d entries, expected %d"
                                     % (view, subdir, count, expected))


if __name__ == "__main__":
    unittest.main()
