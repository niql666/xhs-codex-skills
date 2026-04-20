#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  scripts/install.sh codex
  scripts/install.sh claude
  scripts/install.sh opencli
  scripts/install.sh openclaw
  scripts/install.sh openclaw-project /path/to/project
  scripts/install.sh generic /path/to/skills

Copies skills/xhs-* into the selected agent skills directory.
EOF
}

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
platform="${1:-}"

if [[ -z "$platform" || "$platform" == "-h" || "$platform" == "--help" ]]; then
  usage
  exit 0
fi

case "$platform" in
  codex)
    dest="${CODEX_HOME:-$HOME/.codex}/skills"
    ;;
  claude)
    dest="$HOME/.claude/skills"
    ;;
  opencli)
    dest="$HOME/.opencli/skills"
    ;;
  openclaw)
    dest="$HOME/.openclaw/skills"
    ;;
  openclaw-project)
    project_dir="${2:-}"
    if [[ -z "$project_dir" ]]; then
      echo "error: openclaw-project requires /path/to/project" >&2
      exit 2
    fi
    dest="$project_dir/skills"
    ;;
  generic)
    dest="${2:-}"
    if [[ -z "$dest" ]]; then
      echo "error: generic requires /path/to/skills" >&2
      exit 2
    fi
    ;;
  *)
    echo "error: unknown platform '$platform'" >&2
    usage >&2
    exit 2
    ;;
esac

mkdir -p "$dest"

for skill_dir in "$repo_root"/skills/xhs-*; do
  [[ -d "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  rm -rf "$dest/$skill_name"
  cp -R "$skill_dir" "$dest/$skill_name"
done

echo "Installed XHS skills to $dest"
