---
name: skill-pdf-collation-workflow
description: PDF 来源 Wiki corpus 校勘工作流——从 PDF 提取到 PN 赋号前的完整质量保证序列，按原子动作编排
type: workflow
---

# SKILL_PDF校勘流程 — PDF → Corpus 校勘工作流

> **触发时机**：PDF 转换完成（corpus.md 初稿就绪）之后，PN 赋号（PRE7）之前。
> **适用来源**：数字 PDF / 扫描 PDF（epub 来源另见 PRE12 流水线）。
> **原子动作规范**：各步骤完整操作说明见 `$MEMEX_ROOT/skills/gene/<ID>.md`。

---

## 执行序列

```
PRE17 → PRE18 → PRE9 → PRE6 → COR10 → LNT11 → PRE15 → PRE16 → LNT12 → LNT2(corpus)
  ↑       ↑       ↑      ↑       ↑        ↑        ↑       ↑        ↑       ↑
提取    标题    OCR   断行  OCR字符  脚注    图像    表格   非拉丁   标点
双路径  重建    质量   修复  错字修复  完整性   质量    转录    核验    规范化
                          (仅扫描版)
```

---

## 步骤一：双路径提取

**原子**：[PRE17-pdf-dual-extract]($MEMEX_ROOT/skills/gene/PRE17-pdf-dual-extract.md)

- 生成 `corpus/raw.txt`（文字真值基准）
- 生成 `corpus/corpus.md`（结构化底稿）+ `corpus/images/`
- 记录 PDF 类型（数字/扫描/混合）到 BIRTH.md 4-C 节

---

## 步骤二：标题层级重建

**原子**：[PRE18-heading-structure-rebuild]($MEMEX_ROOT/skills/gene/PRE18-heading-structure-rebuild.md)

- ppx 输出全为 `##`，对照 TXT 目录页逐章映射为 4 级结构
- 记录本书标题层次决策到 BIRTH.md 4-B 节

---

## 步骤三：OCR 质量保证

**原子**：[PRE9-corpus-ocr-qa]($MEMEX_ROOT/skills/gene/PRE9-corpus-ocr-qa.md)

执行前按 BIRTH.md 4-C 节的来源类型选择分支：

| 来源类型 | 执行内容 |
|---------|---------|
| 扫描版 PDF | PDF 残留物扫描 + 中文形近字检查 + 英文/公式/标题层级 |
| 数字版 PDF | 公式配对 + 标题层级 + 格式问题；跳过形近字和残留物扫描 |

覆盖校勘流程：第1轮全文Lint、第2轮TXT形近字对照、第3轮LaTeX公式断字修复、第7轮语言校对、第9轮英文拼写。

---

## 步骤四：错误分段修复

**原子**：[PRE6-corpus-linebreak-repair]($MEMEX_ROOT/skills/gene/PRE6-corpus-linebreak-repair.md)

- 修复 PDF 排版断行产生的段落内伪分割（三类模式：括号跨段、行尾逗号、跨页假分段）
- 合并后核验英文边界
- epub 来源通常跳过

---

## 步骤五：OCR 字符错字修复

**原子**：[COR10-ocr-character-repair]($MEMEX_ROOT/skills/gene/COR10-ocr-character-repair.md)

**条件执行**：仅适用扫描版 PDF；数字版 PDF / epub 跳过本步骤。

- 前置条件：PRE9（符号级 OCR 修复）和 PRE6（断行修复）已完成
- 加载本地规则文件 `local/gene/ocr-rules-<project>.md`（若存在）
- 以章节为单位将语料送入 LLM，利用 6 条检测原则识别形近字替换、漏字、多字
- 筛选置信度：high 直接合并或人工确认，medium 人工审核，low 暂存跳过
- 每轮运行结束后**必须**在 `corpus/raw/<project>/cor10_report.md` 留运行日志
- 每轮结束后执行轮次反思（见 COR10 步骤六前反思提示词），有新发现则提 RFC

---

## 步骤六：脚注完整性

**原子**：[LNT11-footnote-completeness]($MEMEX_ROOT/skills/gene/LNT11-footnote-completeness.md)

- 对比 TXT 路径脚注标记总数与 corpus.md 脚注定义数
- ppx 常整体丢失脚注，从 TXT 按 `———` 分隔符提取并以 blockquote 格式插入
- 无脚注书籍跳过

脚注格式：
```markdown
> ① 脚注原文内容...
```

双语引语：英中之间插入空 `>` 行，否则渲染为同一段落：
```markdown
> English quote.
>
> 中文译文。
>
> —— 作者
```

---

## 步骤七：图像质量检查

**原子**：[PRE15-corpus-image-qa]($MEMEX_ROOT/skills/gene/PRE15-image-qa.md)

- 检查旋转方向（印刷横版图常被旋转90°存储）
- 检查分辨率（< 600px 标记）：用 `pdfimages` 高清重提取替换
- 检查内容截断：改用 `pdftoppm` 300DPI 渲染整页再裁
- epub 来源可跳过

---

## 步骤八：图片即表格转录

**原子**：[PRE16-image-table-transcription]($MEMEX_ROOT/skills/gene/PRE16-image-table-transcription.md)

- 扫描所有 `:::image` 块，识别内容实为表格数据的图片
- 转录为 Markdown 表格附在图片引用之后
- epub 来源可跳过

---

## 步骤九：非拉丁字符 OCR 核验

**原子**：[LNT12-non-latin-ocr]($MEMEX_ROOT/skills/gene/LNT12-non-latin-ocr.md)

**条件执行**：扫描 corpus.md 是否存在俄文/希腊文/阿拉伯文等非拉丁字符；有则对照 PDF 图片逐字核验，无则跳过。

---

## 步骤十：标点规范化

**原子**：[LNT2-punctuation-format-lint]($MEMEX_ROOT/skills/gene/LNT2-punctuation-format-lint.md)

> 注意：LNT2 通常作用于 wiki 页面；此处在 corpus 文件上执行一次，修正 PDF 提取引入的标点问题，避免其扩散到所有派生页面。

- CJK 上下文中半角标点 → 全角
- 双右引号检测
- 引号配对核查

---

## 完成检查清单

校勘全序列执行完毕后逐项确认：

- [ ] PRE17：raw.txt 和 corpus.md 均存在，BIRTH.md 4-C 已记录 PDF 类型
- [ ] PRE18：标题层级已对照目录重建，BIRTH.md 4-B 已记录层次决策
- [ ] PRE9：OCR 错误修正（形近字/英文拼写/公式/标题层级）
- [ ] PRE6：三类错误分段已批量修复
- [ ] COR10：OCR 字符错字修复完成（仅扫描版 PDF）；cor10_report.md 已生成；轮次反思已执行
- [ ] LNT11：脚注数量已与 TXT 比对，缺失脚注已插入
- [ ] PRE15：图片旋转/分辨率/截断全部修复
- [ ] PRE16：图片形式表格已转录为 Markdown
- [ ] LNT12：非拉丁字符已核验（或确认无需执行）
- [ ] LNT2：corpus.md 标点规范化完成
- [ ] **可以进入 PRE7（PN 全量赋号）**

---

## 原文本身错误的识别

区分**转换错误**（OCR/ppx 引起）和**原文笔误**（书稿本身）：

| 特征 | 转换错误 | 原文笔误 |
|------|---------|---------|
| raw.txt 中也有 | 否（TXT 正确） | 是（TXT 与 MD 一致，均错） |
| 形近字规律 | 有（字形相似） | 无 |
| 跨介质一致 | 否 | 是（PDF/TXT/MD 均错） |

原文笔误重点检查位置：
- 英文人名中间名、字母重复
- 引用年份（与参考文献列表交叉核查）
- 著名论文作者姓名
- 目录章节编号连续性（跳号意味着遗漏）
