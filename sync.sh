#!/usr/bin/env bash
# sync.sh — pull ~/.claude/ changes back into the repo
# Claude modifies agent files during sessions. Run this before committing
# to capture those edits (or let the pre-commit hook do it automatically).
#
# Usage: bash sync.sh [--dry-run]

set -euo pipefail

DRY_RUN=false
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=true
  echo "[dry-run mode — no files will be written]"
  echo ""
fi

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOTCLAUDE="$REPO_DIR/dotclaude"
SOURCE="$HOME/.claude"

echo "AI OS — Syncing ~/.claude/ -> dotclaude/"
echo ""

sync_item() {
  local src="$1" dst="$2" label="$3"
  if [[ -e "$src" ]]; then
    if $DRY_RUN; then
      echo "  [dry] $label"
    else
      cp -r "$src" "$dst"
      echo "  [ok]  $label"
    fi
  else
    echo "  [skip] $label (not found in ~/.claude/)"
  fi
}

# Sync agents — all files Claude may have edited
mkdir -p "$DOTCLAUDE/agents"
sync_item "$SOURCE/agents/." "$DOTCLAUDE/agents/" "agents/ (all .md files)"

# Sync vendored skills only — gstack is npm-managed, never synced
for item in "$DOTCLAUDE/skills/"*; do
  name="$(basename "$item")"
  sync_item "$SOURCE/skills/$name" "$DOTCLAUDE/skills/" "skills/$name"
done

# Sync custom commands (personal slash-commands written as skills)
mkdir -p "$DOTCLAUDE/commands"
if [[ -d "$SOURCE/commands" ]]; then
  if $DRY_RUN; then
    echo "  [dry] commands/ (all .md files)"
  else
    cp "$SOURCE/commands/"*.md "$DOTCLAUDE/commands/" 2>/dev/null && \
      echo "  [ok]  commands/ (all .md files)" || \
      echo "  [skip] commands/ (no .md files found)"
  fi
fi

echo ""
if $DRY_RUN; then
  echo "Dry run complete. Re-run without --dry-run to apply."
else
  echo "Sync complete. Review before committing:"
  echo "  git -C '$REPO_DIR' diff dotclaude/"
fi
