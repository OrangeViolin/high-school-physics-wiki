#!/usr/bin/env bash
# 将 memex 共享 skills 链接到 ~/.claude/skills/（全局生效，无需 per-wiki 配置）
# 用法：bash "$MEMEX_ROOT/wiki/scripts/init_skills.sh"
# 每台机器只需运行一次；新增/删除 memex skill 后重新运行即可同步。

set -euo pipefail

MEMEX_SKILLS="$HOME/memex/.claude/skills"
TARGET_DIR="$HOME/.claude/skills"

if [ ! -d "$MEMEX_SKILLS" ]; then
  echo "ERROR: $MEMEX_SKILLS 不存在，请确认 ~/memex symlink 已设置" >&2
  exit 1
fi

mkdir -p "$TARGET_DIR"

linked=0 updated=0 skipped=0

for src in "$MEMEX_SKILLS"/*/; do
  [ -d "$src" ] || continue
  skill=$(basename "$src")
  dst="$TARGET_DIR/$skill"

  if [ -L "$dst" ]; then
    current=$(readlink "$dst")
    if [ "$current" = "$src" ]; then
      echo "OK     $skill"
      (( skipped++ )) || true
    else
      ln -sfn "$src" "$dst"
      echo "UPDATE $skill  ($current → $src)"
      (( updated++ )) || true
    fi
  elif [ -e "$dst" ]; then
    echo "WARN   $skill  ($dst 是本地文件/目录，跳过覆盖)"
    (( skipped++ )) || true
  else
    ln -s "$src" "$dst"
    echo "LINK   $skill"
    (( linked++ )) || true
  fi
done

echo ""
echo "完成：新建 $linked，更新 $updated，跳过 $skipped"
