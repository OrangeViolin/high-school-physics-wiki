#!/usr/bin/env bash
# 为 wiki 实例创建共享 skill symlink，统一指向 ~/memex/.claude/skills/
# 用法：bash "$MEMEX_ROOT/wiki/scripts/init_skills.sh" [WIKI_ROOT]
# WIKI_ROOT 默认为当前目录

set -euo pipefail

WIKI_ROOT="${1:-$(pwd)}"
MEMEX_SKILLS="$HOME/memex/.claude/skills"
TARGET_DIR="$WIKI_ROOT/.claude/skills"

SHARED_SKILLS=(
  boot
  butler
  chapter-scan
  commit
  comply
  daily
  editor
  enrich
  evolve
  grow
  msg
  open
  rfc
  serendipity
  why
  wiki
)

if [ ! -d "$MEMEX_SKILLS" ]; then
  echo "ERROR: $MEMEX_SKILLS 不存在，请确认 ~/memex symlink 已设置" >&2
  exit 1
fi

mkdir -p "$TARGET_DIR"

for skill in "${SHARED_SKILLS[@]}"; do
  src="$MEMEX_SKILLS/$skill"
  dst="$TARGET_DIR/$skill"

  if [ ! -e "$src" ]; then
    echo "SKIP  $skill（memex 中不存在）"
    continue
  fi

  if [ -L "$dst" ]; then
    current=$(readlink "$dst")
    if [ "$current" = "$src" ]; then
      echo "OK    $skill（已是正确 symlink）"
      continue
    else
      echo "UPDATE $skill（$current → $src）"
      ln -sf "$src" "$dst"
    fi
  elif [ -e "$dst" ]; then
    echo "WARN  $skill（$dst 是本地文件/目录，跳过覆盖）"
  else
    ln -s "$src" "$dst"
    echo "LINK  $skill"
  fi
done

echo ""
echo "完成。当前 .claude/skills/ 状态："
ls -la "$TARGET_DIR"
