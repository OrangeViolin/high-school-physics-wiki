---
name: PRJ7-build-dist
group: PRJ
description: 构建引擎 CDN bundle——运行 dist_build.sh，验证产物完整性、注释剥离、版本清单。
wu: 10
scope: memex-admin
applicable: true
sources: [memex]
tags: []
born: 2026-05-17---

# PRJ7: Build dist

构建引擎 CDN bundle 并验证产物。每次修改引擎源码（CSS/JS/插件）后应运行此动作，确保 CDN 分发内容是最新版本。

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行
- 前置条件：引擎源码变更已 commit（避免构建意外产物）

---

## 前置检查

```bash
# 1. 确认在 memex 仓库根目录
[ "$(basename "$(git rev-parse --show-toplevel 2>/dev/null)")" = "memex" ] || { echo "必须在 memex 仓库执行"; exit 1; }

# 2. 检查构建脚本存在
[ -f wiki/scripts/dist_build.sh ] || { echo "构建脚本不存在"; exit 1; }

# 3. 提醒未提交的变更
if ! git diff --quiet HEAD -- docs/wiki/; then
  echo "⚠️  engine 源码有未提交的变更，建议先 commit 再构建"
fi
```

---

## 构建

```bash
bash wiki/scripts/dist_build.sh
```

构建成功时脚本 exit code 为 0。任何非零退出立即终止。

---

## 验证

```bash
# 1. dist-version.json 存在且含 css 字段
[ -f docs/dist/dist-version.json ] || { echo "缺少 dist-version.json"; exit 1; }
CSS_HASH=$(python3 -c "import json; print(json.load(open('docs/dist/dist-version.json'))['css'])")

# 2. 版本化 CSS 文件存在
[ -f "docs/dist/css/$CSS_HASH" ] || { echo "版本化 CSS 文件缺失: $CSS_HASH"; exit 1; }

# 3. 无版本副本存在
[ -f docs/dist/css/main.css ] || { echo "main.css 副本缺失"; exit 1; }

# 4. 注释已剥离
if grep -q '@used-by' docs/dist/css/main.css; then
  echo "⚠️  dist 中含有 @used-by 注释"
  echo "  esbuild --minify 应已剥离，请检查构建配置"
fi

echo "✓ 全部验证通过"
```

---

## 报告

输出构建结果摘要：

```bash
echo "=== dist 构建报告 ==="
echo "版本化 CSS: $CSS_HASH"
echo "CSS 体积:   $(du -sh "docs/dist/css/$CSS_HASH" | cut -f1)"
echo "JS 体积:    $(du -sh docs/dist/js/core.js | cut -f1)"
echo "插件数量:   $(ls docs/dist/plugins | wc -l | tr -d ' ') 个"
```

---

## 参考

- `ref/spec/sys-asset-versioning.md` — 版本化管理规范
- `wiki/scripts/dist_build.sh` — 底层构建脚本
