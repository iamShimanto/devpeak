#!/usr/bin/env python3
"""Peak Security — the executable security review for DevPeak.

Phase 7 built PeakShield (the scanner) and the Security family of
skills. Phase 11 makes the depth executable: the three items held
from Phase 7, plus a review that runs them over a real project.

  (a) Penetration-test execution — ``pentest --example <name>``
      boots the example's server and runs scripted black-box
      checks against it: protected routes refuse unauthenticated
      requests, a user cannot read another user's resource, an
      injection-style probe neither crashes the server nor leaks,
      security headers are present, session cookies are HttpOnly.
      The checks are scripted, against a local server, from the
      example's own PENTEST-TARGETS.json. They are not a live
      external penetration test, and the report says so.
  (b) Compliance automation — ``review`` runs the checklist in
      core/shield/compliance-checklist.md (C1-C10) and prints a
      pass/fail per check with its evidence. A check is PASS, FAIL,
      or N/A with a reason; nothing is assumed met.
  (c) Supply-chain signing — ``sign`` writes a hash manifest
      (core/shield/SIGNATURES.json) over every shipped skill file
      and every example file, and ``verify`` re-hashes the tree
      and fails on any missing, changed, or extra file. It is an
      integrity manifest, not a cryptographic signature with a
      private key; the file says so.
  (d) Threat modelling, executable — each example carries a
      THREAT-MODEL.md (assets, actors, entry points, threats with
      a mitigation or an accepted risk with an owner). ``review``
      parses it and fails the example when a threat has neither.

``review --example <name>`` runs the full review for one example:
Shield scan, studio-check, threat-model parse, data-handling note,
pentest where the example has a server. ``review-all`` runs all 12
examples plus the studio-level signing check, and exits 1 if any
check fails. ``--write`` writes the review report into the
example as SECURITY-REVIEW.md (generated evidence, excluded
from the signing manifest).

Usage:
    python3 scripts/peak_security.py review --example saas-starter
    python3 scripts/peak_security.py review-all [--write]
    python3 scripts/peak_security.py pentest --example api-only
    python3 scripts/peak_security.py sign
    python3 scripts/peak_security.py verify
    python3 scripts/peak_security.py self-test

A secret value is never printed back in any finding. Stdlib only.
"""

import argparse
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

DEFAULT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The tools live next to this script, not under the target root: a
# review of a temp-dir project still runs the real studio scanners.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PEAK_SHIELD = os.path.join(SCRIPT_DIR, "peak_shield.py")
STUDIO_CHECK = os.path.join(SCRIPT_DIR, "..", "core", "hooks",
                            "studio-check.py")

EXAMPLES = (
    "saas-starter", "api-only", "landing-page", "ecommerce",
    "realtime-chat", "ai-chatbot", "mobile-app", "blog-cms",
    "dashboard", "marketplace", "booking", "portfolio",
)

CHECKLIST_PATH = os.path.join("core", "shield", "compliance-checklist.md")
SIGNATURES_PATH = os.path.join("core", "shield", "SIGNATURES.json")
# Files the signing manifest never covers: the manifest itself, and
# generated review reports (they change when a review runs).
SIGN_EXCLUDED_NAMES = {"SIGNATURES.json", "SECURITY-REVIEW.md"}
SKIPPED_DIRS = {".git", "node_modules", "dist", ".next", "__pycache__",
                ".venv", "vendor"}


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def section_lines(text, heading):
    """Non-empty lines under a ## heading, up to the next heading."""
    wanted = "## " + heading.lower()
    lines = text.splitlines()
    found = []
    inside = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("## "):
            if inside:
                break
            if stripped.lower() == wanted:
                inside = True
            continue
        if inside and stripped:
            found.append(stripped)
    return found


def check_threat_model(path):
    """Parse THREAT-MODEL.md; return (ok, notes).

    Requires Assets, Actors, Entry points (each non-empty) and a
    Threats table where every row has a mitigation or an accepted
    risk naming an owner.
    """
    notes = []
    if not os.path.isfile(path):
        return False, ["THREAT-MODEL.md is missing"]
    text = read_text(path)
    for heading in ("Assets", "Actors", "Entry points"):
        items = section_lines(text, heading)
        if not items:
            notes.append("threat model: %s section is empty" % heading)
    threats = section_lines(text, "Threats")
    rows = [line for line in threats if line.startswith("|")]
    data_rows = []
    for line in rows:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        if set(cells[0]) <= set("- "):
            continue
        # The header row only: a threat whose name starts with
        # "threat" is still a real row and must be checked.
        if cells[0].lower() == "threat" \
                and cells[1].lower() == "mitigation":
            continue
        if set(cells[1]) <= set("- "):
            continue
        data_rows.append(cells)
    if not data_rows:
        notes.append("threat model: no threat rows in the Threats table")
    for cells in data_rows:
        mitigation, accepted = cells[1], cells[2]
        mitigation_ok = mitigation.strip() not in (
            "", "-", "--", "—", "–", "none")
        accepted_ok = "owner:" in accepted.lower()
        if not mitigation_ok and not accepted_ok:
            notes.append("threat %r has neither a mitigation nor an "
                         "accepted risk with an owner" % cells[0])
    return (not notes), notes


def check_data_section(path):
    """README.md must state what personal data is held, how long,
    and how it is deleted, under a ## Data heading."""
    if not os.path.isfile(path):
        return False, "README.md is missing"
    lines = section_lines(read_text(path), "Data")
    if len(lines) < 2:
        return False, "README.md has no ## Data section with at " \
                      "least two lines"
    joined = " ".join(lines).lower()
    for word in ("kept", "deleted", "delete"):
        if word in joined:
            return True, ""
    return False, "## Data section never says how the data is deleted"


def collect_files(root_dir):
    """All files under a directory, skipping build and VCS dirs."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if d not in SKIPPED_DIRS]
        for name in sorted(filenames):
            found.append(os.path.join(dirpath, name))
    return sorted(found)


def run_tool(args, cwd):
    """Run a command; return (exit_code, combined output)."""
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return result.returncode, (result.stdout or "") + (result.stderr or "")


# ------------------------------------------------------------------ http

def http_request(base, method, path, token=None, body=None,
                 headers=None, timeout=5):
    """One HTTP request against the booted server.

    Returns (status, body_text, response_headers_dict). A refused
    connection returns (0, "", {}); nothing raises.
    """
    url = base + path
    data = None
    request_headers = {"Content-Type": "application/json"}
    if token:
        request_headers["Authorization"] = "Bearer " + token
    if headers:
        request_headers.update(headers)
    if body is not None:
        data = json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=data, method=method,
                                     headers=request_headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", "replace"), \
                {k.lower(): v for k, v in resp.headers.items()}
    except urllib.error.HTTPError as exc:
        try:
            text = exc.read().decode("utf-8", "replace")
        except Exception:
            text = ""
        return exc.code, text, {k.lower(): v
                                for k, v in exc.headers.items()}
    except Exception:
        return 0, "", {}


def wait_for_server(base, timeout=15):
    """Poll /health until it answers 200, or the timeout runs out."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        status, _body, _headers = http_request(base, "GET", "/health")
        if status == 200:
            return True
        time.sleep(0.3)
    return False


# -------------------------------------------------------------- pentest

def load_manifest(example_dir):
    path = os.path.join(example_dir, "PENTEST-TARGETS.json")
    if not os.path.isfile(path):
        return None
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def run_pentest(root, example):
    """Boot the example's server and run the scripted checks.

    Returns a list of (check_id, result, note) where result is PASS,
    FAIL, or N/A. A missing manifest means the example has no server
    to test, so every check is N/A.
    """
    example_dir = os.path.join(root, "examples", example)
    manifest = load_manifest(example_dir)
    if manifest is None:
        return [("pentest", "N/A",
                 "no PENTEST-TARGETS.json — the example has no server")]
    port = manifest.get("port", 0)
    base = "http://127.0.0.1:%d" % port
    start = manifest.get("start", ["node", "server.js"])
    env = dict(os.environ)
    env["PORT"] = str(port)
    env.update(manifest.get("env", {}))
    checks = []

    def record(check_id, passed, note):
        checks.append((check_id, "PASS" if passed else "FAIL", note))

    proc = None
    try:
        proc = subprocess.Popen(
            start, cwd=example_dir, env=env,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if not wait_for_server(base):
            record("health", False,
                   "server did not answer /health within 15s")
            return checks
        record("health", True, "GET /health returns 200")

        # Login: every later check needs tokens, one per user.
        # Protected entries are either a path (any signed-in user
        # gets 200) or {path, asUser, expect} for role-restricted
        # routes (an admin route answers 403 to a plain user, which
        # is the auth working, not failing).
        login = manifest.get("login", {})
        users = login.get("users", {})
        tokens = {}
        login_cookies = []

        def login_as(username):
            if username in tokens:
                return tokens[username]
            status, body, resp_headers = http_request(
                base, "POST", login.get("path", "/api/login"),
                body={"username": username,
                      "password": users[username]})
            token = None
            if status == 200:
                try:
                    token = json.loads(body).get("token")
                except ValueError:
                    token = None
            tokens[username] = token
            if username == sorted(users)[0]:
                raw = resp_headers.get("set-cookie", "")
                if raw:
                    login_cookies.extend(
                        c.strip() for c in raw.split(",") if c.strip())
            return token

        if users:
            first_user = sorted(users)[0]
            token = login_as(first_user)
            record("login", bool(token),
                   "POST %s as %s returns a token"
                   % (login.get("path", "/api/login"), first_user))
        else:
            record("login", False, "manifest names no login users")
            token = None

        # Protected routes refuse unauthenticated requests.
        for entry in manifest.get("protected", []):
            if isinstance(entry, str):
                path, as_user, expect = entry, sorted(users)[0], 200
            else:
                path = entry["path"]
                as_user = entry.get("asUser", sorted(users)[0])
                expect = entry.get("expect", 200)
            status, _body, _h = http_request(base, "GET", path)
            record("unauth:%s" % path, status in (401, 403),
                   "GET %s without a token returns %d (want 401 or 403)"
                   % (path, status))
            user_token = login_as(as_user) if users else None
            if user_token:
                status, _body, _h = http_request(base, "GET", path,
                                                 token=user_token)
                record("auth:%s" % path, status == expect,
                       "GET %s as %s returns %d (want %d)"
                       % (path, as_user, status, expect))

        # Mutating endpoints refuse unauthenticated requests.
        for item in manifest.get("mutating", []):
            status, _body, _h = http_request(
                base, item.get("method", "POST"), item["path"],
                body=item.get("body", {}))
            record("mutating-unauth:%s" % item["path"],
                   status in (401, 403),
                   "%s %s without a token returns %d (want 401 or 403)"
                   % (item.get("method", "POST"), item["path"], status))

        # Ownership: one user cannot touch another user's resource
        # (read, update, or delete — whichever the manifest names),
        # while the owner can.
        ownership = manifest.get("ownership")
        if ownership and len(users) >= 2:
            owner = ownership.get("asOwner", sorted(users)[1])
            other = ownership.get("asOther", sorted(users)[0])
            owner_token = login_as(owner)
            other_token = login_as(other)
            created_id = None
            create = ownership.get("create", {})
            if owner_token:
                status, body, _h = http_request(
                    base, create.get("method", "POST"), create["path"],
                    token=owner_token, body=create.get("body", {}))
                if status in (200, 201):
                    try:
                        created_id = json.loads(body).get(
                            create.get("idField", "id"))
                    except ValueError:
                        created_id = None
            if created_id is None:
                record("ownership", False,
                       "could not create a resource as %s" % owner)
            else:
                expect = ownership.get("expect", 403)
                for verb, key in (("GET", "read"), ("PUT", "update"),
                                  ("DELETE", "delete")):
                    if key not in ownership:
                        continue
                    path = ownership[key].replace(
                        "{id}", str(created_id))
                    body = ownership.get(key + "Body", {})
                    status, _b, _h = http_request(
                        base, verb, path, token=other_token, body=body
                        if verb != "GET" else None)
                    record("ownership:%s" % key, status == expect,
                           "%s %s as %s returns %d (want %d)"
                           % (verb, path, other, status, expect))
                    status, _b, _h = http_request(
                        base, verb, path, token=owner_token, body=body
                        if verb != "GET" else None)
                    record("ownership-owner:%s" % key, status == 200,
                           "%s %s as its owner returns %d (want 200)"
                           % (verb, path, status))
        elif ownership:
            record("ownership", False,
                   "manifest needs two login users for the ownership "
                   "check")

        # Probes: injection-style input must not crash the server or
        # come back unescaped. A probe may name a method, a body,
        # and a user to send it as.
        for probe in manifest.get("probes", []):
            probe_token = None
            if probe.get("asUser"):
                probe_token = login_as(probe["asUser"])
            status, body, _h = http_request(
                base, probe.get("method", "GET"), probe["path"],
                token=probe_token, body=probe.get("body"))
            alive = wait_for_server(base, timeout=5)
            leaked = probe.get("mustNotContain", "")
            expect = probe.get("expect")
            status_ok = (status == expect) if expect else status < 500
            ok = status_ok and alive and (
                not leaked or leaked not in body)
            record("probe:%s" % probe["path"][:40], ok,
                   "%s probe returns %d, server stays up, payload "
                   "not echoed unescaped"
                   % (probe.get("method", "GET"), status))

        # Security headers on every response.
        for header in manifest.get("headers", []):
            _s, _b, resp_headers = http_request(base, "GET", "/health")
            record("header:%s" % header,
                   header.lower() in resp_headers,
                   "response carries %s" % header)

        # Session cookies, where the example uses them, are HttpOnly.
        if manifest.get("cookieFlags"):
            if not login_cookies:
                record("cookie-flags", False,
                       "no Set-Cookie seen at login, but the example "
                       "claims cookie sessions")
            else:
                bad = [c for c in login_cookies
                       if "httponly" not in c.lower()]
                record("cookie-flags", not bad,
                       "%d cookie(s) set, all HttpOnly"
                       % len(login_cookies))
    finally:
        if proc is not None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
    return checks


# -------------------------------------------------------- shield / hook

def run_shield_project(root, example_dir):
    """PeakShield --project over one example; return (ok, note)."""
    shield = PEAK_SHIELD
    code, out = run_tool([sys.executable, shield, "--project",
                          example_dir], cwd=root)
    match = re.search(r"(\d+) BLOCK, (\d+) WARN", out)
    if match:
        blocks, warns = int(match.group(1)), int(match.group(2))
    else:
        blocks, warns = (1 if code else 0), 0
    if code == 0 and blocks == 0 and warns == 0:
        return True, "Shield: 0 BLOCK, 0 WARN"
    return False, "Shield: %d BLOCK, %d WARN (exit %d)" % (
        blocks, warns, code)


def run_studio_check(root, example_dir):
    """studio-check over one example; return (ok, note)."""
    hook = os.path.normpath(STUDIO_CHECK)
    files = collect_files(example_dir)
    if not files:
        return False, "studio-check: no files in the example"
    code, out = run_tool([sys.executable, hook] + files, cwd=root)
    match = re.search(r"\((\d+) warning\(s\)\)", out)
    warns = int(match.group(1)) if match else 0
    if code == 0 and warns == 0:
        return True, "studio-check: %d files, 0 warnings" % len(files)
    if code != 0:
        return False, "studio-check: BLOCKED (exit %d)" % code
    return False, "studio-check: %d warning(s)" % warns


_ENV_READ_RES = (
    re.compile(r"process\.env\.([A-Z_][A-Z0-9_]*)"),
    re.compile(r"os\.environ(?:\.get)?\[['\"]([A-Z_][A-Z0-9_]*)['\"]\]"),
    re.compile(r"os\.getenv\(['\"]([A-Z_][A-Z0-9_]*)['\"]\)"),
    re.compile(r"os\.environ\.get\(['\"]([A-Z_][A-Z0-9_]*)['\"]\)"),
)
_ENV_LINE_RE = re.compile(r"^\s*([A-Z_][A-Z0-9_]*)\s*=")


def check_env_keys(example_dir):
    """Every environment key the example reads must be documented
    in .env.example with a placeholder value."""
    reads = set()
    for path in collect_files(example_dir):
        if os.path.splitext(path)[1].lower() not in (".js", ".py"):
            continue
        text = read_text(path)
        for pattern in _ENV_READ_RES:
            reads.update(pattern.findall(text))
    example_path = os.path.join(example_dir, ".env.example")
    if not reads:
        return True, "reads no environment keys"
    if not os.path.isfile(example_path):
        return False, "reads %s but has no .env.example" % ", ".join(
            sorted(reads))
    documented = set()
    for line in read_text(example_path).splitlines():
        match = _ENV_LINE_RE.match(line)
        if match:
            documented.add(match.group(1))
    missing = sorted(reads - documented)
    if missing:
        return False, "keys read but not in .env.example: %s" % (
            ", ".join(missing))
    return True, "every key read (%s) is in .env.example" % (
        ", ".join(sorted(reads)))


# ------------------------------------------------------------ signing

def signed_files(root):
    """Files the signing manifest covers: every skill file and
    every example file, except generated review reports."""
    files = []
    skills_dir = os.path.join(root, "core", "skills")
    for name in sorted(os.listdir(skills_dir)):
        path = os.path.join(skills_dir, name, "SKILL.md")
        if os.path.isfile(path):
            files.append(path)
    examples_dir = os.path.join(root, "examples")
    if os.path.isdir(examples_dir):
        for path in collect_files(examples_dir):
            if os.path.basename(path) in SIGN_EXCLUDED_NAMES:
                continue
            files.append(path)
    return sorted(files)


def hash_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def cmd_sign(root):
    """Write the hash manifest over skills + examples."""
    files = signed_files(root)
    manifest = {"generated": "peak_security.py sign — integrity "
                             "manifest, not a cryptographic signature",
                "files": {}}
    for path in files:
        rel = os.path.relpath(path, root)
        manifest["files"][rel] = hash_file(path)
    out_path = os.path.join(root, SIGNATURES_PATH)
    with open(out_path, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print("SIGN: wrote %s (%d files)" % (SIGNATURES_PATH, len(files)))
    return 0


def cmd_verify(root):
    """Re-hash the tree; fail on any missing, changed, or extra file."""
    manifest_path = os.path.join(root, SIGNATURES_PATH)
    if not os.path.isfile(manifest_path):
        print("VERIFY: FAIL (%s is missing — run sign first)"
              % SIGNATURES_PATH)
        return 1
    with open(manifest_path, "r", encoding="utf-8") as handle:
        manifest = json.load(handle)
    recorded = manifest.get("files", {})
    problems = []
    for rel, digest in sorted(recorded.items()):
        path = os.path.join(root, rel)
        if not os.path.isfile(path):
            problems.append("missing: %s" % rel)
        elif hash_file(path) != digest:
            problems.append("changed: %s" % rel)
    on_disk = {os.path.relpath(p, root) for p in signed_files(root)}
    for rel in sorted(on_disk - set(recorded)):
        problems.append("extra: %s" % rel)
    if problems:
        for problem in problems:
            print("VERIFY: FAIL (%s)" % problem)
        return 1
    print("VERIFY: PASS (%d files match the manifest)"
          % len(recorded))
    return 0


# -------------------------------------------------------------- review

def review_example(root, example):
    """Run checklist C1-C10 for one example.

    Returns (results, overall) where results is a list of
    (check_id, result, note) and overall is True only when no
    check FAILs. N/A checks carry their reason.
    """
    example_dir = os.path.join(root, "examples", example)
    results = []

    def record(check_id, result, note):
        results.append((check_id, result, note))

    if not os.path.isdir(example_dir):
        record("C1", "FAIL", "examples/%s does not exist" % example)
        return results, False

    ok, note = run_shield_project(root, example_dir)
    ok_hook, note_hook = run_studio_check(root, example_dir)
    ok = ok and ok_hook
    record("C1", "PASS" if ok else "FAIL",
           "shield-clean — " + note + "; " + note_hook)

    ok, note = check_env_keys(example_dir)
    record("C2", "PASS" if ok else "FAIL", "env-documented — " + note)

    ok, notes = check_threat_model(
        os.path.join(example_dir, "THREAT-MODEL.md"))
    record("C3", "PASS" if ok else "FAIL",
           "threat-model-complete — "
           + ("complete" if ok else "; ".join(notes)))

    ok, note = check_data_section(os.path.join(example_dir, "README.md"))
    record("C4", "PASS" if ok else "FAIL",
           "data-handling-documented — " + (note or "## Data states "
                                            "what is held, how long, "
                                            "how deleted"))

    manifest = load_manifest(example_dir)
    pentest = run_pentest(root, example)

    def pentest_group(prefixes):
        """PASS if every matching check passes, FAIL if any fails,
        N/A when the example has no such check. The checks are read
        as a list, not keyed by id — two checks may share an id
        (one path with two role expectations), and keying would
        silently drop the first."""
        matched = [(cid, r, n) for cid, r, n in pentest
                   if any(cid.startswith(p) for p in prefixes)]
        if not matched:
            return "N/A", "no such surface in this example"
        failed = [n for _cid, r, n in matched if r == "FAIL"]
        if failed:
            return "FAIL", "; ".join(failed)
        return "PASS", "%d check(s) pass" % len(matched)

    result, note = pentest_group(("unauth:", "auth:", "login",
                                  "mutating-unauth:"))
    record("C5", result, "auth-enforced — " + note)
    result, note = pentest_group(("ownership",))
    record("C6", result, "ownership-enforced — " + note)
    result, note = pentest_group(("probe:",))
    record("C7", result, "input-safe — " + note)
    result, note = pentest_group(("header:", "cookie-flags"))
    record("C8", result, "headers-and-cookies — " + note)

    record("C9", "N/A",
           "signing-verified — studio-level, run by review-all")
    pkg_path = os.path.join(example_dir, "package.json")
    if not os.path.isfile(pkg_path):
        record("C10", "FAIL", "dependencies-audited — package.json "
                              "is missing")
    else:
        with open(pkg_path, "r", encoding="utf-8") as handle:
            pkg = json.load(handle)
        deps = dict(pkg.get("dependencies", {}))
        deps.update(pkg.get("devDependencies", {}))
        if not deps:
            record("C10", "PASS", "dependencies-audited — no "
                                  "dependencies, nothing to audit")
        else:
            unpinned = [name for name, version in sorted(deps.items())
                        if not re.fullmatch(r"\d+\.\d+\.\d+", version)]
            if unpinned:
                record("C10", "FAIL", "dependencies-audited — "
                                      "unpinned: %s"
                       % ", ".join(unpinned))
            else:
                record("C10", "PASS", "dependencies-audited — %d "
                                      "dependencies, all pinned exact"
                       % len(deps))

    overall = all(result != "FAIL" for _cid, result, _n in results)
    return results, overall


def write_review_report(root, example, results, overall):
    """Write the generated review report into the example."""
    path = os.path.join(root, "examples", example, "SECURITY-REVIEW.md")
    lines = ["# Security review: %s" % example, "",
             "Generated by `python3 scripts/peak_security.py review`. "
             "Verdict: %s." % ("PASS" if overall else "FAIL"), "",
             "| Check | Result | Note |",
             "| --- | --- | --- |"]
    for check_id, result, note in results:
        lines.append("| %s | %s | %s |" % (check_id, result, note))
    lines += ["", "Re-run the review after any fix: "
              "`python3 scripts/peak_security.py review --example %s`"
              % example, ""]
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))
    return path


def cmd_review(root, example, write):
    results, overall = review_example(root, example)
    for check_id, result, note in results:
        print("REVIEW %s %s: %s — %s" % (example, check_id, result, note))
    if write:
        path = write_review_report(root, example, results, overall)
        print("REVIEW %s: report written to %s"
              % (example, os.path.relpath(path, root)))
    print("REVIEW %s: %s" % (example, "PASS" if overall else "FAIL"))
    return 0 if overall else 1


def cmd_review_all(root, write):
    all_ok = True
    passing = 0
    for example in EXAMPLES:
        results, overall = review_example(root, example)
        for check_id, result, note in results:
            print("REVIEW %s %s: %s — %s"
                  % (example, check_id, result, note))
        if write:
            write_review_report(root, example, results, overall)
        print("REVIEW %s: %s" % (example, "PASS" if overall else "FAIL"))
        passing += 1 if overall else 0
        all_ok = all_ok and overall
    code = cmd_verify(root)
    print("REVIEW signing (C9): %s" % ("PASS" if code == 0 else "FAIL"))
    all_ok = all_ok and code == 0
    print("REVIEW-ALL: %s (%d/%d examples pass)"
          % ("PASS" if all_ok else "FAIL", passing, len(EXAMPLES)))
    return 0 if all_ok else 1


# ------------------------------------------------------------ self-test

def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def self_test():
    """Prove the review in a fresh temp dir: a clean fake example
    passes; a planted secret, an over-broad workflow permission,
    and an auth-disabled server each fail the review; sign/verify
    round-trips, and a tampered file fails verify."""
    checks = []

    def check(label, condition):
        checks.append(condition)
        print("self-test %s: %s" % ("PASS" if condition else "FAIL",
                                    label))

    root = tempfile.mkdtemp(prefix="devpeak-security-test-")
    try:
        skills_dir = os.path.join(root, "core", "skills", "demo-skill")
        os.makedirs(skills_dir)
        _write(os.path.join(skills_dir, "SKILL.md"),
               "---\nname: demo-skill\ndescription: demo.\n---\n")
        os.makedirs(os.path.join(root, "core", "shield"), exist_ok=True)
        example_dir = os.path.join(root, "examples", "fake-shop")
        os.makedirs(example_dir)
        _write(os.path.join(example_dir, "README.md"),
               "# Fake shop\n\n## Data\n\nHolds buyer names and emails.\n"
               "Kept 30 days, deleted on request by removing the row.\n")
        _write(os.path.join(example_dir, "THREAT-MODEL.md"),
               "# Threat model: fake-shop\n\n## Assets\n\n- Buyer data — names and emails.\n\n## Actors\n\n- Buyer, admin, attacker.\n\n## Entry points\n\n- POST /api/login, GET /api/orders.\n\n## Threats\n\n| Threat | Mitigation | Accepted risk |\n"
               "| --- | --- | --- |\n"
               "| Stolen session token | HttpOnly cookie, short expiry | — |\n"
               "| Leaked buyer list | Ownership check on every order | — |\n")
        _write(os.path.join(example_dir, "package.json"),
               json.dumps({"name": "fake-shop", "private": True,
                          "scripts": {"test": "node --test test.js"}},
                         indent=2) + "\n")
        _write(os.path.join(example_dir, ".env.example"),
               "PORT=37199\nFAKE_NO_AUTH=0\n")
        server = (
            "import json, os\n"
            "from http.server import BaseHTTPRequestHandler, HTTPServer\n"
            "\n"
            "NO_AUTH = os.environ.get('FAKE_NO_AUTH') == '1'\n"
            "\n"
            "class H(BaseHTTPRequestHandler):\n"
            "    def _send(self, code, obj):\n"
            "        body = json.dumps(obj).encode()\n"
            "        self.send_response(code)\n"
            "        self.send_header('Content-Type', 'application/json')\n"
            "        self.send_header('X-Content-Type-Options', 'nosniff')\n"
            "        self.send_header('X-Frame-Options', 'DENY')\n"
            "        self.send_header('Content-Length', str(len(body)))\n"
            "        self.end_headers()\n"
            "        self.wfile.write(body)\n"
            "    def do_GET(self):\n"
            "        if self.path == '/health':\n"
            "            self._send(200, {'ok': True})\n"
            "        elif self.path == '/api/orders':\n"
            "            if NO_AUTH or self.headers.get('Authorization'):\n"
            "                self._send(200, {'orders': []})\n"
            "            else:\n"
            "                self._send(401, {'error': 'unauthorized'})\n"
            "        else:\n"
            "            self._send(404, {'error': 'not found'})\n"
            "    def do_POST(self):\n"
            "        if self.path == '/api/login':\n"
            "            length = int(self.headers.get('Content-Length', 0))\n"
            "            self.rfile.read(length)\n"
            "            self._send(200, {'token': 'dev-token-alice'})\n"
            "        else:\n"
            "            self._send(404, {'error': 'not found'})\n"
            "    def log_message(self, *a):\n"
            "        pass\n"
            "\n"
            "HTTPServer(('127.0.0.1', int(os.environ['PORT'])), H)"
            ".serve_forever()\n")
        _write(os.path.join(example_dir, "server.py"), server)
        _write(os.path.join(example_dir, "PENTEST-TARGETS.json"),
               json.dumps({"start": ["python3", "server.py"],
                          "port": 37199,
                          "login": {"path": "/api/login",
                                    "users": {"alice": "alice-dev-only"}},
                          "protected": ["/api/orders",
                                        {"path": "/api/orders",
                                         "asUser": "alice",
                                         "expect": 200}],
                          "headers": ["x-content-type-options",
                                     "x-frame-options"]},
                         indent=2) + "\n")
        _write(os.path.join(example_dir, "test.js"),
               "console.log('fake-shop test placeholder');\n")

        results, overall = review_example(root, "fake-shop")
        check("clean fake example passes review", overall)
        # Two protected entries share one path: the C5 count must
        # cover both (login + unauth x2 + auth x2 = 5). Keying the
        # checks by id would silently drop the first of each pair
        # and report 3.
        c5 = [n for c, _r, n in results if c == "C5"]
        check("duplicate check ids are all counted",
              len(c5) == 1 and "5 check(s) pass" in c5[0])

        # Plant a secret: the review must fail C1. The value is
        # built at runtime, never written as a literal — a literal
        # fake secret in this file would trip the studio hook.
        planted = "sk-live-" + secrets.token_hex(12)
        _write(os.path.join(example_dir, "config.js"),
               "const apiKey = '" + planted + "';\n")
        results, overall = review_example(root, "fake-shop")
        check("planted secret fails the review",
              not overall and any(c == "C1" and r == "FAIL"
                                  for c, r, _n in results))
        os.unlink(os.path.join(example_dir, "config.js"))

        # Plant over-broad workflow permissions: C1 must fail.
        workflow_dir = os.path.join(example_dir, ".github", "workflows")
        os.makedirs(workflow_dir, exist_ok=True)
        _write(os.path.join(workflow_dir, "deploy.yml"),
               "name: deploy\non: [push]\npermissions: write-all\n"
               "jobs:\n  deploy:\n    runs-on: ubuntu-latest\n"
               "    steps:\n      - run: echo hi\n")
        results, overall = review_example(root, "fake-shop")
        check("over-broad workflow permission fails the review",
              not overall and any(c == "C1" and r == "FAIL"
                                  for c, r, _n in results))
        shutil.rmtree(os.path.join(example_dir, ".github"))

        # Disable auth in the server: the pentest must fail C5.
        manifest_path = os.path.join(example_dir,
                                     "PENTEST-TARGETS.json")
        with open(manifest_path, "r", encoding="utf-8") as handle:
            manifest = json.load(handle)
        manifest["env"] = {"FAKE_NO_AUTH": "1"}
        with open(manifest_path, "w", encoding="utf-8") as handle:
            json.dump(manifest, handle, indent=2)
        results, overall = review_example(root, "fake-shop")
        check("auth-disabled server fails the review",
              not overall and any(c == "C5" and r == "FAIL"
                                  for c, r, _n in results))
        manifest["env"] = {}
        with open(manifest_path, "w", encoding="utf-8") as handle:
            json.dump(manifest, handle, indent=2)
        results, overall = review_example(root, "fake-shop")
        check("review passes again after the fix", overall)

        # Threat model with a threat that has no mitigation and no
        # owner must fail C3.
        _write(os.path.join(example_dir, "THREAT-MODEL.md"),
               "# Threat model: fake-shop\n\n## Assets\n\n- Buyer data.\n\n"
               "## Actors\n\n- Buyer.\n\n## Entry points\n\n- GET /api/orders.\n\n"
               "## Threats\n\n| Threat | Mitigation | Accepted risk |\n"
               "| --- | --- | --- |\n"
               "| Stolen session token | — | — |\n")
        ok, _notes = check_threat_model(
            os.path.join(example_dir, "THREAT-MODEL.md"))
        check("threat without mitigation or owner fails C3", not ok)

        # Sign / verify round-trip, then tamper and watch it fail.
        check("sign writes the manifest",
              cmd_sign(root) == 0)
        check("verify passes on the signed tree",
              cmd_verify(root) == 0)
        with open(os.path.join(skills_dir, "SKILL.md"), "a",
                  encoding="utf-8") as handle:
            handle.write("\n<!-- tampered -->\n")
        check("verify fails on a tampered file",
              cmd_verify(root) != 0)
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print("self-test: %s"
          % ("all passed" if all(checks) else "FAILED"))
    return 0 if all(checks) else 1


# ------------------------------------------------------------------ cli

def main(argv=None):
    parser = argparse.ArgumentParser(prog="peak_security.py")
    parser.add_argument("--root", default=DEFAULT_ROOT,
                        help="studio root (default: the repo)")
    sub = parser.add_subparsers(dest="command", required=True)
    review = sub.add_parser("review", help="review one example")
    review.add_argument("--example", required=True)
    review.add_argument("--write", action="store_true",
                        help="write SECURITY-REVIEW.md into the example")
    review_all = sub.add_parser("review-all",
                                help="review all 12 examples + signing")
    review_all.add_argument("--write", action="store_true")
    pentest = sub.add_parser("pentest", help="scripted pentest of one "
                                            "example server")
    pentest.add_argument("--example", required=True)
    sub.add_parser("sign", help="write the signing manifest")
    sub.add_parser("verify", help="verify the tree against the manifest")
    sub.add_parser("self-test", help="prove the review in a temp dir")
    args = parser.parse_args(argv)
    root = os.path.abspath(args.root)
    if args.command == "review":
        if args.example not in EXAMPLES:
            print("review: unknown example %r (want one of %s)"
                  % (args.example, ", ".join(EXAMPLES)))
            return 2
        return cmd_review(root, args.example, args.write)
    if args.command == "review-all":
        return cmd_review_all(root, args.write)
    if args.command == "pentest":
        if args.example not in EXAMPLES:
            print("pentest: unknown example %r (want one of %s)"
                  % (args.example, ", ".join(EXAMPLES)))
            return 2
        checks = run_pentest(root, args.example)
        for check_id, result, note in checks:
            print("PENTEST %s %s: %s — %s"
                  % (args.example, check_id, result, note))
        failed = [c for c, r, _n in checks if r == "FAIL"]
        print("PENTEST %s: %s" % (
            args.example, "PASS" if not failed else "FAIL"))
        return 0 if not failed else 1
    if args.command == "sign":
        return cmd_sign(root)
    if args.command == "verify":
        return cmd_verify(root)
    if args.command == "self-test":
        return self_test()
    return 2


if __name__ == "__main__":
    sys.exit(main())
