#!/usr/bin/env bash
# dist_build.sh — 构建 docs/dist/（引擎 CDN 分发目录）
#
# 用法:
#   bash wiki/scripts/dist_build.sh
#
# 产物 (docs/dist/):
#   js/memex.min.{hash}.js  — core + 所有插件 bundle（带内容哈希，用于缓存破坏）
#   js/memex.min.js         — 同上无版本名副本（本地 fallback 用）
#   css/memex.min.{hash}.css — 样式表（带内容哈希）
#   css/memex.min.css        — 同上无版本名副本
#   plugins.json       — 插件清单（供工具链读取）
#   LocalSettings.js   — 本地配置模板（新 wiki 复制到 docs/wiki/local/ 后修改）
#
# CDN 部署只需 js/ 和 css/ 两个目录，无需 plugins/ 目录。
# 本地开发（localhost）由 serve.js 提供源文件，走动态 import 路径，不使用此 bundle。

set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WIKI_DIR="$SCRIPT_DIR/.."
ROOT="$WIKI_DIR/.."
PUBLIC_DIR="$WIKI_DIR/public"
DIST_DIR="$ROOT/docs/dist"

mkdir -p "$DIST_DIR/js" "$DIST_DIR/css"
# 清理旧构建产物（保留所有 *.hash.js 版本文件，只删除无版本名副本和非 js 残留）
rm -rf "$DIST_DIR/plugins"
rm -f "$DIST_DIR/js/memex.min.js"

echo "→ 构建 js/memex.min.js (core + all plugins bundle) ..."
BUNDLE_ENTRY=$(python3 - "$PUBLIC_DIR" <<'PYEOF'
import json, re, sys, tempfile

pub = sys.argv[1]
with open(pub + '/plugins.json') as f:
    plugins = json.load(f)['plugins']

lines = ['// Auto-generated bundle entry — do not edit']
for p in plugins:
    var = '_p_' + re.sub(r'[^a-zA-Z0-9]', '_', p['id'])
    lines.append(f"import * as {var} from '{pub}/{p['entry']}';")

lines += [
    '',
    'window.__wikiPreloadedPlugins = {',
    '  entries: ' + json.dumps(plugins, ensure_ascii=False, separators=(',', ':')) + ',',
    '  modules: {',
]
for p in plugins:
    var = '_p_' + re.sub(r'[^a-zA-Z0-9]', '_', p['id'])
    lines.append(f"    '{p['entry']}': {var},")
lines += ['  }', '};', f"import('{pub}/js/core.js');"]

tf = tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, prefix='memex_bundle_')
tf.write('\n'.join(lines))
tf.close()
print(tf.name)
PYEOF
)

TMP_JS=$(mktemp --suffix=.js)
npx esbuild "$BUNDLE_ENTRY" \
  --bundle \
  --format=esm \
  --external:'@wiki/local/*' \
  --external:vitest \
  --outfile="$TMP_JS" \
  --minify 2>&1
rm -f "$BUNDLE_ENTRY"

JS_HASH=$(md5sum "$TMP_JS" | cut -c1-10)
cp "$TMP_JS" "$DIST_DIR/js/memex.min.$JS_HASH.js"
cp "$TMP_JS" "$DIST_DIR/js/memex.min.js"   # 无版本名：本地 fallback 用
rm "$TMP_JS"

echo "→ 构建 css/memex.min.css ..."
# 清理旧 CSS 无版本名副本（保留所有 *.hash.css 版本文件）
rm -f "$DIST_DIR/css/memex.min.css"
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
echo "{\"css\":\"memex.min.$CSS_HASH.css\",\"js\":\"memex.min.$JS_HASH.js\"}" > "$DIST_DIR/dist-version.json"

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

# 写入 changelog
CHANGELOG="$DIST_DIR/CHANGELOG.md"
TODAY=$(date '+%Y-%m-%d')
LAST_ENTRY=$(tail -1 "$CHANGELOG" 2>/dev/null | grep "^| $TODAY |" || true)
if [ -z "$LAST_ENTRY" ]; then
  echo "| $TODAY | \`$JS_HASH\` | \`$CSS_HASH\` | |" >> "$CHANGELOG"
else
  # 同一天多次构建：更新最后一行
  sed -i "\$s/| $TODAY | [^ ]* | [^ ]* /| $TODAY | \`$JS_HASH\` | \`$CSS_HASH\` /" "$CHANGELOG"
fi

echo ""
echo "✓ 构建完成："
echo "  js/memex.min.$JS_HASH.js   $(du -sh "$DIST_DIR/js/memex.min.$JS_HASH.js" | cut -f1)"
echo "  css/memex.min.$CSS_HASH.css $(du -sh "$DIST_DIR/css/memex.min.$CSS_HASH.css" | cut -f1)"
echo "  changelog 已追加（请补充说明）"
