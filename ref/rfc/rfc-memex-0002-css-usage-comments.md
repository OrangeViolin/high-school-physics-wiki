# RFC-memex-0002: CSS 模块内添加用途注释，dist 构建时剥离

- **Source wiki**: memex
- **Target**: `wiki/public/css/*.css`（各模块文件）; `wiki/scripts/dist_build.sh`
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/31

## Problem

RFC-memex-0001 将 main.css 拆分为 13 个模块文件后，各文件内部的 CSS 块
仍缺乏说明：开发者不知道某段样式在哪些页面/场景下生效，也不知道它
是否由某个 JS 插件动态注入的类名驱动，导致改动时仍然需要全局搜索才能
确定影响范围。

## Proposed change

### 1. 各模块文件内每个功能子块加注释头

在每个语义分块的起始处添加单行或短块注释，说明：
- 用途（在哪个页面/功能生效）
- 若该块的类名由插件生成，注明插件名

注释格式约定（与现有 `/* Section name */` 风格一致，加 `@used-by` 标注）：

```css
/* Backlinks — 文章底部反向链接列表
   @used-by: wiki/public/js/backlinks.js
   @used-by: plugins/backlinks/index.js */
.backlinks { ... }
```

简单块（无插件关联）只需一行：

```css
/* Reading progress bar — 文章页顶部进度条 */
.reading-progress { ... }
```

### 2. dist_build.sh 构建时剥离注释

esbuild 的 `--minify` 已包含注释剥离（非 legal comment），无需额外操作。
验证：构建后 `docs/dist/css/main.css` 中不含 `@used-by` 字样。

## Test case

1. 各模块文件新增注释后，`bash wiki/wiki.sh` 本地预览样式正常
2. `bash wiki/scripts/dist_build.sh` 成功
3. `grep '@used-by' docs/dist/css/main.css` 返回空（注释已剥离）

---

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@bdee39c8b10b403aa762050441211c6e5a67fd86: implement RFC-memex-0002
