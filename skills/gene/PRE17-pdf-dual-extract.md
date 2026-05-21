---
id: PRE17-pdf-dual-extract
group: PRE
wu: 20
diff_limit: 一次性完成，产出 raw.txt 和 corpus.md 两个文件
sources: []
scope: general
applicable: conditional
origin: ai-history PDF corpus 准备实践；双路径提取是所有 PDF 来源校勘流程的起点；2026-05 沉淀
tags: []
born: 2026-05-18
---

# PRE17 pdf-dual-extract — PDF 双路径提取

**定义**：将 PDF 源文件同时提取为两路输出——路径 A 纯文本（TXT，作为文字真值基准）和路径 B 结构化 Markdown（由 ppx 或同类工具生成，作为校勘工作底稿）。是 PDF 来源 wiki 所有校勘原子（PRE6/PRE9/PRE15/PRE16/LNT11）的共同前置步骤。

> 适用范围：PDF 来源（数字 PDF / 扫描 PDF）。epub 来源跳过本步骤，直接执行 PRE12。

## 前置判断：PDF 类型鉴别

| 类型 | 特征 | 本原子适用？ |
|------|------|------------|
| 数字 PDF（Searchable） | 可复制文字，有文字层 | ✅ 完全适用 |
| 扫描 PDF（无文字层） | 全是图片，不可复制 | ⚠️ 需先 OCR（tesseract 等）再执行 |
| 混合 PDF | 部分页有文字层，部分是图片 | ⚠️ 分段处理，记录混合区间 |

在 wiki `BIRTH.md` 的 4-C 节记录本书的 PDF 类型判断结果。

## 工具准备

```bash
pip install pdfminer.six pillow
apt install poppler-utils   # pdfimages, pdftoppm, pdftotext
# ppx（PDF 结构化提取）：按项目安装方式安装
```

## 步骤一：路径 A — 文字基准（TXT）

```bash
# 方法1：pdfminer
pdf2txt.py input.pdf > raw.txt

# 方法2：poppler（对复杂布局更稳健）
pdftotext -layout input.pdf raw.txt
```

初步清理（去除印刷元素，不修改文字内容）：

```python
# 典型清理模式（顺序执行）：
# 1. 去 CMYK 印刷标记（首行）
# 2. 去页眉页脚（正则匹配：书名+页码 / 章名+页码）
# 3. 合并 PDF 物理断行（行末无标点且下行非段首缩进）
# 4. 保留脚注分隔线 ——————— 作为标记，内容在下一行
```

产出：`corpus/raw.txt`（清理后的纯文本，作为所有后续校对的参考真值）

## 步骤二：路径 B — 结构化 Markdown（ppx）

```bash
ppx input.pdf --output corpus/corpus.md --images corpus/images/
```

ppx 同时提取图片，按页码命名 `images/[页码]-[序号].png`。

**已知局限（需后续校勘步骤修复）：**

| 缺陷 | 修复步骤 |
|------|---------|
| 中文形近字 OCR 错误 | PRE9 |
| 图片提取质量低（300-500px） | PRE15 |
| 标题层级全部扁平化为 `##` | PRE18 |
| 脚注内容丢失（仅保留上标标记） | LNT11 |
| 错误分段（PDF 排版换行） | PRE6 |
| 代码/缩进内容压平 | PRE9（人工修复） |
| LaTeX 公式 OCR 断字 | PRE9（公式维度） |

## 步骤三：记录提取情况

在 wiki `BIRTH.md` 4-C 节补充记录：
- 使用的提取工具及版本
- 已知提取缺陷（如某章提取失败、图片全部丢失等）
- 扫描版 OCR 工具及质量评估

## 产出检验

- [ ] `corpus/raw.txt` 存在，可搜索文字
- [ ] `corpus/corpus.md` 存在，包含基本 Markdown 结构
- [ ] `corpus/images/` 目录存在，有图片文件（若书含图）
- [ ] BIRTH.md 4-C 节已记录 PDF 类型和提取工具
