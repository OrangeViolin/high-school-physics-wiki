#!/usr/bin/env bash
# publish.sh — 发布脚本（memex 引擎版）
#
# 用法：
#   bash wiki/scripts/publish.sh                # 仅构建
#   bash wiki/scripts/publish.sh --push          # 构建 + 推送
#   bash wiki/scripts/publish.sh --wiki-root P   # 指定 wiki 根（被下游 wiki 调用时）
#
# memex 是引擎仓库，不含 wiki 页面，因此仅执行注册表构建与知识量快照更新。

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"

if [[ "${1:-}" == "--wiki-root" && -n "${2:-}" ]]; then
  PROJECT_ROOT="$2"
  shift 2
else
  PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
fi

# 全 flag 扫描（RFC-liangjing-0024 P1）：不依赖 $1 位置
PUSH=0
for arg in "$@"; do
  case "$arg" in
    --push) PUSH=1 ;;
  esac
done

WIKI_DIR="$PROJECT_ROOT/docs/wiki"

# ── 1. 前置检查 ──────────────────────────────────────────────────────────────

if [[ ! -d "$WIKI_DIR/pages" ]]; then
  echo "[publish] $WIKI_DIR/pages 不存在，跳过发布构建。"
  echo "[publish] （memex 为引擎仓库，无 wiki 页面属正常情况）"
  exit 0
fi

# 确保 .nojekyll 存在（GitHub Pages 部署必须，RFC-liangjing-0016）
if [[ ! -f "$PROJECT_ROOT/docs/.nojekyll" ]]; then
  touch "$PROJECT_ROOT/docs/.nojekyll"
  echo "[publish] 创建 docs/.nojekyll（禁用 Jekyll，确保 .md 文件可访问）"
fi

# ── 2. PN 格式校验（可选，需本 wiki 提供 wiki/scripts/lint_pn.py）────────────

LOCAL_LINT="$PROJECT_ROOT/wiki/scripts/lint_pn.py"
if [[ -f "$LOCAL_LINT" ]]; then
  echo "[publish] PN 格式校验..."
  python3 "$LOCAL_LINT" "$WIKI_DIR/pages"
fi

# ── 3. 重建注册表 ────────────────────────────────────────────────────────────

echo "[publish] 重建 pages.json + pages.lite.json..."
python3 "$SCRIPT_DIR/build_registry.py" "$WIKI_DIR/pages" \
  --out      "$WIKI_DIR/pages.json" \
  --out-lite "$WIKI_DIR/pages.lite.json"

# ── 4. 构建全文索引 ──────────────────────────────────────────────────────────

if python3 -c "import trueskill" 2>/dev/null; then
  echo "[publish] 构建全文索引 (FTS)..."
  python3 "$SCRIPT_DIR/build_fts_index.py" "$PROJECT_ROOT" || echo "[publish]  ⚠ FTS 索引跳过（无章节页面）"
else
  echo "[publish]  ⚠ trueskill 未安装，跳过 FTS 索引构建"
fi

# ── 5. 记录修订 ──────────────────────────────────────────────────────────────

echo "[publish] 记录修订到 history/ ..."
{
  git -C "$PROJECT_ROOT" -c core.quotePath=false diff --cached --name-only HEAD 2>/dev/null
  git -C "$PROJECT_ROOT" -c core.quotePath=false diff --name-only 2>/dev/null
  git -C "$PROJECT_ROOT" -c core.quotePath=false ls-files --others --exclude-standard 2>/dev/null
} | grep '^docs/wiki/pages/.*\.md$' | sort -u | while read -r fpath; do
  slug=$(basename "$fpath" .md)
  echo "  record_revision: $slug"
  python3 "$SCRIPT_DIR/record_revision.py" "$slug" --author butler || true
done || true

# ── 6. 重建反向引用索引 ─────────────────────────────────────────────────────

echo "[publish] 重建反向引用索引..."
python3 "$SCRIPT_DIR/build_backlinks.py" || echo "[publish]  ⚠ 反链索引跳过"

# ── 7. 重建坐标数据 ──────────────────────────────────────────────────────────

echo "[publish] 重建 place_coords.json..."
python3 "$SCRIPT_DIR/build_place_coords.py" "$WIKI_DIR/pages" \
  --out "$WIKI_DIR/data/place_coords.json" || echo "[publish]  ⚠ 坐标数据跳过（无 coords 字段页面）"

# ── 8. 更新知识量快照 ───────────────────────────────────────────────────────

echo "[publish] 更新知识量快照..."
python3 "$SCRIPT_DIR/compute_knowledge.py"

# ── 完成提示 ─────────────────────────────────────────────────────────────────

echo ""
echo "[publish] 完成。下一步："
echo "  git add docs/wiki/ docs/wiki/data/"
echo "  git commit -m \"wiki: 发布\""

# ── 可选：推送（--push）────────────────────────────────────────────────────

if [[ "$PUSH" == "1" ]]; then
  BRANCH=$(git -C "$PROJECT_ROOT" rev-parse --abbrev-ref HEAD)
  if [[ "$BRANCH" != "main" ]]; then
    echo "Error: --push 只在 main 分支执行（当前在 $BRANCH）" >&2
    exit 1
  fi
  echo "[publish] 推送 main → origin..."
  git -C "$PROJECT_ROOT" push origin main
  # 读取发布方案（RFC-liangjing-0013）：subtree push 仅用于 droplet/github-pages
  DEPLOY_TARGET=""
  if [[ -f "$PROJECT_ROOT/local/config.md" ]]; then
    DEPLOY_TARGET=$(grep '^DEPLOY_TARGET=' "$PROJECT_ROOT/local/config.md" 2>/dev/null | head -1 | cut -d= -f2)
  fi
  if [[ "$DEPLOY_TARGET" == "droplet" || "$DEPLOY_TARGET" == "github-pages" ]]; then
    echo "[publish] 推送 docs/wiki/ → gh-pages 分支..."
    if ! git -C "$PROJECT_ROOT" subtree push --prefix=docs/wiki origin gh-pages 2>&1; then
      echo "[publish] ✗ gh-pages 推送失败" >&2
      exit 1
    fi
  fi
  echo "[publish] 已推送。"
fi
