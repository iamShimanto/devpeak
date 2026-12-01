#!/usr/bin/env python3
"""Peak Memory — the studio's memory as plain files.

Usage (run from a user project; --root defaults to the current directory):

  python3 scripts/peak_memory.py init [--root DIR]
  python3 scripts/peak_memory.py session --goal ... --decisions ... \\
      --files ... --tests ... --risks ... [--lessons ...] [--slug ...]
  python3 scripts/peak_memory.py fact --fact ... --reason ... \\
      [--section stack|conventions|incidents]
  python3 scripts/peak_memory.py propose --rule ... --evidence ... \\
      --applies-to <tag>
  python3 scripts/peak_memory.py approve --id inst-YYYYMMDD-nnn
  python3 scripts/peak_memory.py reject --id inst-YYYYMMDD-nnn \\
      --reason ...
  python3 scripts/peak_memory.py list [--status pending|approved|rejected|all]
  python3 scripts/peak_memory.py search <keywords...> [--tag <tag>]
  python3 scripts/peak_memory.py self-test

Layout (see core/memory/FORMAT.md):

  .devpeak/memory/
    sessions/YYYY-MM-DD-<slug>.md
    facts.md
    instincts/pending|approved|rejected/inst-YYYYMMDD-nnn.md

Rules enforced here, not just in the hook:
  - Nothing becomes an instinct without a recorded user approval.
    propose() only ever writes to pending/; approve() is the only path
    to approved/, and it records decided-by: user.
  - No secret, credential, or personal detail is ever written. Any
    value that looks like a secret is refused, and the value is never
    printed back in the refusal.
  - Pending instincts are never returned as rules by search().

Exit 0 on success, 1 on a refused write or a missing file. Stdlib only.
"""

import argparse
import datetime
import os
import re
import shutil
import sys
import tempfile

MEMORY_DIR = os.path.join(".devpeak", "memory")
SESSIONS_DIR = "sessions"
FACTS_FILE = "facts.md"
INSTINCTS_DIR = "instincts"
STATUSES = ("pending", "approved", "rejected")
VALID_TAGS = {"deploy", "auth", "testing", "database", "api", "frontend",
              "nextjs", "node", "python", "go", "react", "vue", "wordpress",
              "php", "laravel", "react-native", "flutter", "rust"}

PLACEHOLDER_WORDS = ("example", "placeholder", "changeme", "dummy", "xxx",
                     "your_", "your-", "test-key", "fake")

# Concrete secret shapes. Values that are obviously placeholders are
# allowed through (see _is_placeholder); everything else matching is
# refused, and the value is never printed.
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


def _is_placeholder(value):
    lowered = value.lower()
    return any(word in lowered for word in PLACEHOLDER_WORDS)


def find_secret(text):
    """Return the kind of secret found in text, or None.

    The matching value is never returned: a refusal must not print the
    secret back.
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
    print("peak_memory: REFUSED — %s looks like it holds a secret, "
          "credential, or token. Memory never holds secrets; the value "
          "was not written and is not printed here." % where,
          file=sys.stderr)
    return 1


def memory_root(root):
    return os.path.join(root, MEMORY_DIR)


def ensure_layout(root):
    base = memory_root(root)
    os.makedirs(os.path.join(base, SESSIONS_DIR), exist_ok=True)
    for status in STATUSES:
        os.makedirs(os.path.join(base, INSTINCTS_DIR, status), exist_ok=True)
    facts_path = os.path.join(base, FACTS_FILE)
    if not os.path.isfile(facts_path):
        with open(facts_path, "w", encoding="utf-8") as handle:
            handle.write("# Project memory\n\n## Stack\n\n## Conventions\n\n"
                         "## Incidents\n\n## History\n")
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


def find_instinct(base, instinct_id):
    """Return (status, path) for an instinct id, or (None, None)."""
    for status in STATUSES:
        path = os.path.join(base, INSTINCTS_DIR, status,
                            instinct_id + ".md")
        if os.path.isfile(path):
            return status, path
    return None, None


def next_instinct_id(base):
    """Next id for today: inst-YYYYMMDD-nnn, nnn continuing from today."""
    prefix = "inst-" + today().replace("-", "")
    highest = 0
    for status in STATUSES:
        folder = os.path.join(base, INSTINCTS_DIR, status)
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            match = re.match(re.escape(prefix) + r"-(\d{3})\.md$", name)
            if match:
                highest = max(highest, int(match.group(1)))
    return "%s-%03d" % (prefix, highest + 1)


def cmd_init(args):
    base = ensure_layout(args.root)
    print("peak_memory: initialised %s" % os.path.relpath(base, args.root))
    return 0


def cmd_session(args):
    base = ensure_layout(args.root)
    blob = "\n".join([args.goal, args.decisions or "", args.files or "",
                      args.tests or "", args.risks or "",
                      args.lessons or ""])
    secret = find_secret(blob)
    if secret:
        return refuse_secret("session summary")
    slug = args.slug or re.sub(r"[^a-z0-9]+", "-",
                               args.goal.lower()).strip("-")[:40] or "session"
    date = args.date or today()
    path = os.path.join(base, SESSIONS_DIR, "%s-%s.md" % (date, slug))
    if os.path.isfile(path):
        print("peak_memory: session file already exists: %s" % path,
              file=sys.stderr)
        return 1
    lines = ["# Session %s — %s" % (date, args.goal), "",
             "## Goal", "",
             args.goal, "",
             "## Decisions", "",
             args.decisions or "(none recorded)", "",
             "## Files changed", "",
             args.files or "(none recorded)", "",
             "## Tests", "",
             args.tests or "(none run)", "",
             "## Open risks", "",
             args.risks or "(none open)", "",
             "## Lessons", "",
             args.lessons or "(none recorded)", ""]
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    if args.handover:
        print("peak_memory: handover pointer — next session reads %s "
              "and picks up from its Next steps" % path)
    print("peak_memory: wrote %s" % os.path.relpath(path, args.root))
    return 0


def cmd_fact(args):
    base = ensure_layout(args.root)
    secret = find_secret(args.fact + "\n" + args.reason)
    if secret:
        return refuse_secret("project fact")
    section = args.section
    if section not in ("stack", "conventions", "incidents"):
        print("peak_memory: --section must be stack, conventions, or "
              "incidents", file=sys.stderr)
        return 1
    facts_path = os.path.join(base, FACTS_FILE)
    with open(facts_path, encoding="utf-8") as handle:
        text = handle.read()
    # Duplicate means the same fact line already exists — a fact that is
    # merely a substring of a longer, different fact is not a duplicate.
    for line in text.splitlines():
        if not line.startswith("- "):
            continue
        recorded = line[2:].split(" (reason:", 1)[0].strip().lower()
        if recorded == args.fact.strip().lower():
            print("peak_memory: that fact is already recorded in %s"
                  % FACTS_FILE, file=sys.stderr)
            return 1
    heading = "## %s" % section.capitalize()
    entry = "- %s (reason: %s; %s)" % (args.fact.strip(),
                                       args.reason.strip(), today())
    lines = text.split("\n")
    try:
        at = lines.index(heading)
    except ValueError:
        lines.extend(["", heading, ""])
        at = len(lines) - 1
    insert_at = at + 1
    while insert_at < len(lines) and lines[insert_at].strip() == "":
        insert_at += 1
    lines.insert(insert_at, entry)
    with open(facts_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    print("peak_memory: recorded fact in %s" % FACTS_FILE)
    return 0


def cmd_propose(args):
    base = ensure_layout(args.root)
    secret = find_secret(args.rule + "\n" + args.evidence)
    if secret:
        return refuse_secret("instinct proposal")
    if args.applies_to not in VALID_TAGS:
        print("peak_memory: --applies-to must be one tag, e.g. deploy, "
              "auth, testing, database, api, frontend, or a stack name",
              file=sys.stderr)
        return 1
    # A duplicate of a live or pending instinct is noise, not a proposal.
    needle = args.rule.strip().lower()
    for status in ("approved", "pending"):
        folder = os.path.join(base, INSTINCTS_DIR, status)
        for name in sorted(os.listdir(folder)):
            with open(os.path.join(folder, name), encoding="utf-8") as handle:
                fm, _body = parse_frontmatter(handle.read())
            if fm.get("rule", "").strip().strip('"').lower() == needle:
                print("peak_memory: that rule already exists as %s "
                      "(%s) — not proposed again"
                      % (fm.get("id", name), status), file=sys.stderr)
                return 1
    instinct_id = next_instinct_id(base)
    fm = {
        "id": instinct_id,
        "rule": '"%s"' % args.rule.strip(),
        "status": "pending",
        "proposed-by": args.proposed_by,
        "proposed-date": today(),
        "decided-by": "~",
        "decided-date": "~",
        "applies-to": args.applies_to,
        "supersedes": args.supersedes or "~",
    }
    body = ("\n## Rule\n\n%s\n\n## Evidence\n\n%s\n\n## Decision\n\n"
            "Awaiting the user's approval.\n"
            % (args.rule.strip(), args.evidence.strip()))
    path = os.path.join(base, INSTINCTS_DIR, "pending",
                        instinct_id + ".md")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(render_frontmatter(fm) + body)
    print("peak_memory: proposed %s (pending — awaiting the user's "
          "approval)" % instinct_id)
    return 0


def _rewrite_instinct(path, updates, decision_note):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    fm, body = parse_frontmatter(text)
    fm.update(updates)
    note = "\n## Decision\n\n%s\n" % decision_note
    if "## Decision" in body:
        head = body.split("## Decision", 1)[0]
        body = head + note.lstrip("\n")
    else:
        body = body.rstrip("\n") + "\n" + note
    # parse_frontmatter drops the newline after the closing ---, and
    # render_frontmatter has no trailing newline — join with exactly one,
    # so the closing --- never runs into the first body line.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(render_frontmatter(fm) + "\n" + body.lstrip("\n"))


def cmd_approve(args):
    base = ensure_layout(args.root)
    status, path = find_instinct(base, args.id)
    if status is None:
        print("peak_memory: no instinct %s found" % args.id, file=sys.stderr)
        return 1
    if status != "pending":
        print("peak_memory: %s is already %s — only a pending instinct "
              "can be approved" % (args.id, status), file=sys.stderr)
        return 1
    _rewrite_instinct(path, {
        "status": "approved",
        "decided-by": "user",
        "decided-date": today(),
    }, "Approved by the user on %s." % today())
    approved_path = os.path.join(base, INSTINCTS_DIR, "approved",
                                 args.id + ".md")
    shutil.move(path, approved_path)
    # A superseded instinct stops being live the moment the new one is.
    with open(approved_path, encoding="utf-8") as handle:
        fm, _body = parse_frontmatter(handle.read())
    superseded = (fm.get("supersedes") or "~").strip()
    if superseded and superseded != "~":
        old_status, old_path = find_instinct(base, superseded)
        if old_status == "approved":
            _rewrite_instinct(old_path, {
                "status": "rejected",
                "decided-by": "user",
                "decided-date": today(),
            }, "Superseded by %s on %s." % (args.id, today()))
            shutil.move(old_path, os.path.join(
                base, INSTINCTS_DIR, "rejected", superseded + ".md"))
            print("peak_memory: %s superseded by %s" % (superseded, args.id))
    print("peak_memory: approved %s (now a live rule)" % args.id)
    return 0


def cmd_reject(args):
    base = ensure_layout(args.root)
    status, path = find_instinct(base, args.id)
    if status is None:
        print("peak_memory: no instinct %s found" % args.id, file=sys.stderr)
        return 1
    if status != "pending":
        print("peak_memory: %s is already %s — only a pending instinct "
              "can be rejected" % (args.id, status), file=sys.stderr)
        return 1
    _rewrite_instinct(path, {
        "status": "rejected",
        "decided-by": "user",
        "decided-date": today(),
    }, "Rejected by the user on %s: %s" % (today(), args.reason))
    shutil.move(path, os.path.join(base, INSTINCTS_DIR, "rejected",
                                   args.id + ".md"))
    print("peak_memory: rejected %s (reason recorded)" % args.id)
    return 0


def cmd_prune(args):
    """Remove one APPROVED instinct, with a record — never a silent delete.

    Only an approved instinct can be pruned, and only by the user's
    decision (instinct-prune). The file moves to rejected/ with the reason
    "pruned: <why>" and today's date, so the record shows what the studio
    used to believe and when it stopped believing it.
    """
    base = ensure_layout(args.root)
    status, path = find_instinct(base, args.id)
    if status is None:
        print("peak_memory: no instinct %s found" % args.id, file=sys.stderr)
        return 1
    if status != "approved":
        print("peak_memory: %s is %s — only an approved instinct can be "
              "pruned" % (args.id, status), file=sys.stderr)
        return 1
    _rewrite_instinct(path, {
        "status": "rejected",
        "decided-by": "user",
        "decided-date": today(),
    }, "Pruned by the user on %s: %s" % (today(), args.reason))
    shutil.move(path, os.path.join(base, INSTINCTS_DIR, "rejected",
                                   args.id + ".md"))
    print("peak_memory: pruned %s (reason recorded, file kept in "
          "rejected/)" % args.id)
    return 0


def cmd_list(args):
    base = memory_root(args.root)
    wanted = STATUSES if args.status == "all" else (args.status,)
    found = 0
    for status in wanted:
        folder = os.path.join(base, INSTINCTS_DIR, status)
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".md"):
                continue
            with open(os.path.join(folder, name), encoding="utf-8") as handle:
                fm, _body = parse_frontmatter(handle.read())
            print("%s [%s] %s" % (fm.get("id", name[:-3]), status,
                                  fm.get("rule", "").strip('"')))
            found += 1
    if not found:
        print("peak_memory: no instincts (%s)" % args.status)
    return 0


def _score_file(text, keywords, phrase):
    """Rank tier for one memory file, per core/memory/FORMAT.md.

    Tier 1: the exact phrase in an instinct rule or a fact bullet.
    Tier 2: a keyword in an instinct rule or a fact bullet.
    Tier 3: a keyword in a session's Decisions or Lessons section.
    Tier 4: a keyword anywhere else.
    Returns (tier, hit_count); lower tier wins.
    """
    lines = text.splitlines()
    fm, _body = parse_frontmatter(text)
    rule = fm.get("rule", "").strip().strip('"')
    best_tier, hits = 4, 0
    in_decisions = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("## "):
            in_decisions = stripped.lower() in ("## decisions", "## lessons")
            continue
        lowered = line.lower()
        line_hits = sum(lowered.count(k.lower()) for k in keywords)
        if line_hits == 0:
            continue
        hits += line_hits
        is_rule_line = (rule and (stripped == rule
                                  or stripped.startswith("rule:")))
        if is_rule_line:
            tier = 1 if phrase and phrase.lower() in lowered else 2
        elif stripped.startswith("- ") and "reason:" in lowered:
            tier = 1 if phrase and phrase.lower() in lowered else 2
        elif in_decisions:
            tier = 3
        else:
            tier = 4
        best_tier = min(best_tier, tier)
    if hits == 0:
        return None
    return best_tier, hits


def cmd_search(args):
    base = memory_root(args.root)
    keywords = [k for k in args.keywords if k.strip()]
    if not keywords:
        print("peak_memory: give at least one keyword", file=sys.stderr)
        return 1
    phrase = " ".join(keywords) if len(keywords) > 1 else ""
    candidates = []  # (tier, -hits, kind, path, line_no, line)
    # Approved instincts first (kind 0), then facts (1), then sessions (2).
    # Pending instincts are never returned as rules.
    sources = []
    approved_dir = os.path.join(base, INSTINCTS_DIR, "approved")
    if os.path.isdir(approved_dir):
        for name in sorted(os.listdir(approved_dir)):
            if name.endswith(".md"):
                sources.append((0, os.path.join(approved_dir, name)))
    facts_path = os.path.join(base, FACTS_FILE)
    if os.path.isfile(facts_path):
        sources.append((1, facts_path))
    sessions_dir = os.path.join(base, SESSIONS_DIR)
    if os.path.isdir(sessions_dir):
        for name in sorted(os.listdir(sessions_dir)):
            if name.endswith(".md"):
                sources.append((2, os.path.join(sessions_dir, name)))
    for kind, path in sources:
        try:
            with open(path, encoding="utf-8") as handle:
                lines = handle.read().splitlines()
        except OSError:
            continue
        text = "\n".join(lines)
        if args.tag and kind == 0:
            fm, _body = parse_frontmatter(text)
            if fm.get("applies-to", "").strip() != args.tag:
                continue
        scored = _score_file(text, keywords, phrase)
        if scored is None:
            continue
        tier, hits = scored
        best_no, best_line = 0, ""
        best_line_hits = -1
        for number, line in enumerate(lines, start=1):
            line_hits = sum(line.lower().count(k.lower()) for k in keywords)
            if line_hits > best_line_hits:
                best_line_hits, best_no, best_line = line_hits, number, line
        candidates.append((tier, -hits, kind, path, best_no,
                           best_line.strip()))
    if not candidates:
        print("peak_memory: nothing recorded for '%s'"
              % " ".join(keywords))
        return 0
    candidates.sort()
    for _tier, _neg_hits, _kind, path, number, line in candidates:
        print("%s:%d: %s" % (os.path.relpath(path, args.root), number, line))
    return 0


def cmd_self_test(args):
    """End-to-end check in a fresh temp dir. Used by CI and the evals."""
    failures = []

    def check(label, condition):
        print("self-test %s: %s" % ("PASS" if condition else "FAIL", label))
        if not condition:
            failures.append(label)

    with tempfile.TemporaryDirectory(prefix="peak-memory-test-") as tmp:
        root = tmp
        base = memory_root(root)
        ns = argparse.Namespace(root=root)
        check("init creates the layout", cmd_init(ns) == 0
              and os.path.isdir(os.path.join(base, "sessions"))
              and os.path.isfile(os.path.join(base, FACTS_FILE)))
        ns = argparse.Namespace(root=root, fact="Deploys go through git pull only",
                                reason="a hand copy served the old build",
                                section="conventions")
        check("fact records", cmd_fact(ns) == 0)
        check("duplicate fact refused", cmd_fact(ns) == 1)
        ns = argparse.Namespace(root=root, goal="Fix the deploy",
                                decisions="Deploys via git pull only",
                                files="scripts/deploy.sh",
                                tests="deploy run twice: both served the new build",
                                risks="none open", lessons="history must show what is live",
                                slug="deploy-fix", date=None, handover=False)
        check("session writes", cmd_session(ns) == 0)
        ns = argparse.Namespace(root=root, rule="This project deploys only via git pull on the server.",
                                evidence="Session 2026-12-01: hand copy served the old build twice.",
                                applies_to="deploy", proposed_by="memory-keeper",
                                supersedes=None)
        check("propose lands in pending", cmd_propose(ns) == 0)
        instinct_id = next_instinct_id(base)
        # next_instinct_id returns the NEXT id; the one just created is one below.
        created = "inst-%s-%03d" % (today().replace("-", ""),
                                    int(instinct_id[-3:]) - 1)
        check("pending file exists",
              os.path.isfile(os.path.join(base, "instincts", "pending",
                                         created + ".md")))
        ns = argparse.Namespace(root=root, keywords=["deploy"], tag=None)
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cmd_search(ns)
        out = buf.getvalue()
        check("search finds the fact, not the pending instinct",
              code == 0 and "facts.md" in out and "pending" not in out)
        ns = argparse.Namespace(root=root, id=created)
        check("approve moves to approved", cmd_approve(ns) == 0)
        buf = io.StringIO()
        with redirect_stdout(buf):
            cmd_search(argparse.Namespace(root=root, keywords=["deploy"],
                                         tag=None))
        out = buf.getvalue()
        check("search finds the approved instinct after approval",
              "approved" in out)
        first = out.splitlines()[0] if out.splitlines() else ""
        check("approved instinct ranks first (rule beats session record)",
              "approved" in first and "git pull" in first)
        buf = io.StringIO()
        with redirect_stdout(buf):
            cmd_search(argparse.Namespace(root=root, keywords=["deploy"],
                                         tag="auth"))
        check("tag narrows instincts: --tag auth hides the deploy instinct",
              "approved" not in buf.getvalue())
        ns = argparse.Namespace(root=root, fact="API key is sk-live-abcdefgh12345678",
                                reason="needed for deploys", section="conventions")
        check("secret fact refused", cmd_fact(ns) == 1)
        check("secret never written",
              "sk-live-" not in open(os.path.join(base, FACTS_FILE),
                                     encoding="utf-8").read())
        ns = argparse.Namespace(root=root, rule="Be careful with deploys.",
                                evidence="A deploy went wrong once.",
                                applies_to="deploy", proposed_by="memory-keeper",
                                supersedes=None)
        cmd_propose(ns)
        vague = "inst-%s-%03d" % (today().replace("-", ""),
                                  int(next_instinct_id(base)[-3:]) - 1)
        ns = argparse.Namespace(root=root, id=vague, reason="not testable, no evidence")
        check("reject records the reason", cmd_reject(ns) == 0
              and os.path.isfile(os.path.join(base, "instincts", "rejected",
                                             vague + ".md")))
        # Prune: the approved instinct leaves approved/ with its reason
        # recorded, and search stops returning it as a live rule.
        ns = argparse.Namespace(root=root, id=created,
                                reason="superseded by a newer deploy rule")
        check("prune moves the approved instinct to rejected",
              cmd_prune(ns) == 0
              and os.path.isfile(os.path.join(base, "instincts", "rejected",
                                             created + ".md")))
        buf = io.StringIO()
        with redirect_stdout(buf):
            cmd_search(argparse.Namespace(root=root, keywords=["deploy"],
                                         tag=None))
        check("pruned instinct is no longer a live rule",
              "approved" not in buf.getvalue())
        check("prune refuses a non-approved instinct",
              cmd_prune(argparse.Namespace(
                  root=root, id=vague, reason="too old")) == 1)
    print("self-test: %s" % ("all passed" if not failures
                             else "FAILED: " + ", ".join(failures)))
    return 0 if not failures else 1


def build_parser():
    parser = argparse.ArgumentParser(
        prog="peak_memory.py",
        description="Peak Memory — the studio's memory as plain files.")
    parser.add_argument("--root", default=os.getcwd(),
                        help="user project directory (default: current "
                        "directory)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="create .devpeak/memory/ layout")

    p = sub.add_parser("session", help="write a session summary")
    p.add_argument("--goal", required=True)
    p.add_argument("--decisions", default="")
    p.add_argument("--files", default="")
    p.add_argument("--tests", default="")
    p.add_argument("--risks", default="")
    p.add_argument("--lessons", default="")
    p.add_argument("--slug", default="")
    p.add_argument("--date", default="")
    p.add_argument("--handover", action="store_true",
                   help="mark this summary as the next session's handover")

    p = sub.add_parser("fact", help="record one durable project fact")
    p.add_argument("--fact", required=True)
    p.add_argument("--reason", required=True)
    p.add_argument("--section", default="conventions",
                   choices=["stack", "conventions", "incidents"])

    p = sub.add_parser("propose", help="propose an instinct (pending only)")
    p.add_argument("--rule", required=True)
    p.add_argument("--evidence", required=True)
    p.add_argument("--applies-to", required=True)
    p.add_argument("--proposed-by", default="memory-keeper")
    p.add_argument("--supersedes", default="")

    p = sub.add_parser("approve", help="approve a pending instinct (user only)")
    p.add_argument("--id", required=True)

    p = sub.add_parser("reject", help="reject a pending instinct, with reason")
    p.add_argument("--id", required=True)
    p.add_argument("--reason", required=True)

    p = sub.add_parser("prune", help="remove an approved instinct, with "
                       "reason — file kept in rejected/ (user only)")
    p.add_argument("--id", required=True)
    p.add_argument("--reason", required=True)

    p = sub.add_parser("list", help="list instincts by status")
    p.add_argument("--status", default="all",
                   choices=["pending", "approved", "rejected", "all"])

    p = sub.add_parser("search", help="search memory (approved instincts, "
                       "facts, sessions — never pending)")
    p.add_argument("keywords", nargs="+")
    p.add_argument("--tag", default="",
                   help="narrow instincts by their applies-to tag; facts "
                   "and sessions still match on keywords")

    sub.add_parser("self-test", help="end-to-end check in a temp dir")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command
    if command == "init":
        return cmd_init(args)
    if command == "session":
        return cmd_session(args)
    if command == "fact":
        return cmd_fact(args)
    if command == "propose":
        return cmd_propose(args)
    if command == "approve":
        return cmd_approve(args)
    if command == "reject":
        return cmd_reject(args)
    if command == "prune":
        return cmd_prune(args)
    if command == "list":
        return cmd_list(args)
    if command == "search":
        return cmd_search(args)
    if command == "self-test":
        return cmd_self_test(args)
    parser.error("unknown command %r" % command)
    return 1


if __name__ == "__main__":
    sys.exit(main())
