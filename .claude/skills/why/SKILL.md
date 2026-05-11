---
name: why
description: 系统性诊断和纠正错误。当用户报告任何 bug、视觉异常、内容错误时执行此 skill。
---

# /why — 错误根因诊断与纠正

按优先级逐层执行，stop-on-first-hit。

---

## Step 1 — JS/CSS 崩溃

**触发**：页面卡在"载入中"、SPA 白屏、JS 完全不运行。

```bash
node --check site/wiki/js/renderer.js
node --check site/wiki/js/main.js
node --check site/wiki/plugins/*/index.js
```

| 症状 | 根因 | 修复 |
|------|------|------|
| 整个 app 不加载 | JS 语法错误（多余/缺少 `}` `)`） | `node --check` 定位行号，检查括号平衡 |
| 部分功能不工作 | 注释块未闭合 `/**` | 搜索 `/**` 确认每个都有对应 `*/` |
| 插件加载失败 | import 路径错误（相对路径从文件位置算） | 检查插件目录：应在 `site/wiki/plugins/`，不是 `js/plugins/` |
| `renderer.js` re-export 失败 | 插件移位后 re-export 路径未同步更新 | 检查 `renderer.js` 中 `export { } from '...'` 的路径 |

---

## Step 2 — PN 引用渲染问题

**触发**：PN 标注不显示、PN 出现在标题里、`（P03-002）` 类形式不渲染。

### 2a — PN 在标题内

**症状**：某节标题本身包含可点击的 PN 链接（`<h3>` 内有 `<a class="pn-citation">`）。

**根因**：内容写成了 `### 标题（NNN-PPP）`，markdown 渲染为 `<h3>（NNN-PPP）</h3>`，pn-citation 照常在 `<h3>` 内展开链接。

**检测**：
```bash
grep -rn "^#.*（[0-9P][0-9][0-9]-[0-9]\{3\}）" wiki/public/pages/*.md
```

**修复**：PN 必须在段落末尾，不能在标题行。批量修正：
```bash
python3 << 'EOF'
import re, subprocess, glob, os
HEADING_PN = re.compile(r'^(#{1,6}\s+.*?)((?:（(?:P0[1-9]|\d{3})-\d{3}）)+)\s*$', re.MULTILINE)
# ... (移 PN 到紧随段落末尾)
EOF
```

### 2b — P0x 前缀 PN 不渲染

**症状**：`（P03-002）` 显示为纯文本，不是可点击链接。

**根因**：
1. `pn-citation/index.js` 正则仅匹配 `\d{3}-\d{3}`，不覆盖 `P01/P02/P03` 前缀
2. `site/wiki/data/chapter_map.json` 缺少 `"P01"/"P02"/"P03"` 映射条目

**检测**：
```bash
grep -r "（P0[1-9]-[0-9]\{3\}）" wiki/public/pages/ | head -5
cat site/wiki/data/chapter_map.json | python3 -c "import sys,json; d=json.load(sys.stdin); print([k for k in d if k.startswith('P')])"
```

**修复**：
- 更新 `pn-citation/index.js` 正则为 `/((?:P0[1-9]|\d{3}))-(\d{3})/`
- 在 `chapter_map.json` 补入 `"P01": "第1版前言", "P02": "第2版前言", "P03": "第3版前言"`

### 2c — PN 标签不出现

**根因**：PN 行（`[NNN-PPP]...`）前没有空行，与上一行合并为同一 `<p>`，插件正则 `/<p>\[` 匹配不到。

**修复**：在所有 `[NNN-PPP]` 行前补空行。

---

## Step 3 — 内容结构冗余

**触发**：用户反馈"有重复"、同一数据显示多次。

### 3a — year 页面三层冗余

**症状**：出生/逝世/事件在同一页面出现 2-3 次。

**根因**：年份页面同时存在三层：
1. 顶部手工列表（`## 出生` `## 逝世` `## 事件`）
2. `## 相关页面` 中的 `::: query` 动态块（实时查询）
3. `## 语义查询` 静态缓存（`::: query` 结果的手工快照）

**检测**：
```bash
grep -l "## 语义查询" wiki/public/pages/year-*.md | wc -l
```

**修复**：只保留 `::: query` 块；删除手工列表和静态缓存。
正确结构：`## 书中提及` → `## 相关页面（:::query）` → `## 参见`

---

## Step 4 — sentence_index / 内容质量

**触发**：书中提及出现英文、年份不对应、页面缺 PN。

### 4a — sentence_index 英文条目混入书中提及

**症状**：年份页面的"书中提及"出现大段英文。

**根因**：书中直接引用英文资料的段落，sentence_index 保存原始英文文本（如 `005-060`）；编辑时未核实而直接使用。

**检测**：读取可疑段落
```bash
grep -n "005-060" wiki/data/sentence_index/005.jsonl
```
若 `text` 字段以拉丁字母为主 → 该段为书中英文引文，不适合用于"书中提及"。

**修复**：删除该条目；若需引用，改用该段前后的中文叙述段落。

### 4b — 页面人名无链接且无 PN

**症状**：concept/event 页面提到人名但无 `[[]]`；页面无任何 PN 引用。

**根因**：页面凭通识写成，未查 sentence_index 确认书中实际出现的相关内容。

**检测**：
```bash
# 检查页面是否有PN
grep -c "（[0-9P][0-9][0-9]-[0-9]\{3\}）" wiki/public/pages/PAGE.md
# 检查人名是否有wikilink
grep "（[A-Z][a-z]" wiki/public/pages/PAGE.md | grep -v "\[\[" | head
```

**修复**：
1. 用人名/概念名搜索 sentence_index，找书中实际段落
2. 若书中有提及：引用原文，加 PN
3. 若书中未提及：为人名建 stub 页面，加 `[[wikilink]]`

---

## Step 5 — 根因匹配表

| 模式 | 特征 | 建议 |
|------|------|------|
| A JS路径错误 | 插件移动后 import 失败 | 检查 `site/wiki/plugins/` vs `js/plugins/`；更新所有 re-export |
| B PN标题错位 | `### 标题（NNN-PPP）` 格式 | PN 必须在段落；批量脚本处理 |
| C P0x不渲染 | 前言 PN 格式不支持 | 更新正则 + chapter_map.json |
| D 内容三层冗余 | year 页面手工+query+cache | 只保留 ::: query 块 |
| E 英文条目混入 | sentence_index 英文段落 | 核实语言；用中文邻段替代 |
| F 缺wikilink+PN | concept 页面凭通识写成 | 查 sentence_index；建人名 stub |

---

## 修复确认

```bash
# JS 修改后
node --check site/wiki/plugins/pn-citation/index.js

# 内容批量修改后
python3 wiki/scripts/build_registry.py wiki/public/pages --out /dev/null 2>&1 | grep '\[warn\]\|\[error\]'

# 查看改动范围
git diff --stat
```
