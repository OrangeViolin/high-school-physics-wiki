#!/usr/bin/env bash
# 将 memex 共享 skills 链接到指定目录
# 用法：
#   bash "$MEMEX_ROOT/wiki/scripts/init_skills.sh"              # 全局（~/.claude/skills）
#   bash "$MEMEX_ROOT/wiki/scripts/init_skills.sh --project ."  # 当前项目 .claude/skills
#   bash "$MEMEX_ROOT/wiki/scripts/init_skills.sh --project /path/to/project"
# 新增/删除 memex skill 后重新运行即可同步。

set -euo pipefail

scope="global"  # global | project
project_dir=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --project)
      scope="project"
      project_dir="$2"
      shift 2
      ;;
    *)
      echo "ERROR: 未知参数 $1" >&2
      echo "用法: bash init_skills.sh [--project <dir>]" >&2
      exit 1
      ;;
  esac
done

MEMEX_SKILLS="$HOME/memex/.claude/skills"

if [ "$scope" = "project" ]; then
  if [ "$project_dir" = "." ]; then
    project_dir="$PWD"
  fi
  TARGET_DIR="$project_dir/.claude/skills"
else
  TARGET_DIR="$HOME/.claude/skills"
fi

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
echo "完成：新建 ${linked}，更新 ${updated}，跳过 ${skipped}"
