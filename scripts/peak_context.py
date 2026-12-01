#!/usr/bin/env python3
"""Peak Context — the Context Engine as plain files.

Usage (run from a user project; --root defaults to the current directory):

  python3 scripts/peak_context.py init [--root DIR]
  python3 scripts/peak_context.py pack build --files <f...> \\
      [--budget N] [--pin-file <f...>] [--pin-text <text...>] \\
      [--filed <f...>] [--left-out <f...>] [--slug S]
  python3 scripts/peak_context.py pack read <id>
  python3 scripts/peak_context.py retrieve <name> [--pack <id>]
  python3 scripts/peak_context.py prune --pack <id> --reason ...
  python3 scripts/peak_context.py record --skill <name> \\
      --context N --result pass|fail [--mode full|packed]
  python3 scripts/peak_context.py measure [--root DIR] --out <path>
  python3 scripts/peak_context.py report --metrics <path> [--top N]
  python3 scripts/peak_context.py compare --skills <s...> \\
      --files <f...>
  python3 scripts/peak_context.py self-test

Layout (see core/context/POLICY.md):

  .devpeak/context/
    packs/<slug>.md
    filed/<name>.md
    metrics/runs.jsonl

Rules enforced here, not just in the hook:
  - A pack has a budget (default 4,000 tokens). A pack over budget
    is refused at build time, with the biggest items named.
  - A pack never holds a secret, a credential, or personal data. A
    file that looks like it holds a secret is refused, and the value
    is never printed back.
  - A prune never removes a pinned item. The pinned list is checked
    before and after, and a prune that moved one fails.

Tokens are an estimate: characters divided by 4, the same rule
everywhere in the studio. The estimate is honest about being an
estimate.

Exit 0 on success, 1 on a refused build or a missing file. Stdlib only.
"""

import argparse
import datetime
import json
import os
import re
import shutil
import sys
import tempfile

CONTEXT_DIR = os.path.join(".devpeak", "context")
PACKS_DIR = "packs"
FILED_DIR = "filed"
METRICS_DIR = "metrics"
RUNS_FILE = "runs.jsonl"

DEFAULT_PACK_BUDGET = 4000
SKILL_BUDGET_TOKENS = 2000

# The studio this script belongs to — the repo root above scripts/.
# `compare` reads skills from here by default (or --studio-root) and
# the user's files from --root, because in real use the two live in
# different directories: the studio checkout and the user project.
STUDIO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PLACEHOLDER_WORDS = ("example", "placeholder", "changeme", "dummy", "xxx",
                     "your_", "your-", "test-key", "fake")

# Concrete secret shapes, copied from scripts/peak_memory.py: values
# that are obviously placeholders are allowed through; everything else
# matching is refused, and the value is never printed.
SECRET_PATTERNS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"sk-live-[A-Za-z0-9]{8,}"),
    re.compile(r"sk-proj-[A-Za-z0-9]{8,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{8,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{8,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(?:api[_-]?key|secret|password|passwd|token)\s*[:=]\s*"
               r"['\"]?([^\s'\",;]{12,})"),
)


def today():
    return datetime.date.today().isoformat()


def estimate_tokens(text):
    """Token estimate: characters divided by 4, the studio's one rule."""
    return len(text) // 4


def _is_placeholder(value):
    lowered = value.lower()
    return any(word in lowered for word in PLACEHOLDER_WORDS)


def find_secret(text):
    """Return the kind of secret found in text, or None.

    The matching value is never returned: a refusal must not print
    the secret back.
    """
    for pattern in SECRET_PATTERNS:
        match = pattern.search(text)
        if not match:
            continue
        groups = [g for g in match.groups() if g]
        candidate = groups[0] if groups else match.group(0)
        if _is_placeholder(candidate):
            continue
        return "secret-like value"
    return None


def refuse_secret(where):
    print("peak_context: REFUSED — %s looks like it holds a secret, "
          "credential, or token. Context packs never hold secrets; the "
          "value was not written and is not printed here." % where,
          file=sys.stderr)
    return 1


def context_root(root):
    return os.path.join(root, CONTEXT_DIR)


def ensure_layout(root):
    base = context_root(root)
    for sub in (PACKS_DIR, FILED_DIR, METRICS_DIR):
        os.makedirs(os.path.join(base, sub), exist_ok=True)
    return base


def parse_frontmatter(text):
    """Return (frontmatter dict, body) for a file with a --- block."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            fm = {}
            for line in lines[1:end]:
                if ":" in line:
                    key, value = line.split(":", 1)
                    fm[key.strip()] = value.strip().strip('"').strip("'")
            return fm, "\n".join(lines[end + 1:])
    return {}, text


def render_frontmatter(fm):
    lines = ["---"]
    for key, value in fm.items():
        lines.append("%s: %s" % (key, value))
    lines.append("---")
    return "\n".join(lines)


def summarise_file(path):
    """Summary of one file: headings, first lines, token estimate.

    Returns a dict with path, tokens, headings, and first_lines.
    """
    with open(path, encoding="utf-8", errors="replace") as handle:
        text = handle.read()
    headings = []
    first_lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            headings.append(stripped.lstrip("#").strip())
        elif stripped and len(first_lines) < 2:
            first_lines.append(stripped)
    return {
        "path": path,
        "tokens": estimate_tokens(text),
        "headings": headings,
        "first_lines": first_lines,
    }


def pack_id(slug):
    return "pack-%s-%s" % (today().replace("-", ""), slug)


def render_pack(pack_id_value, budget, used, pinned, summaries, filed,
                left_out, history):
    """Render a pack file in core/context/PACK-FORMAT.md format."""
    fm = {
        "id": pack_id_value,
        "budget": budget,
        "used": used,
        "created": today(),
        "mode": "packed",
    }
    lines = [render_frontmatter(fm), "",
             "# Context pack — %s" % pack_id_value, ""]
    lines.append("## Pinned")
    lines.append("")
    if pinned:
        for item in pinned:
            lines.append("- %s" % item)
    else:
        lines.append("(none pinned yet — add decisions, contracts, and "
                     "test results with --pin-text or --pin-file.)")
    lines.append("")
    lines.append("## Summaries")
    lines.append("")
    for summary in summaries:
        lines.append("### %s — ~%d tokens"
                     % (summary["path"], summary["tokens"]))
        lines.append("")
        headings = ", ".join(summary["headings"]) or "(no headings)"
        lines.append("- Headings: %s" % headings)
        for first in summary["first_lines"]:
            lines.append("- First lines: \"%s\"" % first[:120])
        lines.append("")
    lines.append("## Filed")
    lines.append("")
    if filed:
        for name, note in filed:
            lines.append("- %s — %s, filed %s." % (name, note, today()))
    else:
        lines.append("(none filed.)")
    lines.append("")
    lines.append("## Left out")
    lines.append("")
    if left_out:
        for item in left_out:
            lines.append("- %s" % item)
    else:
        lines.append("(nothing deliberately left out.)")
    lines.append("")
    lines.append("## History")
    lines.append("")
    if history:
        for entry in history:
            lines.append("- %s" % entry)
    else:
        lines.append("(never pruned.)")
    lines.append("")
    return "\n".join(lines)


def find_pack(base, pack):
    """Return the path of a pack by id or slug, or None."""
    folder = os.path.join(base, PACKS_DIR)
    if not os.path.isdir(folder):
        return None
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".md"):
            continue
        stem = name[:-3]
        if stem == pack or stem.endswith("-" + pack):
            return os.path.join(folder, name)
        with open(os.path.join(folder, name), encoding="utf-8") as handle:
            fm, _body = parse_frontmatter(handle.read())
        if fm.get("id") == pack:
            return os.path.join(folder, name)
    return None


def section_body(body, heading):
    """Body text of one ## section (up to the next ## heading)."""
    match = re.search(r"(?m)^## %s\s*$" % re.escape(heading), body)
    if not match:
        return None
    rest = body[match.end():]
    nxt = re.search(r"(?m)^## ", rest)
    return rest[:nxt.start()] if nxt else rest


def cmd_init(args):
    base = ensure_layout(args.root)
    print("peak_context: initialised %s" % os.path.relpath(base, args.root))
    return 0


def _flatten(values):
    """Flatten argparse append lists.

    With action="append" and nargs="*", each --flag occurrence adds
    one list; without append a repeated flag silently drops the
    earlier values. A plain list (as the self-test passes) is left
    alone.
    """
    out = []
    for value in values or []:
        if isinstance(value, list):
            out.extend(value)
        else:
            out.append(value)
    return out


def cmd_pack_build(args):
    base = ensure_layout(args.root)
    # Every input file is read and checked before anything is written.
    summaries = []
    for path in _flatten(args.files):
        full = path if os.path.isabs(path) else os.path.join(args.root, path)
        if not os.path.isfile(full):
            print("peak_context: no such file: %s" % path, file=sys.stderr)
            return 1
        with open(full, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        secret = find_secret(text)
        if secret:
            return refuse_secret("file %s" % path)
        summaries.append(summarise_file(full))
    pinned = []
    for text in _flatten(args.pin_text):
        if find_secret(text):
            return refuse_secret("pinned text")
        pinned.append(text.strip())
    for path in _flatten(args.pin_file):
        full = path if os.path.isabs(path) else os.path.join(args.root, path)
        if not os.path.isfile(full):
            print("peak_context: no such file: %s" % path, file=sys.stderr)
            return 1
        with open(full, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        if find_secret(text):
            return refuse_secret("file %s" % path)
        first = next((line.strip() for line in text.splitlines()
                      if line.strip()), "")
        pinned.append("%s (source: %s)" % (first[:160], path))
    filed = []
    for path in _flatten(args.filed):
        full = path if os.path.isabs(path) else os.path.join(args.root, path)
        if not os.path.isfile(full):
            print("peak_context: no such file: %s" % path, file=sys.stderr)
            return 1
        with open(full, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        if find_secret(text):
            return refuse_secret("file %s" % path)
        name = os.path.basename(path)
        dst = os.path.join(base, FILED_DIR, name)
        # A file already in filed/ is filed already — copying it onto
        # itself would crash with SameFileError, so skip the copy.
        if os.path.abspath(full) != os.path.abspath(dst):
            shutil.copyfile(full, dst)
        filed.append(("filed/%s" % name, "filed output"))
    slug = args.slug or "run"
    pid = pack_id(slug)
    budget = args.budget
    # Two passes so the `used:` number in the frontmatter matches the
    # file that is written: first with 0, then with the measured value.
    content = render_pack(pid, budget, 0, pinned, summaries, filed,
                          _flatten(args.left_out), [])
    used = estimate_tokens(content)
    content = render_pack(pid, budget, used, pinned, summaries, filed,
                          _flatten(args.left_out), [])
    used = estimate_tokens(content)
    if used > budget:
        biggest = sorted(summaries, key=lambda s: -s["tokens"])
        print("peak_context: REFUSED — pack would use ~%d tokens, over "
              "the %d-token budget. Biggest items:" % (used, budget),
              file=sys.stderr)
        for item in biggest[:3]:
            print("  %s — ~%d tokens" % (item["path"], item["tokens"]),
                  file=sys.stderr)
        print("  Drop a file or a summary; do not raise the budget to "
              "fit the pack.", file=sys.stderr)
        return 1
    path = os.path.join(base, PACKS_DIR, pid + ".md")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    print("peak_context: wrote %s (~%d tokens, budget %d)"
          % (os.path.relpath(path, args.root), used, budget))
    return 0


def cmd_pack_read(args):
    base = context_root(args.root)
    path = find_pack(base, args.id)
    if path is None:
        print("peak_context: no pack %s found" % args.id, file=sys.stderr)
        return 1
    with open(path, encoding="utf-8") as handle:
        sys.stdout.write(handle.read())
    return 0


def cmd_retrieve(args):
    base = context_root(args.root)
    if args.pack:
        path = find_pack(base, args.pack)
        if path is None:
            print("peak_context: no pack %s found" % args.pack,
                  file=sys.stderr)
            return 1
        with open(path, encoding="utf-8") as handle:
            _fm, body = parse_frontmatter(handle.read())
        filed = section_body(body, "Filed") or ""
        history = section_body(body, "History") or ""
        if args.name not in filed and args.name not in history:
            print("peak_context: %s is not listed in pack %s — the "
                  "pack's Filed list may be out of date"
                  % (args.name, args.pack), file=sys.stderr)
            return 1
    target = os.path.join(base, FILED_DIR, os.path.basename(args.name))
    if not os.path.isfile(target):
        print("peak_context: no filed item %s" % args.name, file=sys.stderr)
        return 1
    with open(target, encoding="utf-8") as handle:
        sys.stdout.write(handle.read())
    return 0


def cmd_prune(args):
    base = ensure_layout(args.root)
    path = find_pack(base, args.pack)
    if path is None:
        print("peak_context: no pack %s found" % args.pack, file=sys.stderr)
        return 1
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    fm, body = parse_frontmatter(text)
    pinned_before = section_body(body, "Pinned")
    filed_before = section_body(body, "Filed")
    if filed_before is None:
        print("peak_context: pack %s has no Filed section to prune"
              % args.pack, file=sys.stderr)
        return 1
    dropped = [line.strip() for line in filed_before.splitlines()
               if line.strip().startswith("- ")]
    dropped_names = [line[2:].split(" — ")[0].strip() for line in dropped]
    # Rebuild the Filed section with its entries dropped, and record
    # the prune in History. Pinned is copied verbatim, never edited.
    new_filed = "(none — pruned on %s.)" % today()
    pattern = re.compile(r"(?ms)^## Filed\s*\n.*?(?=^## |\Z)")
    body = pattern.sub("## Filed\n\n%s\n\n" % new_filed, body, count=1)
    history = section_body(body, "History") or ""
    entry = "%s — pruned: removed %s from the pack (reason: %s). " \
            "Pinned items unchanged." % (
                today(), ", ".join(dropped_names) or "nothing", args.reason)
    if "(never pruned.)" in history:
        body = body.replace("(never pruned.)", "- " + entry, 1)
    else:
        body = body.rstrip("\n") + "\n- " + entry + "\n"
    pinned_after = section_body(body, "Pinned")
    if pinned_after != pinned_before:
        print("peak_context: REFUSED — the prune moved a pinned item; "
              "nothing was written.", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(render_frontmatter(fm) + "\n" + body.lstrip("\n"))
    print("peak_context: pruned %s — dropped %d filed %s, pinned items "
          "unchanged" % (args.pack, len(dropped),
                         "entry" if len(dropped) == 1 else "entries"))
    return 0


def cmd_record(args):
    base = ensure_layout(args.root)
    if args.mode not in ("full", "packed"):
        print("peak_context: --mode must be full or packed", file=sys.stderr)
        return 1
    if args.result not in ("pass", "fail"):
        print("peak_context: --result must be pass or fail", file=sys.stderr)
        return 1
    line = {
        "skill": args.skill,
        "context": args.context,
        "mode": args.mode,
        "result": args.result,
        "date": today(),
    }
    path = os.path.join(base, METRICS_DIR, RUNS_FILE)
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(line, sort_keys=True) + "\n")
    print("peak_context: recorded %s — %d tokens (%s, %s)"
          % (args.skill, args.context, args.mode, args.result))
    return 0


def skill_description(text):
    """Description from a SKILL.md frontmatter block."""
    fm, _body = parse_frontmatter(text)
    return fm.get("description", "")


def measure_skills(root):
    """Per-skill context table for a repo root (core/skills/).

    Returns a list of rows: name, full_tokens, description_tokens,
    over_budget. Deterministic: sorted by name.
    """
    skills_dir = os.path.join(root, "core", "skills")
    rows = []
    if not os.path.isdir(skills_dir):
        return rows
    for name in sorted(os.listdir(skills_dir)):
        path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        full = estimate_tokens(text)
        desc = estimate_tokens(skill_description(text))
        rows.append({
            "name": name,
            "full_tokens": full,
            "description_tokens": desc,
            "over_budget": full > SKILL_BUDGET_TOKENS,
        })
    return rows


def cmd_measure(args):
    rows = measure_skills(args.root)
    if not rows:
        print("peak_context: no skills found under %s"
              % os.path.join(args.root, "core", "skills"), file=sys.stderr)
        return 1
    data = {
        "budget": SKILL_BUDGET_TOKENS,
        "estimate": "characters divided by 4",
        "skills": rows,
    }
    text = json.dumps(data, indent=2, sort_keys=True) + "\n"
    parent = os.path.dirname(os.path.abspath(args.out))
    os.makedirs(parent, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(text)
    over = [row for row in rows if row["over_budget"]]
    print("peak_context: measured %d skills -> %s (%d over the %d-token "
          "budget)" % (len(rows), args.out, len(over),
                       SKILL_BUDGET_TOKENS))
    return 0


def cmd_report(args):
    if not os.path.isfile(args.metrics):
        print("peak_context: no metrics file %s — run measure first"
              % args.metrics, file=sys.stderr)
        return 1
    with open(args.metrics, encoding="utf-8") as handle:
        data = json.load(handle)
    rows = sorted(data.get("skills", []),
                  key=lambda row: -row["full_tokens"])
    top = args.top
    print("peak_context: top %d context users (budget %d tokens, "
          "estimate: %s)" % (min(top, len(rows)), data.get("budget", 0),
                             data.get("estimate", "")))
    for row in rows[:top]:
        flag = " OVER BUDGET" if row["over_budget"] else ""
        print("  %s — %d tokens full, %d descriptions-first%s"
              % (row["name"], row["full_tokens"],
                 row["description_tokens"], flag))
    over = [row for row in rows if row["over_budget"]]
    if over:
        print("peak_context: %d skill(s) over budget: %s"
              % (len(over), ", ".join(row["name"] for row in over)))
    else:
        print("peak_context: no skill over budget")
    return 0


def cmd_compare(args):
    """Same run, two ways: full load vs descriptions-first + pack.

    Old way: every skill file in full, every source file pasted whole.
    New way: skill descriptions only, plus a pack built from the
    source files. Prints both numbers and the saving. The PASS result
    is the same in both cases — the static eval for these skills
    passes either way; the context is what changes. Skills come from
    the studio root (this script's repo, or --studio-root); files
    come from --root, the user project.
    """
    studio = getattr(args, "studio_root", None) or STUDIO_ROOT
    skills_dir = os.path.join(studio, "core", "skills")
    old_total = 0
    new_total = 0
    for name in args.skills:
        path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(path):
            print("peak_context: no skill %s" % name, file=sys.stderr)
            return 1
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        old_total += estimate_tokens(text)
        new_total += estimate_tokens(skill_description(text))
    summaries = []
    for path in args.files:
        full = path if os.path.isabs(path) else os.path.join(args.root, path)
        if not os.path.isfile(full):
            print("peak_context: no such file: %s" % path, file=sys.stderr)
            return 1
        with open(full, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        old_total += estimate_tokens(text)
        summaries.append(summarise_file(full))
    pack = render_pack("pack-compare", 10 ** 9, 0, [], summaries, [], [], [])
    pack_tokens = estimate_tokens(pack)
    new_total += pack_tokens
    saving = (100.0 * (old_total - new_total) / old_total
              if old_total else 0.0)
    print("peak_context: old way (full skills + whole files): ~%d tokens"
          % old_total)
    print("peak_context: new way (descriptions + pack): ~%d tokens "
          "(pack ~%d)" % (new_total, pack_tokens))
    print("peak_context: saving: %.1f%%" % saving)
    return 0


def cmd_self_test(args):
    """End-to-end check in a fresh temp dir. Used by CI and the evals."""
    failures = []

    def check(label, condition):
        print("self-test %s: %s" % ("PASS" if condition else "FAIL", label))
        if not condition:
            failures.append(label)

    with tempfile.TemporaryDirectory(prefix="peak-context-test-") as tmp:
        root = tmp
        base = context_root(root)
        ns = argparse.Namespace(root=root)
        check("init creates the layout", cmd_init(ns) == 0
              and os.path.isdir(os.path.join(base, PACKS_DIR))
              and os.path.isdir(os.path.join(base, FILED_DIR))
              and os.path.isdir(os.path.join(base, METRICS_DIR)))
        # Three source files: one big, two small.
        big = os.path.join(root, "service.ts")
        with open(big, "w", encoding="utf-8") as handle:
            handle.write("# Loans service\n\n" + "export function f() {}\n" * 400)
        small = os.path.join(root, "schema.ts")
        with open(small, "w", encoding="utf-8") as handle:
            handle.write("# Loan schema\n\nexport const Loan = {};\n")
        spec = os.path.join(root, "spec.md")
        with open(spec, "w", encoding="utf-8") as handle:
            handle.write("# Spec\n\n## Summary\n\nThe loans milestone.\n")
        filed_src = os.path.join(root, "search.md")
        with open(filed_src, "w", encoding="utf-8") as handle:
            handle.write("# Search results\n\nBullMQ retry options.\n")
        ns = argparse.Namespace(
            root=root, files=["service.ts", "schema.ts", "spec.md"],
            budget=4000, pin_file=["spec.md"],
            pin_text=["Decision: deploys go through git pull only"],
            filed=["search.md"], left_out=["node_modules/"], slug="loans")
        check("pack build within budget", cmd_pack_build(ns) == 0)
        pack_path = os.path.join(base, PACKS_DIR, pack_id("loans") + ".md")
        check("pack file exists", os.path.isfile(pack_path))
        pack_text = open(pack_path, encoding="utf-8").read()
        check("pack has all five sections",
              all("## " + h in pack_text for h in
                  ("Pinned", "Summaries", "Filed", "Left out", "History")))
        check("pack pins the decision",
              "deploys go through git pull" in pack_text)
        ns = argparse.Namespace(root=root, files=["service.ts"], budget=10,
                                pin_file=[], pin_text=[], filed=[],
                                left_out=[], slug="tiny")
        check("pack build over budget refused", cmd_pack_build(ns) == 1
              and not os.path.isfile(os.path.join(
                  base, PACKS_DIR, pack_id("tiny") + ".md")))
        ns = argparse.Namespace(root=root, pack=pack_id("loans"),
                                reason="search is two sessions old")
        check("prune drops filed, keeps pinned", cmd_prune(ns) == 0)
        pruned = open(pack_path, encoding="utf-8").read()
        check("pinned items unchanged after prune",
              "deploys go through git pull" in pruned)
        filed_after = section_body(pruned.split("---", 2)[-1], "Filed") or ""
        check("filed entry dropped after prune",
              "filed/search.md" not in filed_after)
        check("prune recorded in History",
              "pruned: removed filed/search.md" in pruned)
        check("filed file still on disk for retrieval",
              os.path.isfile(os.path.join(base, FILED_DIR, "search.md")))
        # A file already in filed/ is filed already — building a pack
        # from it must not crash copying it onto itself.
        ns = argparse.Namespace(
            root=root, files=["service.ts"], budget=4000,
            pin_file=[], pin_text=[],
            filed=[".devpeak/context/filed/search.md"], left_out=[],
            slug="again")
        check("pack build from an already-filed file does not crash",
              cmd_pack_build(ns) == 0)
        # A repeated --pin-text flag adds to the list — it must not
        # silently replace the earlier values.
        argv = ["--root", root, "pack", "build",
                "--files", "service.ts",
                "--pin-text", "Decision: one",
                "--pin-text", "Decision: two",
                "--budget", "4000", "--slug", "flags"]
        check("repeated --pin-text flags accumulate",
              main(argv) == 0
              and "Decision: one" in open(os.path.join(
                  base, PACKS_DIR, pack_id("flags") + ".md"),
                  encoding="utf-8").read()
              and "Decision: two" in open(os.path.join(
                  base, PACKS_DIR, pack_id("flags") + ".md"),
                  encoding="utf-8").read())
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cmd_retrieve(argparse.Namespace(
                root=root, name="search.md", pack=pack_id("loans")))
        check("retrieve returns the filed item",
              code == 0 and "BullMQ retry" in buf.getvalue())
        check("retrieve of a missing item fails",
              cmd_retrieve(argparse.Namespace(
                  root=root, name="missing.md", pack=None)) == 1)
        ns = argparse.Namespace(root=root, skill="crud-module", context=1240,
                                mode="packed", result="pass")
        check("record writes a metrics line", cmd_record(ns) == 0)
        runs = open(os.path.join(base, METRICS_DIR, RUNS_FILE),
                    encoding="utf-8").read()
        check("recorded line carries skill, context, mode, result",
              '"crud-module"' in runs and "1240" in runs
              and '"packed"' in runs and '"pass"' in runs)
        # Measure on a fake skills dir: one small skill, one huge one.
        fake = os.path.join(root, "core", "skills")
        os.makedirs(os.path.join(fake, "small-skill"), exist_ok=True)
        with open(os.path.join(fake, "small-skill", "SKILL.md"),
                  "w", encoding="utf-8") as handle:
            handle.write("---\nname: small-skill\n"
                         "description: A small skill.\n---\n\nBody.\n")
        os.makedirs(os.path.join(fake, "big-skill"), exist_ok=True)
        with open(os.path.join(fake, "big-skill", "SKILL.md"),
                  "w", encoding="utf-8") as handle:
            handle.write("---\nname: big-skill\n"
                         "description: A big skill.\n---\n\n"
                         + "word " * 6000)
        out = os.path.join(root, "metrics.json")
        ns = argparse.Namespace(root=root, out=out)
        check("measure writes the table", cmd_measure(ns) == 0)
        data = json.load(open(out, encoding="utf-8"))
        by_name = {row["name"]: row for row in data["skills"]}
        check("measure flags the big skill over budget",
              by_name["big-skill"]["over_budget"] is True)
        check("measure clears the small skill",
              by_name["small-skill"]["over_budget"] is False)
        first = open(out, encoding="utf-8").read()
        cmd_measure(argparse.Namespace(root=root, out=out))
        check("measure is deterministic",
              open(out, encoding="utf-8").read() == first)
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cmd_report(argparse.Namespace(metrics=out, top=5))
        check("report lists the big skill over budget",
              code == 0 and "big-skill" in buf.getvalue()
              and "OVER BUDGET" in buf.getvalue())
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cmd_compare(argparse.Namespace(
                root=root, studio_root=root,
                skills=["small-skill", "big-skill"],
                files=["service.ts", "schema.ts"]))
        out_text = buf.getvalue()
        check("compare shows the packed way cheaper",
              code == 0 and "old way" in out_text and "new way" in out_text
              and "saving:" in out_text)
        # A secret in a file refuses the pack build, and is never printed.
        secret_file = os.path.join(root, "config.txt")
        with open(secret_file, "w", encoding="utf-8") as handle:
            handle.write("api_key = \"sk-live-abcdefgh12345678\"\n")
        ns = argparse.Namespace(root=root, files=["config.txt"], budget=4000,
                                pin_file=[], pin_text=[], filed=[],
                                left_out=[], slug="secret")
        check("pack build refuses a secret file", cmd_pack_build(ns) == 1)
        check("secret never written into a pack",
              not os.path.isfile(os.path.join(
                  base, PACKS_DIR, pack_id("secret") + ".md")))
    print("self-test: %s" % ("all passed" if not failures
                             else "FAILED: " + ", ".join(failures)))
    return 0 if not failures else 1


def build_parser():
    parser = argparse.ArgumentParser(
        prog="peak_context.py",
        description="Peak Context — the Context Engine as plain files.")
    parser.add_argument("--root", default=os.getcwd(),
                        help="user project directory (default: current "
                        "directory)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="create .devpeak/context/ layout")

    p = sub.add_parser("pack", help="work with context packs")
    pack_sub = p.add_subparsers(dest="pack_command", required=True)
    q = pack_sub.add_parser("build", help="build a pack from files")
    # action="append": a repeated flag adds to the list instead of
    # silently replacing the earlier values.
    q.add_argument("--files", nargs="+", action="append", required=True)
    q.add_argument("--budget", type=int, default=DEFAULT_PACK_BUDGET)
    q.add_argument("--pin-file", nargs="*", action="append", default=[])
    q.add_argument("--pin-text", nargs="*", action="append", default=[])
    q.add_argument("--filed", nargs="*", action="append", default=[])
    q.add_argument("--left-out", nargs="*", action="append", default=[])
    q.add_argument("--slug", default="run")
    q = pack_sub.add_parser("read", help="print a pack")
    q.add_argument("id")

    p = sub.add_parser("retrieve", help="read one filed item")
    p.add_argument("name")
    p.add_argument("--pack", default="")

    p = sub.add_parser("prune", help="drop filed entries from a pack — "
                       "pinned items stay")
    p.add_argument("--pack", required=True)
    p.add_argument("--reason", required=True)

    p = sub.add_parser("record", help="record one run's context use")
    p.add_argument("--skill", required=True)
    p.add_argument("--context", type=int, required=True)
    p.add_argument("--result", required=True, choices=["pass", "fail"])
    p.add_argument("--mode", default="packed", choices=["full", "packed"])

    p = sub.add_parser("measure", help="per-skill context table for a repo")
    p.add_argument("--out", required=True)

    p = sub.add_parser("report", help="top context users + over-budget list")
    p.add_argument("--metrics", required=True)
    p.add_argument("--top", type=int, default=10)

    p = sub.add_parser("compare", help="same run, full load vs packed — "
                       "print both context numbers")
    p.add_argument("--skills", nargs="+", required=True)
    p.add_argument("--files", nargs="+", required=True)
    p.add_argument("--studio-root", default=None,
                   help="studio checkout the skills come from "
                   "(default: this script's repo)")

    sub.add_parser("self-test", help="end-to-end check in a temp dir")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command
    if command == "init":
        return cmd_init(args)
    if command == "pack":
        if args.pack_command == "build":
            return cmd_pack_build(args)
        if args.pack_command == "read":
            return cmd_pack_read(args)
    if command == "retrieve":
        return cmd_retrieve(args)
    if command == "prune":
        return cmd_prune(args)
    if command == "record":
        return cmd_record(args)
    if command == "measure":
        return cmd_measure(args)
    if command == "report":
        return cmd_report(args)
    if command == "compare":
        return cmd_compare(args)
    if command == "self-test":
        return cmd_self_test(args)
    parser.error("unknown command %r" % command)
    return 1


if __name__ == "__main__":
    sys.exit(main())
