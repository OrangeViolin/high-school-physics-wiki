#!/usr/bin/env bash
# dist_build.sh — 构建 memex.min.js
#
# 用法:
#   bash wiki/scripts/dist_build.sh
#
# 产物:
#   docs/dist/memex.min.js       — 核心引擎（core + 依赖，ES Module）
#   docs/dist/memex.min.js.map   — Source map
#   docs/dist/LocalSettings.js   — 本地配置模板（每个 wiki 需自定义）

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WIKI_DIR="$SCRIPT_DIR/.."
ROOT="$WIKI_DIR/.."
PUBLIC_DIR="$WIKI_DIR/public"
DIST_DIR="$ROOT/docs/dist"

mkdir -p "$DIST_DIR"

echo "→ 构建 memex.min.js ..."
npx esbuild "$PUBLIC_DIR/js/core.js" \
  --bundle \
  --format=esm \
  --external:'../local/*' \
  --external:'../plugins/*' \
  --external:'../*.html' \
  --external:'../pages/*' \
  --external:'./test/*' \
  --external:vitest \
  --outfile="$DIST_DIR/memex.min.js" \
  --minify \
  --sourcemap 2>&1

echo "→ 生成 LocalSettings.js 模板 ..."
cat > "$DIST_DIR/LocalSettings.js" << 'SETTINGS'
// LocalSettings.js — wiki 本地配置
// 模板位于 $MEMEX_ROOT/dist/LocalSettings.js，复制到 site/wiki/local/ 后修改。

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
ls -lh "$DIST_DIR/"*.js
