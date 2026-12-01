#!/usr/bin/env python3
"""Peak Ship — the deploy tool for the DevPeak Ship and operate system.

Deploys one version of a small service from a source directory into
versioned release directories, switches the `current` link, starts the
service, and proves it with a health check. A failed health check
rolls the deploy back to the previous version automatically, so a bad
deploy never stays live.

This is the honest local equivalent of a container or VPS deploy: the
same order (install, switch, verify, record), the same rollback rule
(a failed live check rolls back now), and the same record. It is not
a container runtime and not a cluster — the docker-setup and
kubernetes-setup skills own those, and this tool never pretends to
be them.

Layout inside a project (all plain files, under .devpeak/ship/):

    releases/<version>/    one directory per deployed version
    current -> releases/<version>   symlink to the live version
    state.json             current/previous version, pid, history
    <version>.log          the running service's output

Usage (run from anywhere; --root defaults to the current directory):

    python3 scripts/peak_ship.py --root <project> deploy \
        --version 0.3.0 --source ./build --port 8100
    python3 scripts/peak_ship.py --root <project> rollback
    python3 scripts/peak_ship.py --root <project> health \
        --port 8100 [--expect-version 0.3.0]
    python3 scripts/peak_ship.py self-test

The service is started with a command the project names (default
`node server.js`, overridable with --start). The command must serve
GET /health answering JSON with "status": "healthy" and a "version"
field. The health check reads only 127.0.0.1, never a remote host.

Exit 0 on success, exit 1 on any failure — including a deploy whose
health check fails, which rolls back first and then reports the
failure. Stdlib only.
"""

import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

IGNORE_DIRS = {".git", "node_modules", "__pycache__", ".venv", "dist"}
IGNORE_FILES = {".env"}


def ship_dir(root):
    return os.path.join(root, ".devpeak", "ship")


def state_path(root):
    return os.path.join(ship_dir(root), "state.json")


def read_state(root):
    path = state_path(root)
    if not os.path.isfile(path):
        return {"current": None, "previous": None, "pid": None,
                "history": []}
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def write_state(root, state):
    os.makedirs(ship_dir(root), exist_ok=True)
    with open(state_path(root), "w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2, sort_keys=True)
        handle.write("\n")


def free_port():
    """A free loopback port, for the self-test only."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


def health_check(port, expect_version=None, timeout=5):
    """GET /health on 127.0.0.1. Returns (ok, detail).

    ok is True only when the endpoint answers 200 with JSON whose
    "status" is "healthy" and, where expected, whose "version"
    matches. The detail never carries a secret — only status and
    version strings the service itself publishes.
    """
    url = "http://127.0.0.1:%d/health" % port
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            body = response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as err:
        return False, "health answered HTTP %d" % err.code
    except (urllib.error.URLError, OSError, TimeoutError) as err:
        return False, "health unreachable: %s" % err
    try:
        data = json.loads(body)
    except ValueError:
        return False, "health did not answer JSON"
    if data.get("status") != "healthy":
        return False, "health status is %r, not 'healthy'" % (
            data.get("status"),)
    version = data.get("version")
    if expect_version is not None and version != expect_version:
        return False, "health version is %r, expected %r" % (
            version, expect_version)
    return True, "healthy (version %s)" % version


def wait_healthy(port, expect_version=None, tries=20, delay=0.5):
    """Poll the health endpoint until it answers healthy, or give up."""
    last = "health never answered"
    for _ in range(tries):
        ok, detail = health_check(port, expect_version)
        if ok:
            return True, detail
        last = detail
        time.sleep(delay)
    return False, last


def stop_pid(pid):
    """Stop a recorded service process, gently then firmly.

    Our own child is reaped with waitpid: kill(pid, 0) alone cannot
    tell a zombie from a live process, so a reaped-but-unwaited child
    would burn the whole timeout before the SIGKILL. A pid from an
    earlier CLI run is not our child (waitpid raises
    ChildProcessError at once), so that case falls back to polling
    kill(pid, 0) — a non-child that has died is gone, never a zombie.
    """
    if not pid:
        return
    try:
        os.kill(pid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError, OSError):
        return
    try:
        done, _status = os.waitpid(pid, os.WNOHANG)
        ours = True
    except ChildProcessError:
        done, ours = 0, False
    if done:
        return
    for _ in range(20):
        if ours:
            try:
                done, _status = os.waitpid(pid, os.WNOHANG)
            except ChildProcessError:
                return
            if done:
                return
        else:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return
            except PermissionError:
                return
        time.sleep(0.25)
    try:
        os.kill(pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError, OSError):
        pass
    if ours:
        try:
            os.waitpid(pid, 0)
        except ChildProcessError:
            pass


def start_service(root, version, port, start_cmd):
    """Start the service from releases/<version> and wait for health."""
    release = os.path.join(ship_dir(root), "releases", version)
    log_path = os.path.join(ship_dir(root), version + ".log")
    log = open(log_path, "ab")
    proc = subprocess.Popen(
        start_cmd, shell=False, cwd=release, stdout=log, stderr=log,
        env={**os.environ, "PORT": str(port)})
    log.close()  # the child holds its own copy of the descriptor
    ok, detail = wait_healthy(port, expect_version=version)
    if not ok:
        stop_pid(proc.pid)
        return None, detail
    return proc.pid, detail


def switch_link(root, version):
    """Point `current` at releases/<version>."""
    link = os.path.join(ship_dir(root), "current")
    target = os.path.join("releases", version)
    if os.path.islink(link) or os.path.exists(link):
        os.unlink(link)
    os.symlink(target, link)


def cmd_deploy(args):
    """Deploy one version: install, switch, start, verify, record."""
    root = args.root
    version = args.version
    source = os.path.abspath(args.source)
    if not os.path.isdir(source):
        print("deploy: source %s is not a directory" % source)
        return 1
    release = os.path.join(ship_dir(root), "releases", version)
    if os.path.exists(release) and not args.force:
        print("deploy: version %s is already deployed — use --force "
              "to replace it" % version)
        return 1
    state = read_state(root)
    previous = state.get("current")
    print("deploy: installing %s from %s" % (version, source))
    if os.path.exists(release):
        shutil.rmtree(release)
    shutil.copytree(
        source, release,
        ignore=shutil.ignore_patterns(*IGNORE_FILES),
        ignore_dangling_symlinks=True)
    # copytree copies ignored directories too; remove them after.
    for ignored in IGNORE_DIRS:
        path = os.path.join(release, ignored)
        if os.path.isdir(path):
            shutil.rmtree(path)
    stop_pid(state.get("pid"))
    switch_link(root, version)
    pid, detail = start_service(root, version, args.port,
                                args.start)
    if pid is None:
        print("deploy: health check failed (%s) — rolling back" % detail)
        if previous:
            switch_link(root, previous)
            pid2, detail2 = start_service(root, previous, args.port,
                                          args.start)
            if pid2 is not None:
                state["current"] = previous
                state["pid"] = pid2
                state["history"].append(
                    {"version": version, "result": "failed",
                     "reason": detail,
                     "rolled_back_to": previous})
                write_state(root, state)
                print("deploy: rolled back to %s (%s)"
                      % (previous, detail2))
            else:
                state["current"] = None
                state["pid"] = None
                state["history"].append(
                    {"version": version, "result": "failed",
                     "reason": detail, "rolled_back_to": None})
                write_state(root, state)
                print("deploy: rollback also failed (%s) — nothing "
                      "is running" % detail2)
        else:
            state["current"] = None
            state["pid"] = None
            state["history"].append(
                {"version": version, "result": "failed",
                 "reason": detail, "rolled_back_to": None})
            write_state(root, state)
            print("deploy: no previous version — nothing is running")
        return 1
    state["previous"] = previous
    state["current"] = version
    state["pid"] = pid
    state["history"].append({"version": version, "result": "deployed",
                             "health": detail})
    write_state(root, state)
    print("deploy: %s live on port %d (%s)" % (version, args.port, detail))
    return 0


def cmd_rollback(args):
    """Roll back to the previous version and prove it with health."""
    root = args.root
    state = read_state(root)
    previous = state.get("previous")
    current = state.get("current")
    if not previous:
        print("rollback: no previous version recorded — nothing to "
              "roll back to")
        return 1
    if previous == current:
        print("rollback: previous version is the live version already")
        return 1
    print("rollback: %s -> %s" % (current, previous))
    stop_pid(state.get("pid"))
    switch_link(root, previous)
    pid, detail = start_service(root, previous, args.port, args.start)
    if pid is None:
        print("rollback: health check failed (%s) — the previous "
              "version did not come back" % detail)
        state["current"] = None
        state["pid"] = None
        write_state(root, state)
        return 1
    state["current"] = previous
    state["previous"] = current
    state["pid"] = pid
    state["history"].append({"version": previous, "result": "rolled back",
                             "health": detail})
    write_state(root, state)
    print("rollback: %s live on port %d (%s)" % (previous, args.port,
                                                detail))
    return 0


def cmd_health(args):
    """Check the health endpoint and report the result."""
    ok, detail = health_check(args.port, args.expect_version)
    print("health: %s" % detail)
    return 0 if ok else 1


def write_app(directory, version, healthy=True):
    """A tiny service for the self-test: answers /health as JSON."""
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "server.py"), "w",
              encoding="utf-8") as handle:
        handle.write(
            "import json\n"
            "from http.server import BaseHTTPRequestHandler, HTTPServer\n"
            "import os\n"
            "\n"
            "VERSION = %r\n"
            "HEALTHY = %r\n"
            "\n"
            "\n"
            "class Handler(BaseHTTPRequestHandler):\n"
            "    def do_GET(self):\n"
            "        if self.path == '/health':\n"
            "            body = json.dumps({\n"
            "                'status': 'healthy' if HEALTHY else 'down',\n"
            "                'version': VERSION}).encode()\n"
            "            self.send_response(200)\n"
            "            self.send_header('Content-Type', 'application/json')\n"
            "            self.send_header('Content-Length', str(len(body)))\n"
            "            self.end_headers()\n"
            "            self.wfile.write(body)\n"
            "        else:\n"
            "            self.send_response(404)\n"
            "            self.end_headers()\n"
            "\n"
            "    def log_message(self, *args):\n"
            "        pass\n"
            "\n"
            "\n"
            "HTTPServer(('127.0.0.1', int(os.environ['PORT'])),\n"
            "           Handler).serve_forever()\n"
            % (version, healthy))


def self_test():
    """Deploy a good version, deploy a bad one (auto-rollback), roll
    back by hand, and prove each step with the health check."""
    failures = []

    def check(label, condition, detail=""):
        print("self-test %s: %s %s" % (
            "PASS" if condition else "FAIL", label, detail))
        if not condition:
            failures.append(label)

    with tempfile.TemporaryDirectory(prefix="devpeak-ship-") as tmp:
        port = free_port()
        good = os.path.join(tmp, "good")
        bad = os.path.join(tmp, "bad")
        write_app(good, "0.2.1", healthy=True)
        write_app(bad, "0.3.0", healthy=False)
        start = [sys.executable, "server.py"]

        class Args:
            pass

        args = Args()
        args.root = tmp
        args.port = port
        args.start = start
        args.source = good
        args.version = "0.2.1"
        args.force = False
        rc = cmd_deploy(args)
        check("deploy good version", rc == 0)
        ok, detail = health_check(port, "0.2.1")
        check("health names the good version", ok, detail)
        state = read_state(tmp)
        check("state records the good version",
              state.get("current") == "0.2.1")

        args.source = bad
        args.version = "0.3.0"
        rc = cmd_deploy(args)
        check("deploy bad version fails", rc == 1)
        ok, detail = health_check(port, "0.2.1")
        check("bad deploy rolled back to the good version", ok, detail)
        state = read_state(tmp)
        check("state still names the good version after auto-rollback",
              state.get("current") == "0.2.1")
        check("history records the failed deploy",
              any(h.get("version") == "0.3.0"
                  and h.get("result") == "failed"
                  for h in state.get("history", [])))

        # A good 0.3.0, then a manual rollback to 0.2.1. The version
        # number is reused, so the redeploy needs --force.
        write_app(bad, "0.3.0", healthy=True)
        args.force = True
        rc = cmd_deploy(args)
        check("deploy fixed version", rc == 0)
        ok, _detail = health_check(port, "0.3.0")
        check("health names the fixed version", ok)
        rc = cmd_rollback(args)
        check("manual rollback succeeds", rc == 0)
        ok, detail = health_check(port, "0.2.1")
        check("health names the good version after manual rollback",
              ok, detail)

        # No previous version: rollback refuses.
        state = read_state(tmp)
        state["previous"] = None
        write_state(tmp, state)
        rc = cmd_rollback(args)
        check("rollback with no previous version refuses", rc == 1)

        stop_pid(read_state(tmp).get("pid"))

    if failures:
        print("self-test: FAILED — %s" % ", ".join(failures))
        return 1
    print("self-test: all passed")
    return 0


def main(argv=None):
    import argparse

    parser = argparse.ArgumentParser(
        description="Peak Ship — deploy, verify, and roll back one "
                    "version of a small service.")
    parser.add_argument("--root", default=".",
                        help="project directory (default: current)")
    sub = parser.add_subparsers(dest="command", required=True)

    deploy = sub.add_parser("deploy", help="deploy one version")
    deploy.add_argument("--version", required=True)
    deploy.add_argument("--source", required=True,
                        help="directory holding the version to deploy")
    deploy.add_argument("--port", type=int, required=True)
    deploy.add_argument("--start", nargs="+",
                        default=["node", "server.js"],
                        help="command that starts the service "
                             "(default: node server.js)")
    deploy.add_argument("--force", action="store_true",
                        help="replace an already-deployed version")

    rollback = sub.add_parser("rollback", help="roll back one version")
    rollback.add_argument("--port", type=int, required=True)
    rollback.add_argument("--start", nargs="+",
                          default=["node", "server.js"])

    health = sub.add_parser("health", help="check the health endpoint")
    health.add_argument("--port", type=int, required=True)
    health.add_argument("--expect-version", default=None)

    sub.add_parser("self-test", help="prove the tool on a temp project")

    args = parser.parse_args(argv)
    if args.command == "deploy":
        return cmd_deploy(args)
    if args.command == "rollback":
        return cmd_rollback(args)
    if args.command == "health":
        return cmd_health(args)
    return self_test()


if __name__ == "__main__":
    sys.exit(main())
