# PN 格式修改工作流

> 修改 PN（段落编号）格式时需同步更新多处代码和文档。本文档列出所有需要修改的位置，避免遗漏。

## 核心定义

### `wiki/scripts/pn_patterns.py`

PN 格式的**单一事实来源**。所有后端脚本的正则均引用此文件。

| 变量 | 用途 | 示例值 |
|------|------|--------|
| `VOL` | 第一段：3 位字母/数字 | `[A-Za-z0-9]{3}` |
| `PP` | 第二/三段：3-4 位数字 | `\d{3,4}` |
| `RE_BARE_PN` | 裸 PN 校验 | 构建自 `VOL` + `PP` |
| `_LINT_CH` | lint 模式用的第一段片段 | 应与 `VOL` 同步 |

**修改 `VOL` 后，以下模式自动生效**（因为它们引用 `VOL` 变量）：
- `PN_ANCHOR_RE`、`PN_CITE_RE`、`RE_PN_FULL`、`RE_PN_HALF`、`RE_PN_REF`
- `IMAGE_PN_RE`、`PN_CARET_CITE_RE`

**需手动同步的两个独立模式**（硬编码，不引用 `VOL`）：
- `RE_BARE_PN` — 行 76
- `_LINT_CH` — 行 83（影响十多个 lint 模式）

## 独立维护的脚本

这些脚本有自己的 PN 正则副本，需单独修改：

| 文件 | 变量/行 | 说明 |
|------|---------|------|
| `wiki/scripts/build_sentence_index.py` | `_PN_RE` 行 34 | 句子索引构建 |

## 前端 JS

| 文件 | 变量/行 | 说明 |
|------|---------|------|
| `wiki/public/plugins/pn-citation/index.js` | `_FIRST` 行 23 | 第一段模式 |
| `wiki/public/plugins/pn-citation/index.js` | `_CH_ID` 行 26 | 完整章节标识（含 `_FIRST` + 连字符 + 数字） |
| `wiki/public/js/router.js` | `?pn=` 校验正则 行 43 | URL 段落导航参数校验 |

## 规范文档

| 文件 | 位置 |
|------|------|
| `ref/spec/data-pn.md` | 规则 2、NNN 说明、VVV 说明、正则示例共 4 处 |

## 修改步骤清单

1. 改 `pn_patterns.py` → `VOL` 变量（核心）
2. 检查 `pn_patterns.py` → `RE_BARE_PN`、`_LINT_CH` 是否需同步
3. 改 `build_sentence_index.py` → `_PN_RE`
4. 改前端 `pn-citation/index.js` → `_FIRST`、`_CH_ID`
5. 改前端 `router.js` → `?pn=` 校验正则
6. 改 `ref/spec/data-pn.md` → 描述文字
7. 更新注释中过时的正则写法
8. 重新构建 `docs/dist/`（运行 `wiki/scripts/dist_build.sh`）更新生产包
