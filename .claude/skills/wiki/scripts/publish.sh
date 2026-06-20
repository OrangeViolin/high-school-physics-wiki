#!/bin/bash
# wiki/scripts/publish.sh — 重建注册表 → 同步到 docs/wiki/
set -e

MEMEX_ROOT="$(dirname "$(dirname "$(dirname "$(realpath "$0")")")")"
WIKI_SRC="$MEMEX_ROOT/wiki/pages"
WIKI_DEST="$MEMEX_ROOT/docs/wiki"

echo "=== Wiki Publish ==="
echo "Source: $WIKI_SRC"
echo "Dest:   $WIKI_DEST"

# 1. 重建注册表（页面索引）
echo ""
echo "[1/3] 重建注册表..."
REGISTRY="$WIKI_DEST/registry.md"
mkdir -p "$WIKI_DEST"

cat > "$REGISTRY" << 'REGISTRY_HEADER'
# Wiki 注册表

> 自动生成于 $(date "+%Y-%m-%d %H:%M:%S")

REGISTRY_HEADER

# 扫描所有页面生成索引
find "$WIKI_SRC" -name "*.md" -type f | sort | while read -r f; do
    rel="${f#$WIKI_SRC/}"
    title=$(head -20 "$f" | grep -m1 "^# " | sed 's/^# //')
    if [ -z "$title" ]; then
        title="$rel"
    fi
    echo "- [$title]($rel)" >> "$REGISTRY"
done

echo "  注册表: $(wc -l < "$REGISTRY" | tr -d ' ') 行"

# 2. 同步到 docs/wiki/
echo ""
echo "[2/3] 同步页面..."
rsync -a --delete "$WIKI_SRC/" "$WIKI_DEST/pages/"

# 3. 统计
echo ""
echo "[3/3] 统计..."
PAGE_COUNT=$(find "$WIKI_DEST" -name "*.md" -type f | wc -l | tr -d ' ')
TOTAL_SIZE=$(du -sh "$WIKI_DEST" | cut -f1)
echo "  页面数: $PAGE_COUNT"
echo "  总大小: $TOTAL_SIZE"

echo ""
echo "✓ 发布完成 — $WIKI_DEST"
