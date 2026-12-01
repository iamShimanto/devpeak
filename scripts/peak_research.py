#!/usr/bin/env python3
"""Peak Research — the research-first gate as a checkable rule.

Usage (run from a user project):

  python3 scripts/peak_research.py gate --spec <spec.md>
  python3 scripts/peak_research.py self-test

The gate (see core/rules/research-standards.md):
  - The spec has a Sources section. Every unfamiliar library, API,
    or pattern in the spec's Dependencies section needs one entry
    there: the claim, the source URL, the version checked, and the
    date checked. All three, or it is not a citation.
  - A citation older than 90 days is stale. A stale citation fails
    the gate, naming the entry, until it is re-checked.
  - A dependency marked (known) in the Dependencies section is one
    the studio has used before at this version; it needs no citation.
    Everything else needs one.
  - A spec whose unfamiliar items have no citations is refused:
    exit 1, with the missing citations named one by one.

The gate refuses; it does not warn, and it does not accept a promise
to add the citations later.

Exit 0 when the gate passes, 1 when it refuses. Stdlib only.
"""

import argparse
import datetime
import os
import re
import sys
import tempfile

STALE_DAYS = 90


def today():
    return datetime.date.today()


def section_body(text, heading):
    """Body text of one ## section (up to the next ## heading)."""
    match = re.search(r"(?m)^## %s\s*$" % re.escape(heading), text)
    if not match:
        return None
    rest = text[match.end():]
    nxt = re.search(r"(?m)^## ", rest)
    return rest[:nxt.start()] if nxt else rest


def parse_dependencies(body):
    """Dependencies from the Dependencies section.

    Returns a list of (name, known) — a line marked (known) is one
    the studio has used before at this version and needs no citation.
    """
    items = []
    if body is None:
        return items
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped.startswith("- "):
            continue
        item = stripped[2:].strip()
        known = "(known)" in item.lower()
        # The name is the first backticked word, or the first word.
        ticked = re.search(r"`([^`]+)`", item)
        name = ticked.group(1) if ticked else item.split()[0]
        items.append((name.strip("`"), known))
    return items


def parse_sources(body):
    """Citations from the Sources section table.

    Returns a list of dicts: claim, url, version, date, entry. A row
    missing a cell is returned with the missing field as "".
    """
    rows = []
    if body is None:
        return rows
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.split("|")[1:-1]]
        if len(cells) != 5:
            continue
        if cells[0].lower() in ("claim", "---", "-"):
            continue
        if set(cells[0]) <= {"-", " "}:
            continue
        rows.append({
            "claim": cells[0],
            "url": cells[1],
            "version": cells[2],
            "date": cells[3],
            "entry": cells[4],
        })
    return rows


def gate_spec(spec_path):
    """Run the gate on one spec file. Returns (passed, reasons)."""
    reasons = []
    if not os.path.isfile(spec_path):
        return False, ["no spec file at %s" % spec_path]
    with open(spec_path, encoding="utf-8") as handle:
        text = handle.read()
    sources_body = section_body(text, "Sources (research-first gate)")
    if sources_body is None:
        sources_body = section_body(text, "Sources")
    if sources_body is None:
        return False, ["spec has no Sources section — the research-first "
                       "gate refuses a spec with no citations"]
    rows = parse_sources(sources_body)
    if not rows:
        return False, ["Sources section has no citation rows — the gate "
                       "refuses a spec with no citations"]
    for row in rows:
        missing = [field for field in ("claim", "url", "version", "date")
                   if not row[field] or row[field].startswith("<")]
        if missing:
            reasons.append("citation %r is missing %s"
                           % (row["claim"] or row["entry"],
                              ", ".join(missing)))
            continue
        if not row["url"].startswith(("http://", "https://")):
            reasons.append("citation %r has no source URL"
                           % row["claim"])
        try:
            checked = datetime.date.fromisoformat(row["date"])
        except ValueError:
            reasons.append("citation %r has no valid checked date %r"
                           % (row["claim"], row["date"]))
            continue
        age = (today() - checked).days
        if age > STALE_DAYS:
            reasons.append("citation %r is stale — checked %s, %d days "
                           "ago (older than %d); re-check it before the "
                           "build starts" % (row["claim"], row["date"],
                                            age, STALE_DAYS))
    dependencies = parse_dependencies(section_body(text, "Dependencies"))
    covered = " ".join(row["claim"] for row in rows).lower()
    for name, known in dependencies:
        if known:
            continue
        if name.lower() not in covered:
            reasons.append("dependency %r has no citation in the Sources "
                           "section" % name)
    return (not reasons), reasons


def cmd_gate(args):
    passed, reasons = gate_spec(args.spec)
    if passed:
        print("GATE: PASS — %s cites its unfamiliar items (source URL, "
              "version, date checked; none stale)" % args.spec)
        return 0
    print("GATE: FAIL — research-first gate refuses %s:" % args.spec)
    for reason in reasons:
        print("  - %s" % reason)
    return 1


def cmd_self_test(args):
    """End-to-end check in a fresh temp dir. Used by CI and the evals."""
    failures = []

    def check(label, condition):
        print("self-test %s: %s" % ("PASS" if condition else "FAIL", label))
        if not condition:
            failures.append(label)

    def write_spec(name, body):
        path = os.path.join(tmp, name)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(body)
        return path

    with tempfile.TemporaryDirectory(prefix="peak-research-test-") as tmp:
        today_str = today().isoformat()
        old_str = (today() - datetime.timedelta(days=95)).isoformat()
        good = (
            "# Spec: loans\n\n"
            "## Dependencies\n\n"
            "- `BullMQ` 5.x\n"
            "- `PostgreSQL` 16 (known)\n\n"
            "## Sources (research-first gate)\n\n"
            "| Claim | Source URL | Version | Date checked | Evidence pack entry |\n"
            "| ----- | ---------- | ------- | ------------ | ------------------- |\n"
            "| BullMQ retry uses attempts and backoff | "
            "https://docs.bullmq.io/ | 5.x | %s | 1 |\n"
            % today_str)
        passed, _reasons = gate_spec(write_spec("good.md", good))
        check("spec with complete citations passes", passed)

        no_sources = (
            "# Spec: loans\n\n"
            "## Dependencies\n\n"
            "- `BullMQ` 5.x\n\n"
            "## Risks\n\n- none\n")
        passed, reasons = gate_spec(write_spec("no-sources.md", no_sources))
        check("spec with no Sources section is refused",
              not passed and any("no Sources" in r for r in reasons))

        missing_date = (
            "# Spec: loans\n\n"
            "## Dependencies\n\n"
            "- `BullMQ` 5.x\n\n"
            "## Sources (research-first gate)\n\n"
            "| Claim | Source URL | Version | Date checked | Evidence pack entry |\n"
            "| ----- | ---------- | ------- | ------------ | ------------------- |\n"
            "| BullMQ retry uses attempts and backoff | "
            "https://docs.bullmq.io/ | 5.x |  | 1 |\n")
        passed, reasons = gate_spec(write_spec("missing-date.md",
                                               missing_date))
        check("citation missing its date is refused",
              not passed and any("missing date" in r for r in reasons))

        stale = (
            "# Spec: loans\n\n"
            "## Dependencies\n\n"
            "- `BullMQ` 5.x\n\n"
            "## Sources (research-first gate)\n\n"
            "| Claim | Source URL | Version | Date checked | Evidence pack entry |\n"
            "| ----- | ---------- | ------- | ------------ | ------------------- |\n"
            "| BullMQ retry uses attempts and backoff | "
            "https://docs.bullmq.io/ | 5.x | %s | 1 |\n"
            % old_str)
        passed, reasons = gate_spec(write_spec("stale.md", stale))
        check("stale citation is refused, naming the entry",
              not passed and any("stale" in r for r in reasons))

        uncovered = (
            "# Spec: loans\n\n"
            "## Dependencies\n\n"
            "- `BullMQ` 5.x\n"
            "- `Redis` 7.x\n\n"
            "## Sources (research-first gate)\n\n"
            "| Claim | Source URL | Version | Date checked | Evidence pack entry |\n"
            "| ----- | ---------- | ------- | ------------ | ------------------- |\n"
            "| BullMQ retry uses attempts and backoff | "
            "https://docs.bullmq.io/ | 5.x | %s | 1 |\n"
            % today_str)
        passed, reasons = gate_spec(write_spec("uncovered.md", uncovered))
        check("dependency with no citation is refused, naming it",
              not passed and any("Redis" in r for r in reasons))

        known_ok = (
            "# Spec: loans\n\n"
            "## Dependencies\n\n"
            "- `BullMQ` 5.x\n"
            "- `PostgreSQL` 16 (known)\n\n"
            "## Sources (research-first gate)\n\n"
            "| Claim | Source URL | Version | Date checked | Evidence pack entry |\n"
            "| ----- | ---------- | ------- | ------------ | ------------------- |\n"
            "| BullMQ retry uses attempts and backoff | "
            "https://docs.bullmq.io/ | 5.x | %s | 1 |\n"
            % today_str)
        passed, _reasons = gate_spec(write_spec("known-ok.md", known_ok))
        check("(known) dependency needs no citation", passed)

    print("self-test: %s" % ("all passed" if not failures
                             else "FAILED: " + ", ".join(failures)))
    return 0 if not failures else 1


def build_parser():
    parser = argparse.ArgumentParser(
        prog="peak_research.py",
        description="Peak Research — the research-first gate as a "
        "checkable rule.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("gate", help="run the research-first gate on a spec")
    p.add_argument("--spec", required=True)
    sub.add_parser("self-test", help="end-to-end check in a temp dir")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "gate":
        return cmd_gate(args)
    if args.command == "self-test":
        return cmd_self_test(args)
    parser.error("unknown command %r" % args.command)
    return 1


if __name__ == "__main__":
    sys.exit(main())
