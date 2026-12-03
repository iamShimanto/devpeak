#!/usr/bin/env bash
# DevPeak installer — one command installs a harness view into a project,
# or globally for every project (--global).
#
#   ./install.sh --harness <id> --project <dir>
#   ./install.sh --global --harness <id>
#   ./install.sh --list
#   ./install.sh --help
#
# With no flags it asks: which harness, which project folder.
# Easiest form (no clone needed — same file, downloaded first):
#   curl -fsSL https://raw.githubusercontent.com/iamShimanto/devpeak/main/install.sh \
#     -o /tmp/devpeak-install.sh
#   bash /tmp/devpeak-install.sh --harness pi --project ~/my-project
#
# What it does (per-project): copies the harness view (skills, agents,
# commands, rules, settings, AGENTS.md) from this repo into the project,
# installs the secret-scan pre-commit hook where the harness has no
# tool-call hook, copies the hook engine (core/hooks/ + the harness
# translator, where the wiring calls one) so the wired hook actually
# runs, and verifies the installed roster against core/ before
# reporting done.
# What --global does: installs the view into the harness's own global
# dir instead of a project, so it works in every project — but only
# for the harnesses whose global location is PROVED (Claude Code,
# Kilo Code, OpenClaw, Zed). Any other harness with --global exits 2
# and prints the per-project command; a half global install is never
# done silently.
# What it never does: download anything, commit, push, or touch any
# file outside the target (except Zed's global skills dir, and the
# global dirs --global names — both printed plainly).
#
# Per-harness copy sets are the same as scripts/fresh_install_test.py
# (HARNESSES) — the test suite proves the installer against that table,
# so a drift between the two fails loudly instead of silently.
#
# Exit codes: 0 installed (or --list/--help), 1 verification failed,
# 2 bad usage (unknown harness, --global with --project, --global for
# an unverified harness, missing project in non-interactive use).

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOOK_SHIM="$REPO_ROOT/core/hooks/studio-check.py"
HOOK_PACKAGE="$REPO_ROOT/core/hooks/studio_check"
GLOBAL_ENGINE_DIR="$HOME/.devpeak/hooks"

HARNESS=""
PROJECT=""
GLOBAL=0
NO_HOOK=0
NO_GLOBAL=0
MERGE=0
DEST_ROOT=""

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
Usage: install.sh [--harness <id>] [--project <dir>] [--global] [--list] [--help]
       [--no-hook] [--no-global]

  --harness <id>   which harness to install (see --list)
  --project <dir>  project folder to install into (created if missing)
  --global         install into the harness's global dir instead of a
                   project, so it works in every project — only for
                   Claude Code, Kilo Code, OpenClaw and Zed, whose
                   global locations are proved; any other harness
                   exits 2 with the per-project command
  --list           list every harness id and exit
  --no-hook        skip the git pre-commit hook install
  --no-global      skip Zed's global skills copy (~/.agents/skills)

With no flags the installer asks which harness and which project.
--global and --project cannot be combined. The installer only copies
files. It never downloads, commits or pushes.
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

# Sets COPIES (array of "src|dest", repo-root-relative -> project-relative),
# HOOK (none|precommit) and ENGINE (none|direct|translator:<file>|precommit)
# for the harness. Dest paths are fixed literals from the HARNESSES
# table — never user input. ENGINE says what the hook wiring actually
# calls: "direct" names core/hooks/studio-check.py straight from the
# settings file; "translator:<file>" names scripts/<file>, which
# resolves the engine as scripts/ -> repo root -> core/hooks/ — so
# both files must be copied into the project for the wired hook to
# run at all. "precommit" harnesses get the .git hook instead; "none"
# (Cursor/OpenCode) wires no hook file.
set_copies() {
    HOOK="none"
    ENGINE="none"
    case "$1" in
        claude)
            COPIES=( ".claude|.claude" "AGENTS.md|AGENTS.md" "CLAUDE.md|CLAUDE.md" )
            ENGINE="direct" ;;
        codex)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" ".codex-plugin|.codex-plugin" )
            HOOK="precommit"
            ENGINE="precommit" ;;
        antigravity)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" )
            ENGINE="direct" ;;
        gemini)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" "GEMINI.md|GEMINI.md" ".gemini|.gemini" )
            ENGINE="direct" ;;
        qoder)
            COPIES=( ".qoder|.qoder" "AGENTS.md|AGENTS.md" )
            ENGINE="direct" ;;
        kimi)
            COPIES=( ".kimi-code|.kimi-code" "AGENTS.md|AGENTS.md"
                     "adapters/kimi/hooks-config.toml.tmpl|hooks-config.toml.tmpl" )
            ENGINE="direct" ;;
        zed)
            COPIES=( ".zed|.zed" "AGENTS.md|AGENTS.md"
                     "adapters/zed/settings.json.tmpl|settings.json.tmpl" )
            HOOK="precommit"
            ENGINE="precommit" ;;
        vscode)
            COPIES=( ".github|.github" "AGENTS.md|AGENTS.md" )
            ENGINE="translator:vscode_hook_translate.py" ;;
        qwen)
            COPIES=( ".qwen|.qwen" "AGENTS.md|AGENTS.md" )
            ENGINE="direct" ;;
        trae)
            COPIES=( ".trae|.trae" "AGENTS.md|AGENTS.md" )
            HOOK="precommit"
            ENGINE="precommit" ;;
        kiro)
            COPIES=( ".kiro|.kiro" "AGENTS.md|AGENTS.md" )
            ENGINE="translator:kiro_hook_translate.py" ;;
        codebuddy)
            COPIES=( ".codebuddy|.codebuddy" "AGENTS.md|AGENTS.md" )
            ENGINE="translator:codebuddy_hook_translate.py" ;;
        grok)
            COPIES=( ".grok|.grok" "AGENTS.md|AGENTS.md" )
            ENGINE="translator:grok_hook_translate.py" ;;
        openclaw)
            COPIES=( "skills|skills" "AGENTS.md|AGENTS.md" )
            HOOK="precommit"
            ENGINE="precommit" ;;
        pi)
            COPIES=( ".pi|.pi" "AGENTS.md|AGENTS.md" )
            ENGINE="translator:pi_hook_translate.py" ;;
        adal)
            COPIES=( ".adal|.adal" "AGENTS.md|AGENTS.md"
                     "adapters/adal/hooks-settings.json.tmpl|hooks-settings.json.tmpl" )
            ENGINE="translator:adal_hook_translate.py" ;;
        hermes)
            COPIES=( ".hermes|.hermes" "AGENTS.md|AGENTS.md"
                     "adapters/hermes/hooks-config.yaml.tmpl|hooks-config.yaml.tmpl" )
            ENGINE="translator:hermes_hook_translate.py" ;;
        kilocode)
            COPIES=( ".kilo|.kilo" "AGENTS.md|AGENTS.md" )
            HOOK="precommit"
            ENGINE="precommit" ;;
        cursor-opencode)
            COPIES=( ".agents|.agents" "AGENTS.md|AGENTS.md" ) ;;
        *) echo "install.sh: unknown harness '$1'" >&2; exit 2 ;;
    esac
}

# Sets GLOBAL_COPIES (array of "src|dest", repo-root-relative ->
# $HOME-relative) for --global. Only the four harnesses whose global
# location is PROVED are listed here; anything else exits 2 in the
# caller. What each global install carries, and what stays per-project:
# - Claude Code: skills, agents and commands under ~/.claude/ + CLAUDE.md
#   (the constitution travels as CLAUDE.md; AGENTS.md stays
#   per-project). The hook engine goes to ~/.devpeak/hooks/ and the
#   hooks block is printed for the user's own ~/.claude/settings.json
#   — that file is never copied or rewritten, so their settings
#   survive.
# - Kilo Code: skills, agents, commands, rules (skills + agents +
#   commands proved live with kilo debug / a dispatched run; rules
#   live in the documented global ~/.kilo/rules/). The rules still
#   need wiring: the caller prints the instructions snippet for the
#   global ~/.config/kilo/kilo.jsonc — the installer never edits a
#   config file. kilo.jsonc and the pre-commit hook stay per-project.
# - OpenClaw: skills only (a documented skill root). AGENTS.md and the
#   workspace stay per-project; the pre-commit hook stays per-project.
# - Zed: skills only (Zed reads skills only from ~/.agents/skills/).
#   Settings and AGENTS.md stay per-project.
set_global_copies() {
    case "$1" in
        claude)
            GLOBAL_COPIES=( ".claude/skills|.claude/skills"
                            ".claude/agents|.claude/agents"
                            ".claude/commands|.claude/commands"
                            "CLAUDE.md|.claude/CLAUDE.md" ) ;;
        kilocode)
            GLOBAL_COPIES=( ".kilo/skills|.kilo/skills"
                            ".kilo/agents|.kilo/agents"
                            ".kilo/commands|.kilo/commands"
                            ".kilo/rules|.kilo/rules" ) ;;
        openclaw)
            GLOBAL_COPIES=( "skills|.openclaw/skills" ) ;;
        zed)
            GLOBAL_COPIES=( ".zed/skills|.agents/skills" ) ;;
        *) echo "install.sh: --global is not verified for $(display_name "$1" || echo "$1")." >&2
           echo "Install per-project instead:" >&2
           echo "  ./install.sh --harness $1 --project <dir>" >&2
           exit 2 ;;
    esac
}

# Copy one view entry into $DEST_ROOT ($PROJECT per-project, $HOME for
# --global). Per-project a directory dest is replaced wholesale first,
# so a re-install never leaves stale generated files behind. Globally
# the copy MERGES instead (MERGE=1): the global dirs are the user's
# own — wiping ~/.claude/ or ~/.kilo/skills/ would delete their own
# skills and settings. Same-named DevPeak files are overwritten; the
# user's other files are left alone. The dest is a fixed literal from
# the table above — never user input — and must stay inside the dest
# root.
copy_one() {
    local src="$REPO_ROOT/$1" dest="$DEST_ROOT/$2"
    case "$2" in
        /*|*..*) echo "install.sh: refusing unsafe dest '$2'" >&2; exit 2 ;;
    esac
    if [ ! -e "$src" ]; then
        echo "install.sh: view source missing in this repo: $1" >&2; exit 1
    fi
    mkdir -p "$(dirname "$dest")"
    if [ -d "$src" ]; then
        if [ "$MERGE" -eq 0 ]; then
            rm -rf "$dest"
        fi
        # Copy the CONTENTS (src/.), never the dir itself: `cp -r src dest`
        # nests as dest/<basename> when dest already exists — which is
        # exactly the global-merge case, and every re-install.
        mkdir -p "$dest"
        cp -r "$src"/. "$dest"
    else
        cp "$src" "$dest"
    fi
    echo "  copied $1 -> $2"
}

# Per-project hook engine: copy the files the wired hook actually
# calls into the project, so the hook runs instead of failing on a
# missing file. "direct" harnesses call core/hooks/studio-check.py
# straight from their settings; "translator:*" harnesses call a
# scripts/<file> translator, which resolves the engine as scripts/
# -> repo root -> core/hooks/ — so both land in the project, in the
# same relative layout as the repo. Pre-commit harnesses already got
# the .git hook; "none" wires no hook file.
install_hook_engine() {
    case "$ENGINE" in
        direct|translator:*)
            mkdir -p "$PROJECT/core/hooks"
            cp "$HOOK_SHIM" "$PROJECT/core/hooks/studio-check.py"
            rm -rf "$PROJECT/core/hooks/studio_check"
            cp -r "$HOOK_PACKAGE" "$PROJECT/core/hooks/studio_check"
            echo "  hook engine installed (core/hooks/studio-check.py + studio_check/)"
            ;;
    esac
    case "$ENGINE" in
        translator:*)
            local translator="${ENGINE#translator:}"
            mkdir -p "$PROJECT/scripts"
            cp "$REPO_ROOT/scripts/$translator" "$PROJECT/scripts/$translator"
            echo "  hook translator installed (scripts/$translator)"
            ;;
    esac
}

# Global hook engine (Claude Code only): the engine lives once at
# ~/.devpeak/hooks/ — our own dir, safe to replace wholesale. The
# installed ~/.claude/settings.json is NOT copied or rewritten: it is
# the user's own settings file, and overwriting it would delete their
# MCP servers and preferences. Instead the hooks block is printed for
# the user to merge into their settings by hand (see
# print_claude_settings_snippet below).
install_global_engine() {
    mkdir -p "$GLOBAL_ENGINE_DIR"
    cp "$HOOK_SHIM" "$GLOBAL_ENGINE_DIR/studio-check.py"
    rm -rf "$GLOBAL_ENGINE_DIR/studio_check"
    cp -r "$HOOK_PACKAGE" "$GLOBAL_ENGINE_DIR/studio_check"
    echo "  hook engine installed ($GLOBAL_ENGINE_DIR/)"
    echo "  NOTE: Claude Code hook — merge this block into the \"hooks\""
    echo "  section of your ~/.claude/settings.json (keep your other"
    echo "  settings; create the file if it has none):"
    sed "s|python3 core/hooks/studio-check.py|python3 $GLOBAL_ENGINE_DIR/studio-check.py|" \
        "$REPO_ROOT/.claude/settings.json" | sed -n '3,$p' | sed '$d'
}

# Kilo Code global rules still need wiring: print the instructions
# block for the global ~/.config/kilo/kilo.jsonc, with the project's
# relative rule paths mapped to absolute ~/.kilo/rules/ paths. The
# installer never edits a config file — paste this in by hand.
print_kilo_global_snippet() {
    echo "  NOTE: Kilo rules need one manual step — add this block to"
    echo "  ~/.config/kilo/kilo.jsonc (create the file if it has none):"
    echo '  "instructions": ['
    grep -o '"\.kilo/rules/[^"]*"' "$REPO_ROOT/.kilo/kilo.jsonc" \
        | sed "s|\.kilo/rules/|$HOME/.kilo/rules/|; s|^|    |; s|$|,|" \
        | sed '$ s/,$//'
    echo '  ],'
}

print_global_notes() {
    case "$HARNESS" in
        claude)
            echo "  NOTE: AGENTS.md stays per-project — the constitution"
            echo "  travels globally as ~/.claude/CLAUDE.md."
            ;;
        kilocode)
            print_kilo_global_snippet
            echo "  NOTE: kilo.jsonc and the pre-commit hook stay"
            echo "  per-project."
            ;;
        openclaw)
            echo "  NOTE: AGENTS.md and the workspace stay per-project:"
            echo "    openclaw agents add main --workspace <your-project>"
            echo "  The pre-commit hook stays per-project too."
            ;;
        zed)
            echo "  NOTE: Zed settings and AGENTS.md stay per-project."
            ;;
    esac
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

# Count core roster members missing from an installed dir: every
# skill dir (by name, with its SKILL.md), every agent file and every
# command file in core/ must be present. Membership, not exact count
# — a global install MERGES into the user's own dirs, so their own
# skills legitimately sit next to DevPeak's. A core member <stem>.md
# counts as present under any of the repo's own renames: <stem>.md,
# <stem>.agent.md (VS Code agents), <stem>.prompt.md (VS Code
# prompts) or <stem>.toml (Gemini commands).
missing_members() {
    local core_dir="$1" installed_dir="$2" pattern="$3" missing=0
    if [ ! -d "$installed_dir" ]; then echo 999999; return 0; fi
    local name stem
    if [ "$pattern" = "SKILL.md" ]; then
        for dir in "$core_dir"/*/; do
            name="$(basename "$dir")"
            [ -f "$installed_dir/$name/SKILL.md" ] || missing=$((missing + 1))
        done
    else
        for file in "$core_dir"/*.md; do
            name="$(basename "$file")"
            [ "$name" = "INDEX.md" ] && continue
            stem="${name%.md}"
            if [ ! -f "$installed_dir/$name" ] \
                && [ ! -f "$installed_dir/$stem.agent.md" ] \
                && [ ! -f "$installed_dir/$stem.prompt.md" ] \
                && [ ! -f "$installed_dir/$stem.toml" ]; then
                missing=$((missing + 1))
            fi
        done
    fi
    echo "$missing"
}

# Verify the installed roster against core/ (counts read live, never
# hardcoded) and fail loudly on a mismatch. INDEX.md files are roster
# indexes, not agents/commands — excluded on both sides.
# Usage: verify_install <base> <skills_dir> — base is $PROJECT
# per-project, $HOME for --global; skills_dir is the installed skills
# dir relative to base (e.g. .claude/skills, or skills for OpenClaw).
# Agents and commands are looked up next to it, under its parent dir.
# The check is membership: every core member present. Per-project
# (MERGE=0) it ALSO requires exact counts, since the view dirs were
# replaced wholesale and no extras may exist.
verify_install() {
    local base="$1" skills_dir="$2"
    local parent_dir
    parent_dir="$(dirname "$skills_dir")"
    local want_skills want_agents want_commands
    want_skills=$(count_in "$REPO_ROOT/core/skills" "SKILL.md")
    want_agents=$(find "$REPO_ROOT/core/agents" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    want_commands=$(find "$REPO_ROOT/core/commands" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    local got_skills got_agents got_commands
    got_skills=$(count_in "$base/$skills_dir" "SKILL.md")
    got_agents=0; got_commands=0
    if [ -d "$base/$parent_dir/agents" ]; then
        got_agents=$(find "$base/$parent_dir/agents" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    fi
    if [ -d "$base/$parent_dir/commands" ]; then
        got_commands=$(find "$base/$parent_dir/commands" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    elif [ -d "$base/$parent_dir/prompts" ]; then
        got_commands=$(find "$base/$parent_dir/prompts" -type f -name "*.md" ! -name "INDEX.md" | wc -l)
    fi
    echo "  verify: skills $got_skills/$want_skills, agents $got_agents/$want_agents, commands $got_commands/$want_commands"
    local missing
    missing=$(missing_members "$REPO_ROOT/core/skills" "$base/$skills_dir" "SKILL.md")
    if [ "$missing" -ne 0 ]; then
        echo "install.sh: $missing core skills missing from $skills_dir" >&2
        return 1
    fi
    if [ -d "$base/$parent_dir/agents" ]; then
        missing=$(missing_members "$REPO_ROOT/core/agents" "$base/$parent_dir/agents" "*.md")
        if [ "$missing" -ne 0 ]; then
            echo "install.sh: $missing core agents missing" >&2
            return 1
        fi
    fi
    local commands_dir=""
    if [ -d "$base/$parent_dir/commands" ]; then
        commands_dir="$base/$parent_dir/commands"
    elif [ -d "$base/$parent_dir/prompts" ]; then
        commands_dir="$base/$parent_dir/prompts"
    fi
    if [ -n "$commands_dir" ]; then
        missing=$(missing_members "$REPO_ROOT/core/commands" "$commands_dir" "*.md")
        if [ "$missing" -ne 0 ]; then
            echo "install.sh: $missing core commands missing" >&2
            return 1
        fi
    fi
    if [ "$MERGE" -eq 0 ]; then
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
        --global) GLOBAL=1; shift ;;
        --list) list_harnesses; exit 0 ;;
        --help|-h) usage; exit 0 ;;
        --no-hook) NO_HOOK=1; shift ;;
        --no-global) NO_GLOBAL=1; shift ;;
        *) echo "install.sh: unknown option '$1'" >&2; usage >&2; exit 2 ;;
    esac
done

if [ "$GLOBAL" -eq 1 ] && [ -n "$PROJECT" ]; then
    echo "install.sh: --global and --project cannot be combined" >&2
    echo "Use one: --global for every project, --project for one project." >&2
    exit 2
fi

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

if [ "$GLOBAL" -eq 1 ]; then
    set_global_copies "$HARNESS"
    NAME="$(display_name "$HARNESS")"
    echo "Installing DevPeak ($NAME) globally into \$HOME — every project"
    DEST_ROOT="$HOME"
    MERGE=1
    for entry in "${GLOBAL_COPIES[@]}"; do
        copy_one "${entry%%|*}" "${entry##*|}"
    done
    SKILLS_DIR="${GLOBAL_COPIES[0]##*|}"
    if [ "$HARNESS" = "claude" ]; then
        install_global_engine
    fi
    echo "  NOTE: the pre-commit hook is per-project — install it in"
    echo "  each project you commit in, or run a per-project install."
    print_global_notes
    if ! verify_install "$HOME" "$SKILLS_DIR"; then
        echo "install.sh: verification failed — the installed view does not match core/" >&2
        exit 1
    fi
    echo "Done — $NAME is ready globally. Open any project in your harness and run /start."
    exit 0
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
DEST_ROOT="$PROJECT"

for entry in "${COPIES[@]}"; do
    copy_one "${entry%%|*}" "${entry##*|}"
done

VIEW_ROOT="${COPIES[0]##*|}"
case "$VIEW_ROOT" in
    skills) SKILLS_DIR="skills" ;;
    *) SKILLS_DIR="$VIEW_ROOT/skills" ;;
esac
if [ "$HOOK" = "precommit" ]; then
    install_precommit_hook
fi
install_hook_engine
if [ "$HARNESS" = "zed" ]; then
    install_zed_global_skills
fi
if [ "$HARNESS" = "openclaw" ]; then
    echo "  NOTE: OpenClaw reads skills from the project itself — make this"
    echo "  project the agent's workspace:"
    echo "    openclaw agents add main --workspace $PROJECT"
fi

if ! verify_install "$PROJECT" "$SKILLS_DIR"; then
    echo "install.sh: verification failed — the installed view does not match core/" >&2
    exit 1
fi
echo "Done — $NAME is ready in $PROJECT. Open the project in your harness and run /start."
