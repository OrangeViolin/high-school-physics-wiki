#!/usr/bin/env bash
# wiki_commit.template.sh — memex 引擎标准 commit 模板
#
# 各 wiki 可复制此文件到 wiki/scripts/wiki_commit.sh，或 source 引用。
# 提交前自动重建 pages.json + pages.lite.json，确保 registry 与当前版面一致。
#
# 用法: bash wiki/scripts/wiki_commit.sh "commit message"
#
# 自定义项（按需修改）:
#   AUTO_PUSH=true   # commit 后自动 git push（默认 false）
set -euo pipefail

MSG="${1:-}"
if [[ -z "$MSG" ]]; then
  echo "用法: bash wiki/scripts/wiki_commit.sh \"commit message\"" >&2
  exit 1
fi

MEMEX_ROOT="${MEMEX_ROOT:-$HOME/memex}"
PUBLIC_DIR="${PUBLIC_DIR:-docs/wiki}"
REGISTRY_SCRIPT="$MEMEX_ROOT/wiki/scripts/build_registry.py"

echo "[wiki] 重建 pages.json + pages.lite.json..."
python3 "$REGISTRY_SCRIPT" "$PUBLIC_DIR/pages" \
  --out "$PUBLIC_DIR/pages.json" \
  --out-lite "$PUBLIC_DIR/pages.lite.json"

git commit -m "$MSG"

if [[ "${AUTO_PUSH:-false}" == "true" ]]; then
  git push
else
  echo "→ 运行 git push 发布到远端"
fi
