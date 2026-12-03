#!/usr/bin/env bash
# DevPeak installer — one command installs a harness view into a project.
#
#   ./install.sh --harness <id> --project <dir>
#   ./install.sh --list
#   ./install.sh --help
#
# With no flags it asks: which harness, which project folder.
# Easiest form (no clone needed — same file, downloaded first):
#   curl -fsSL https://raw.githubusercontent.com/iamShimanto/devpeak/main/install.sh \
#     -o /tmp/devpeak-install.sh
#   bash /tmp/devpeak-install.sh --harness pi --project ~/my-project
#
# What it does: copies the harness view (skills, agents, commands, rules,
# settings, AGENTS.md) from this repo into the project, installs the
# secret-scan pre-commit hook where the harness has no tool-call hook,
# and verifies the installed roster against core/ before reporting done.
# What it never does: download anything, commit, push, or touch any
# file outside the project (except Zed's global skills dir, see below).
#
# Per-harness copy sets are the same as scripts/fresh_install_test.py
# (HARNESSES) — the test suite proves the installer against that table,
# so a drift between the two fails loudly instead of silently.
#
# Exit codes: 0 installed (or --list/--help), 1 verification failed,
# 2 bad usage (unknown harness, missing project in non-interactive use).

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOOK_SHIM="$REPO_ROOT/core/hooks/studio-check.py"
HOOK_PACKAGE="$REPO_ROOT/core/hooks/studio_check"

HARNESS=""
PROJECT=""
NO_HOOK=0
NO_GLOBAL=0

# id|Display name — the full list, in README table order.
HARNESS_LIST="claude|Claude Code
codex|Codex
antigravity|Google Antigravity
gemini|Gemini CLI
qoder|Qoder CLI
kimi|Kimi Code CLI
zed|Zed
vscode|VS Code / Copilot
qwen|Qwen Code CLI
trae|Trae
kiro|Kiro
codebuddy|CodeBuddy
grok|Grok
openclaw|OpenClaw
pi|Pi
adal|Adal
hermes|Hermes
kilocode|Kilo Code
cursor-opencode|Cursor / OpenCode"

usage() {
    cat <<'EOF'
Usage: install.sh [--harness <id>] [--project <dir>] [--list] [--help]
       [--no-hook] [--no-global]

  --harness <id>   which harness to install (see --list)
  --project <dir>  project folder to install into (created if missing)
  --list           list every harness id and exit
  --no-hook        skip the git pre-commit hook install
  --no-global      skip Zed's global skills copy (~/.agents/skills)

With no flags the installer asks which harness and which project.
It only copies files. It never downloads, commits or pushes.
EOF
}

list_harnesses() {
    printf '%s\n' "$HARNESS_LIST" | while IFS='|' read -r id name; do
        printf '  %-16s %s\n' "$id" "$name"
    done
}

# Canonical id for an id or a common alias; empty when unknown.
canonical_id() {
    case "$1" in
        claude-code) echo "claude" ;;
        gemini-cli) echo "gemini" ;;
        kimi-code) echo "kimi" ;;
        qwen-code) echo "qwen" ;;
        qoder-cli) echo "qoder" ;;
        kilo-code) echo "kilocode" ;;
        vs-code) echo "vscode" ;;
        *) if printf '%s\n' "$HARNESS_LIST" | cut -d'|' -f1 | grep -qx "$1"; then
               echo "$1"
           fi ;;
    esac
}

display_name() {
    printf '%s\n' "$HARNESS_LIST" | awk -F'|' -v id="$1" '$1 == id { print $2 }'
}

# Sets COPIES (array of "src|dest", repo-root-relative -> project-relative)
# and HOOK (none|precommit) for the harness. Dest paths are fixed
# literals from the HARNESSES table — never user input.
set_copies() {
    HOOK="none"
    case "$1" in
        claude)
            COPIES=( ".claude|.claude" "AGENTS.md|AGENTS.md" "CLAUDE.md|CLAUDE.md" ) ;;
        codex)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" ".codex-plugin|.codex-plugin" )
            HOOK="precommit" ;;
        antigravity)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" ) ;;
        gemini)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" "GEMINI.md|GEMINI.md" ".gemini|.gemini" ) ;;
        qoder)
            COPIES=( ".qoder|.qoder" "AGENTS.md|AGENTS.md" ) ;;
        kimi)
            COPIES=( ".kimi-code|.kimi-code" "AGENTS.md|AGENTS.md"
                     "adapters/kimi/hooks-config.toml.tmpl|hooks-config.toml.tmpl" ) ;;
        zed)
            COPIES=( ".zed|.zed" "AGENTS.md|AGENTS.md"
                     "adapters/zed/settings.json.tmpl|settings.json.tmpl" )
            HOOK="precommit" ;;
        vscode)
            COPIES=( ".github|.github" "AGENTS.md|AGENTS.md" ) ;;
        qwen)
            COPIES=( ".qwen|.qwen" "AGENTS.md|AGENTS.md" ) ;;
        trae)
            COPIES=( ".trae|.trae" "AGENTS.md|AGENTS.md" )
            HOOK="precommit" ;;
        kiro)
            COPIES=( ".kiro|.kiro" "AGENTS.md|AGENTS.md" ) ;;
        codebuddy)
            COPIES=( ".codebuddy|.codebuddy" "AGENTS.md|AGENTS.md" ) ;;
        grok)
            COPIES=( ".grok|.grok" "AGENTS.md|AGENTS.md" ) ;;
        openclaw)
            COPIES=( "skills|skills" "AGENTS.md|AGENTS.md" )
            HOOK="precommit" ;;
        pi)
            COPIES=( ".pi|.pi" "AGENTS.md|AGENTS.md" ) ;;
        adal)
            COPIES=( ".adal|.adal" "AGENTS.md|AGENTS.md"
                     "adapters/adal/hooks-settings.json.tmpl|hooks-settings.json.tmpl" ) ;;
        hermes)
            COPIES=( ".hermes|.hermes" "AGENTS.md|AGENTS.md"
                     "adapters/hermes/hooks-config.yaml.tmpl|hooks-config.yaml.tmpl" ) ;;
        kilocode)
            COPIES=( ".kilo|.kilo" "AGENTS.md|AGENTS.md" )
            HOOK="precommit" ;;
        cursor-opencode)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" ) ;;
        *) echo "install.sh: unknown harness '$1'" >&2; exit 2 ;;
    esac
}

# Copy one view entry. A directory dest is replaced wholesale first, so
# a re-install never leaves stale generated files behind. The dest is
# a fixed literal from the table above — never user input — and must
# stay inside the project.
copy_one() {
    local src="$REPO_ROOT/$1" dest="$PROJECT/$2"
    case "$2" in
        /*|*..*) echo "install.sh: refusing unsafe dest '$2'" >&2; exit 2 ;;
    esac
    if [ ! -e "$src" ]; then
        echo "install.sh: view source missing in this repo: $1" >&2; exit 1
    fi
    mkdir -p "$(dirname "$dest")"
    if [ -d "$src" ]; then
        rm -rf "$dest"
        cp -r "$src" "$dest"
    else
        cp "$src" "$dest"
    fi
    echo "  copied $1 -> $2"
}

install_precommit_hook() {
    if [ "$NO_HOOK" -eq 1 ]; then
        echo "  pre-commit hook skipped (--no-hook)"
        return 0
    fi
    if [ ! -d "$PROJECT/.git" ]; then
        echo "  NOTE: no .git in $PROJECT — pre-commit hook NOT installed."
        echo "  After 'git init', run this to install it:"
        echo "    cp $HOOK_SHIM $PROJECT/.git/hooks/pre-commit"
        echo "    cp -r $HOOK_PACKAGE $PROJECT/.git/hooks/studio_check"
        echo "    chmod +x $PROJECT/.git/hooks/pre-commit"
        return 0
    fi
    mkdir -p "$PROJECT/.git/hooks"
    cp "$HOOK_SHIM" "$PROJECT/.git/hooks/pre-commit"
    chmod 755 "$PROJECT/.git/hooks/pre-commit"
    rm -rf "$PROJECT/.git/hooks/studio_check"
    cp -r "$HOOK_PACKAGE" "$PROJECT/.git/hooks/studio_check"
    echo "  pre-commit hook installed (.git/hooks/pre-commit + studio_check/)"
}

# Zed loads skills only from ~/.agents/skills — copy the .zed skills
# there too, and say so plainly (this is the one write outside the
# project). Skip with --no-global.
install_zed_global_skills() {
    if [ "$NO_GLOBAL" -eq 1 ]; then
        echo "  global skills copy skipped (--no-global)"
        return 0
    fi
    mkdir -p "$HOME/.agents/skills"
    cp -r "$REPO_ROOT/.zed/skills/"* "$HOME/.agents/skills/"
    echo "  Zed skills also copied to ~/.agents/skills/ (Zed reads skills only from there)"
}

# Count files under a dir; 0 when the dir is absent.
count_in() {
    if [ -d "$1" ]; then find "$1" -type f -name "$2" | wc -l; else echo 0; fi
}

# Verify the installed roster against core/ (counts read live, never
# hardcoded) and fail loudly on a mismatch. INDEX.md files are roster
# indexes, not agents/commands — excluded on both sides.
verify_install() {
    local view_root="$1"
    local want_skills want_agents want_commands
    want_skills=$(count_in "$REPO_ROOT/core/skills" "SKILL.md")
    want_agents=$(find "$REPO_ROOT/core/agents" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    want_commands=$(find "$REPO_ROOT/core/commands" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    local got_skills got_agents got_commands
    got_skills=$(count_in "$PROJECT/$view_root" "SKILL.md")
    got_agents=0; got_commands=0
    if [ -d "$PROJECT/$view_root/agents" ]; then
        got_agents=$(find "$PROJECT/$view_root/agents" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    fi
    if [ -d "$PROJECT/$view_root/commands" ]; then
        got_commands=$(find "$PROJECT/$view_root/commands" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    elif [ -d "$PROJECT/$view_root/prompts" ]; then
        got_commands=$(find "$PROJECT/$view_root/prompts" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    fi
    echo "  verify: skills $got_skills/$want_skills, agents $got_agents/$want_agents, commands $got_commands/$want_commands"
    if [ "$got_skills" -ne "$want_skills" ]; then
        echo "install.sh: skills count mismatch ($got_skills, core/ has $want_skills)" >&2
        return 1
    fi
    if [ "$got_agents" -ne 0 ] && [ "$got_agents" -ne "$want_agents" ]; then
        echo "install.sh: agents count mismatch ($got_agents, core/ has $want_agents)" >&2
        return 1
    fi
    if [ "$got_commands" -ne 0 ] && [ "$got_commands" -ne "$want_commands" ]; then
        echo "install.sh: commands count mismatch ($got_commands, core/ has $want_commands)" >&2
        return 1
    fi
    return 0
}

while [ $# -gt 0 ]; do
    case "$1" in
        --harness)
            [ $# -ge 2 ] || { echo "install.sh: --harness needs a value" >&2; exit 2; }
            HARNESS="$2"; shift 2 ;;
        --harness=*) HARNESS="${1#--harness=}" ; shift ;;
        --project)
            [ $# -ge 2 ] || { echo "install.sh: --project needs a value" >&2; exit 2; }
            PROJECT="$2"; shift 2 ;;
        --project=*) PROJECT="${1#--project=}" ; shift ;;
        --list) list_harnesses; exit 0 ;;
        --help|-h) usage; exit 0 ;;
        --no-hook) NO_HOOK=1; shift ;;
        --no-global) NO_GLOBAL=1; shift ;;
        *) echo "install.sh: unknown option '$1'" >&2; usage >&2; exit 2 ;;
    esac
done

if [ -z "$HARNESS" ]; then
    if [ ! -t 0 ]; then
        echo "install.sh: no --harness given and stdin is not a terminal" >&2
        usage >&2; exit 2
    fi
    echo "Pick a harness:"
    list_harnesses
    printf 'Harness id: '
    read -r HARNESS || exit 2
fi
HARNESS="$(canonical_id "$HARNESS")"
if [ -z "$HARNESS" ]; then
    echo "install.sh: unknown harness. Valid ids:" >&2
    list_harnesses >&2
    exit 2
fi

if [ -z "$PROJECT" ]; then
    if [ ! -t 0 ]; then
        echo "install.sh: no --project given and stdin is not a terminal" >&2
        usage >&2; exit 2
    fi
    printf 'Project folder: '
    read -r PROJECT || exit 2
    [ -n "$PROJECT" ] || { echo "install.sh: no project folder given" >&2; exit 2; }
fi
case "$PROJECT" in
    /*) : ;;
    *) PROJECT="$PWD/$PROJECT" ;;
esac
mkdir -p "$PROJECT"

set_copies "$HARNESS"
NAME="$(display_name "$HARNESS")"
echo "Installing DevPeak ($NAME) into $PROJECT"

for entry in "${COPIES[@]}"; do
    copy_one "${entry%%|*}" "${entry##*|}"
done

VIEW_ROOT="${COPIES[0]##*|}"
if [ "$HOOK" = "precommit" ]; then
    install_precommit_hook
fi
if [ "$HARNESS" = "zed" ]; then
    install_zed_global_skills
fi
if [ "$HARNESS" = "openclaw" ]; then
    echo "  NOTE: OpenClaw reads skills from the project itself — make this"
    echo "  project the agent's workspace:"
    echo "    openclaw agents add main --workspace $PROJECT"
fi

if ! verify_install "$VIEW_ROOT"; then
    echo "install.sh: verification failed — the installed view does not match core/" >&2
    exit 1
fi
echo "Done — $NAME is ready in $PROJECT. Open the project in your harness and run /start."
