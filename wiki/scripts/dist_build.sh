#!/usr/bin/env bash
# dist_build.sh — 构建 docs/dist/（引擎 CDN 分发目录）
#
# 用法:
#   bash wiki/scripts/dist_build.sh
#
# 产物 (docs/dist/):
#   js/memex.min.js         — 核心引擎 bundle（ES Module，@wiki/local/* 和 @wiki/plugins/* 为外部依赖）
#   js/memex.min.js.map     — Source map
#   css/memex.min.css       — 样式表
#   plugins/*/index.js — 所有插件（逐个 minify，不含 README）
#   plugins.json       — 插件清单
#   LocalSettings.js   — 本地配置模板（新 wiki 复制到 docs/wiki/local/ 后修改）

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WIKI_DIR="$SCRIPT_DIR/.."
ROOT="$WIKI_DIR/.."
PUBLIC_DIR="$WIKI_DIR/public"
DIST_DIR="$ROOT/docs/dist"

mkdir -p "$DIST_DIR/js" "$DIST_DIR/css"

echo "→ 构建 js/memex.min.js ..."
npx esbuild "$PUBLIC_DIR/js/core.js" \
  --bundle \
  --format=esm \
  --external:'@wiki/local/*' \
  --external:'@wiki/plugins/*' \
  --external:'../*.html' \
  --external:'../pages/*' \
  --external:'./test/*' \
  --external:vitest \
  --outfile="$DIST_DIR/js/memex.min.js" \
  --minify \
  --sourcemap 2>&1

echo "→ 构建 css/memex.min.css ..."
# 先 bundle 到临时文件，计算内容哈希后再写入
TMP_CSS=$(mktemp)
npx esbuild "$PUBLIC_DIR/css/main.css" \
  --bundle \
  --minify \
  --outfile="$TMP_CSS" 2>&1
CSS_HASH=$(md5sum "$TMP_CSS" | cut -c1-10)
cp "$TMP_CSS" "$DIST_DIR/css/memex.min.$CSS_HASH.css"
# 保留无版本名用于本地 fallback
cp "$TMP_CSS" "$DIST_DIR/css/memex.min.css"
rm "$TMP_CSS"
# 写入版本清单（供 index.html CDN fallback 读取）
echo "{\"css\":\"memex.min.$CSS_HASH.css\"}" > "$DIST_DIR/dist-version.json"

echo "→ 构建 plugins/ ..."
rm -rf "$DIST_DIR/plugins"
for src in "$PUBLIC_DIR/plugins"/*/index.js; do
  plugin_name="$(basename "$(dirname "$src")")"
  out="$DIST_DIR/plugins/$plugin_name/index.js"
  mkdir -p "$(dirname "$out")"
  npx esbuild "$src" \
    --bundle \
    --format=esm \
    --external:'@wiki/local/*' \
    --external:'@wiki/plugins/*' \
    --external:vitest \
    --outfile="$out" \
    --minify 2>&1
done

echo "→ 复制 plugins.json ..."
cp "$PUBLIC_DIR/plugins.json" "$DIST_DIR/plugins.json"

echo "→ 生成 LocalSettings.js 模板 ..."
cat > "$DIST_DIR/LocalSettings.js" << 'SETTINGS'
// LocalSettings.js — wiki 本地配置
// 模板位于 $MEMEX_ROOT/docs/dist/LocalSettings.js，复制到 docs/wiki/local/ 后修改。

export const wgSiteName = 'Wiki Name';

// core 插件（plugins.json 中 core: true）始终加载，无需在此列出。
// 非 core 插件需加入此列表才会启用。
export const wgEnabledPlugins = [
  // 'math',
  // 'autolink',
  // 'footnote',
];

// 高级选项：强制禁用某个 core 插件时才需要。通常不用导出此项。
// export const wgDisabledPlugins = ['plugin-id'];
SETTINGS

echo ""
echo "✓ 构建完成："
echo "  js/memex.min.js   $(du -sh "$DIST_DIR/js/memex.min.js" | cut -f1)"
echo "  css/memex.min.css $(du -sh "$DIST_DIR/css/memex.min.css" | cut -f1)"
echo "  plugins/     $(ls "$DIST_DIR/plugins" | wc -l | tr -d ' ') 个插件"
