#!/usr/bin/env bash
# install.sh — copy ai-os dotclaude files into ~/.claude/
# Run this once after cloning: bash install.sh
# Run again after pulling upstream changes to refresh ~/.claude/

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOTCLAUDE="$REPO_DIR/dotclaude"
TARGET="$HOME/.claude"

echo "AI OS — Installing dotclaude files"
echo "  Source: $DOTCLAUDE"
echo "  Target: $TARGET"
echo ""

mkdir -p "$TARGET/agents" "$TARGET/skills"

cp -r "$DOTCLAUDE/agents/." "$TARGET/agents/"
echo "  [ok] agents/ ($(ls "$DOTCLAUDE/agents" | wc -l | tr -d ' ') files)"

for item in "$DOTCLAUDE/skills/"*; do
  cp -r "$item" "$TARGET/skills/"
  echo "  [ok] skills/$(basename "$item")"
done

echo ""
echo "Done. $TARGET/agents/ and $TARGET/skills/ are now current."
echo ""
echo "Note: gstack skills are NOT managed by this repo."
echo "      Install them separately: see SKILLS.lock [managed] section."
