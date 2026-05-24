# PN 前 lint 工作流

> 在文本质检（PRE9 + PRE6）通过后、PN 赋号（PRE7）之前执行。
> 目标：修复段落结构错误，确保每个自然段边界正确，脚注归位，
> 使 PN 编号锚定在干净的正文段落上。
>
> 本工作流由 BIRTH Phase 4-D 引用，具体 wiki 的 BIRTH.md 无需复制，直接指向本文件。

> 技能定义：所有 `LNTNN`/`PRENN` 代码对应的完整操作规范在
> `$MEMEX_ROOT/skills/gene/<LNTNN>-<slug>.md`，执行前先读该文件。

---

## 前提：图注/表格语义块规范化

epub 来源 wiki 在 BIRTH Phase 3-B 已完成此流水线，跳过。
非 epub 来源（或 3-B 未执行）的 wiki 在此补做：

- [ ] **PRE13**（normalize-fig-blocks）：识别图注 caption，包装为 `:::image fig="N.M" caption="..."` 语义块
- [ ] **PRE14**（normalize-table-blocks）：grid table → pipe table，含 caption 的包装为 `:::table caption="..."` 语义块

验证：`find docs/wiki/pages -name "*.md" -exec grep -c ':::image\|:::table' {} + | head -5` 有输出。

---

## Step 1 — 段首引号碎片修复（LNT7）

扫描段首右引号碎片，合并回上一段。支持中文（`」`/`』`）和英文弯引号（`"`/`'`）。

```bash
python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/
# 验证，返回 0 表示干净
python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/ --verify
```

**例外**：英文弯右引号后内容 > 60 字或以大写字母开头时，不视为碎片，跳过合并。

---

## Step 2 — 标点格式检查（LNT2）

> **仅 CJK 文档执行**（`WIKI_LANG=zh` 或语料主体为中日韩文本）。英文 wiki 跳过此步。

CJK 上下文中的半角标点 → 全角；引号配对检查。

```bash
python3 wiki/scripts/lint_punctuation.py docs/wiki/pages/ --fix
```

---

## Step 3 — 脚注位置与配对检查（LNT10）

检查并修复两类脚注错位问题：

| 类型 | 场景 | 修复动作 |
|------|------|---------|
| A | epub 来源：`<sup>N</sup>` 脚注内容段落散落在正文段间 | 提取到章末脚注区 |
| B | 原生 Markdown：`[^N]:` 定义散落在正文段间 | 移至章末；引用/定义不配对时报告 |

```bash
python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/
```

悬挂引用/定义（有引用无定义，或反之）需人工确认后处理。

---

## 验收标准

全部步骤脚本返回 0 问题（或人工确认残余项不影响 PN 赋号）后，进入 PRE7 赋号。

---

## 相关基因

| 动作 | 用途 |
|------|------|
| PRE13-normalize-fig-blocks | 图注 → :::image 语义块 |
| PRE14-normalize-table-blocks | 表格 → :::table 语义块 |
| LNT7-quote-break-repair | 段首引号碎片修复 |
| LNT2-punctuation-format-lint | 标点格式（CJK 专用） |
| LNT10-footnote-position-lint | 脚注位置与配对 |
