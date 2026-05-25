# RFC-memex-0031: BIRTH hero 初始化阶段添加 BOOK_DISPLAY 和内联 SVG favicon

- **Status**: implemented
- **Date**: 2026-05-26
- **Issue**: https://github.com/baojie/memex/issues/171
- **Source wiki**: memex
- **Target**: `BIRTH.spec.md` + `wiki/public/index.html.template`

---

## Problem

### 1. hero.js 模板缺少 BOOK_DISPLAY 导出

`BIRTH.spec.md` Phase 2-A 的 hero.js 模板定义了 `BOOK_META`，但没有 `BOOK_DISPLAY`。而 `plugins/home/index.js` 第 8 行默认从 hero.js 导入 `BOOK_DISPLAY`：

```js
import { BOOK_META, BOOK_DISPLAY } from '@wiki/local/config/hero.js';
```

第 94 行用它控制首页书籍卡片渲染风格：

```js
bookCardsHtml: BOOK_DISPLAY !== 'card'
```

新 wiki 的 hero.js 若不含 `BOOK_DISPLAY`，浏览器抛出 `SyntaxError: does not provide an export named 'BOOK_DISPLAY'`，home 插件无法加载，首页白屏。

验证发现以下 wiki 均受影响（皆未手动添加此导出）：
- buffett（修复前）
- three-body
- honglou
- shiji-kb

### 2. 新 wiki 缺少 favicon

`BIRTH.spec.md` Phase 1-B 从 `wiki/public/index.html.template` 复制创建 `index.html`，但模板不含 `<link rel="icon">`。浏览器默认请求 `/favicon.ico` 返回 404，控制台报错。虽然不影响功能，但日志持续有警告。

## Root cause

`BOOK_DISPLAY` 是 home 插件引入的后增配置项（与 `BOOK_META` 同时期添加），但 BIRTH.spec.md 的 hero.js 模板未同步更新。favicon 则是初始化流程的遗漏。

## Proposed change

### 1. BIRTH.spec.md Phase 2-A hero.js 模板添加 BOOK_DISPLAY

在 zh 和 en 两个模板中，`BOOK_META` 之前增加 `BOOK_DISPLAY`：

```js
export const BOOK_DISPLAY = '{{card|strip}}';
```

添加注释说明选择规则：

```js
// BOOK_DISPLAY: 首页书籍卡片渲染风格
//   'card'  — 单卷 wiki（如下图谱类知识库），每本书显示为大卡片
//   'strip' — 多卷 wiki（如书信集、年鉴），每本书显示为横条
//
// 判断依据：单卷 wiki（通常 BOOK_META 只有 1 项）→ card
//          多卷 wiki（BOOK_META 有 2+ 项）→ strip
```

更新 zh 模板：

```diff
+ export const BOOK_DISPLAY = 'strip';
  export const BOOK_META = [
    { label: '第一部分', subtitle: '第 1–N 章：…', min: 1, max: N },
  ];
```

更新 en 模板：

```diff
+ export const BOOK_DISPLAY = 'card';
  export const BOOK_META = [
    { label: 'Part I', subtitle: 'Ch. 1–N: …', min: 1, max: N },
  ];
```

zh 默认 `strip`（中文 wiki 多为多卷文献库），en 默认 `card`（多为单册书）。BIRTH 执行时由用户根据 wiki 结构确认。

### 2. index.html.template 添加内联 SVG favicon

在 `<title>` 之后添加：

```html
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' fill='%23HEX_COLOR'/><text x='16' y='24' text-anchor='middle' font-family='serif' font-size='22' fill='%23HEX_TEXT' font-weight='bold'>CHAR</text></svg>">
```

其中 `%23HEX_COLOR`、`%23HEX_TEXT`、`CHAR` 为占位符，BIRTH Phase 1-B 创建 `index.html` 时根据 wiki 信息替换：

| 占位符 | 来源 | 示例（buffett） |
|--------|------|----------------|
| `HEX_COLOR` | `local/config.md` 的 `--color-primary` 或主题主色 | `a82a2a`（暗红） |
| `HEX_TEXT` | 主色的对比色（白色或浅色） | `f5f0e8`（米白） |
| `CHAR` | Wiki 名称首字符（中文取第一个字/字母） | `W`（Warren） |

实现方式一：在 BIRTH Phase 1-B 中增加脚本步骤，自动生成 favicon。
实现方式二：在 index.html.template 中添加占位符 `{{FAVICON_SVG}}`，Phase 1-B 用脚本填入。

**建议采用方式二**，与现有 `{{Wiki Name}}`、`{{Footer text}}` 机制一致：

```html
<!-- 在 <title>{{Wiki Name}}</title> 之后 -->
{{FAVICON_SVG}}
```

BIRTH Phase 1-B 增加替换逻辑：

```bash
# 从 local/config.md 读取主题色
PRIMARY=$(grep 'PRIMARY_COLOR' local/config.md 2>/dev/null | grep -oP '#\w+' | tr -d '#')
PRIMARY=${PRIMARY:-"a82a2a"}  # 默认暗红

# 取 wiki 名首字符（中文取第一个 UTF-8 字符，英文取首字母）
WIKI_NAME=$(grep 'WIKI_NAME' local/config.md | head -1 | grep -oP '(?<=\|).*(?=\|)')
CHAR=$(echo "$WIKI_NAME" | sed 's/^\(.\).*$/\1/')

# 生成 favicon
FAVICON="<link rel=\"icon\" href=\"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' fill='%23${PRIMARY}'/><text x='16' y='24' text-anchor='middle' font-family='serif' font-size='22' fill='%23f5f0e8' font-weight='bold'>${CHAR}</text></svg>\">"

# 替换 {{FAVICON_SVG}}
sed -i "s|{{FAVICON_SVG}}|$FAVICON|" docs/wiki/index.html
```

**注意事项**：
- 内联 SVG data URI 无需外部资源，本地开发和生产部署均有效
- SVG 大小约 400 字节，对 HTML 加载无影响
- 中文 UTF-8 字符直接在 SVG `data:` URI 中可用（浏览器支持）
- 已经手动配置了 favicon 的 wiki 不受影响

### 3. 更新 buffett wiki 的 index.html 确认配置

buffett 已手动添加其 favicon（暗红底 "W"），与上述规则一致，无需修改。可作为参考实现。

## 影响范围

| 文件 | 变更 |
|------|------|
| `BIRTH.spec.md` Phase 2-A | hero.js 模板添加 `BOOK_DISPLAY` 及相关注释 |
| `BIRTH.spec.md` Phase 1-B | index.html 创建步骤增加 favicon 生成 |
| `wiki/public/index.html.template` | 添加 `{{FAVICON_SVG}}` 占位符 |
| 各 wiki（新建时）| 自动获得 BOOK_DISPLAY + favicon |

## 不涉及

- 不修改 `plugins/home/index.js`——`BOOK_DISPLAY` 已经是该插件的标准配置
- 不修改已有 favicon 的 wiki
- 不处理 `<link rel="icon">` 的其他格式（icon size、apple-touch-icon 等——SVG favicon 已足够覆盖所有现代设备）

## Implementation

**Review**: faithful
**Date**: 2026-05-26
**Commits**:
- baojie/memex@8e841ab: feat(birth): hero.js 模板添加 BOOK_DISPLAY + index.html 内联 SVG favicon
