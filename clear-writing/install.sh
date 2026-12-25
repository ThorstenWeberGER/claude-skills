#!/usr/bin/env bash
# Link the six ground rules (CLAUDE.md in the repo root) into ~/.claude so a
# git pull updates every machine. The skill itself installs as a plugin:
# /plugin install clear-writing@claude-skills
#
#   ./install.sh            link CLAUDE.md (refuses to clobber)
#   ./install.sh --force    replace an existing CLAUDE.md, backing it up first
#   ./install.sh --status   show what is linked and whether it is current
#   ./install.sh --uninstall remove the link this script made
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
OLD_SKILL="$CLAUDE_DIR/skills/clear-writing"
RULES_SRC="$REPO/CLAUDE.md"
RULES_DST="$CLAUDE_DIR/CLAUDE.md"
MODE="${1:-install}"

say() { printf '  %s\n' "$*"; }

status() {
  echo "repo:        $REPO"
  echo "claude dir:  $CLAUDE_DIR"
  echo
  if [ -L "$RULES_DST" ]; then
    say "CLAUDE.md  linked -> $(readlink "$RULES_DST")"
  elif [ -e "$RULES_DST" ]; then
    say "CLAUDE.md  EXISTS as a real file, not linked. Use --force to replace it"
  else
    say "CLAUDE.md  not installed"
  fi
  if [ -L "$OLD_SKILL" ]; then
    say "old skill  STILL linked -> $(readlink "$OLD_SKILL"). Run ./install.sh to remove it"
  fi
  echo
  if [ -d "$REPO/.git" ]; then
    local behind
    behind=$(git -C "$REPO" rev-list --count HEAD..@{u} 2>/dev/null || echo "?")
    if [ "$behind" = "0" ]; then say "git        up to date with upstream"
    elif [ "$behind" = "?" ]; then say "git        no upstream configured"
    else say "git        $behind commit(s) behind upstream. Run: git -C $REPO pull"
    fi
  fi
}

case "$MODE" in
  --status) status; exit 0 ;;
  --uninstall)
    [ -L "$RULES_DST" ] && rm "$RULES_DST" && say "removed CLAUDE.md link"
    say "done. Any real files left in place were not touched."
    exit 0 ;;
esac

[ -f "$RULES_SRC" ] || { echo "error: $RULES_SRC not found. Run this from a clone of claude-skills." >&2; exit 1; }
mkdir -p "$CLAUDE_DIR"

# Before the move to claude-skills, this script linked the skill itself. That
# link would load the skill a second time next to the plugin. Only a link is
# removed, never a real directory.
if [ -L "$OLD_SKILL" ]; then
  rm "$OLD_SKILL"; say "old skill link removed. The skill now comes from the plugin clear-writing@claude-skills"
fi

# Overwriting someone's existing CLAUDE.md would silently drop rules they rely
# on, so refuse by default and back up on --force.
if [ -L "$RULES_DST" ]; then
  ln -sfn "$RULES_SRC" "$RULES_DST"; say "CLAUDE.md link refreshed"
elif [ -e "$RULES_DST" ]; then
  if [ "$MODE" = "--force" ]; then
    bak="$RULES_DST.backup.$(date +%Y%m%d%H%M%S)"
    mv "$RULES_DST" "$bak"; ln -s "$RULES_SRC" "$RULES_DST"
    say "existing CLAUDE.md backed up to $(basename "$bak"), then linked"
  else
    say "CLAUDE.md already exists and was NOT touched."
    say "Either append the six rules from $RULES_SRC by hand,"
    say "or re-run with --force to back it up and replace it."
  fi
else
  ln -s "$RULES_SRC" "$RULES_DST"; say "CLAUDE.md linked"
fi
