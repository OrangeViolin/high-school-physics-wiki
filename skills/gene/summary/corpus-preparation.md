# 语料准备类基因总览

汇总所有与**文本获取、清洗、校勘、结构化**相关的基因。

这类基因的共同特征：**输入是原始文件（PDF/epub/扫描件），输出是干净、结构化、编号完整的语料库**，是 wiki 建设的地基。在任何词条创建或知识抽取开始之前，必须先完成本阶段。

---

## 阶段一：文本获取与转换

将原始文件转为可处理的纯文本。

| 基因 | 简名 | 一句话定义 |
|------|------|-----------|
| [PRE17](../PRE17-pdf-dual-extract.md) | pdf-dual-extract | PDF 双路径提取：同时走文本层和 OCR 层，对比差异，产出最优文本 |
| [PRE19](../PRE19-epub-to-txt.md) | epub-to-txt | epub 语料文本提取：解包 epub，提取正文并规范化章节结构 |
| [PRE16](../PRE16-image-table-transcription.md) | image-table-transcription | 图片表格转录：将扫描图表转为 Markdown 表格，保留行列语义 |

**执行顺序**：PRE17 / PRE19（任选一路）→ PRE16（如有图片表格）

---

## 阶段二：文本清洗与修复

消除 OCR 噪音、格式碎片、平台转换带来的结构性错误。

| 基因 | 简名 | 一句话定义 |
|------|------|-----------|
| [PRE9](../PRE9-corpus-ocr-qa.md) | corpus-ocr-qa | 语料 OCR 质量保证：系统性检测 OCR 错误率，输出问题位置报告 |
| [COR10](../COR10-ocr-character-repair.md) | ocr-character-repair | OCR 错字修复：LLM 上下文感知检测形近字、漏字，产出 diff 报告供人工审核 |
| [PRE6](../PRE6-corpus-linebreak-repair.md) | corpus-linebreak-repair | PDF 伪换行修复：合并 PDF 提取时产生的句中断行 |
| [PRE18](../PRE18-heading-structure-rebuild.md) | heading-structure-rebuild | 标题层级重建：恢复 PDF 提取后丢失的 H1/H2/H3 层次结构 |
| [PRE12](../PRE12-normalize-pandoc-spans.md) | normalize-pandoc-spans | Pandoc span 规范化：清理 Pandoc 转换遗留的冗余 HTML span 标签 |
| [PRE13](../PRE13-normalize-fig-blocks.md) | normalize-fig-blocks | 图注块规范化：将散落的图片+说明文字统一为语义图注块 |
| [PRE14](../PRE14-normalize-table-blocks.md) | normalize-table-blocks | 表格块规范化：将非标准表格统一为 Markdown 表格格式 |
| [PRE10](../PRE10-dialogue-visual-format.md) | dialogue-visual-format | 对话/引文格式标准化：统一长对话缩进、引文块格式 |
| [PRE15](../PRE15-image-qa.md) | corpus-image-qa | 图片质量检查：检测语料中图片的完整性、分辨率和可读性 |

**执行顺序**：PRE9（诊断）→ COR10（字级修复）→ PRE6 → PRE18 → PRE12/PRE13/PRE14/PRE10（格式规范化）→ PRE15（图片核查）

---

## 阶段三：古籍专项校勘

针对古籍文本的文字层质量保障，现代文献可跳过本阶段。

| 基因 | 简名 | 一句话定义 |
|------|------|-----------|
| [COR2](../COR2-multi-version-collation.md) | multi-version-collation | 多版本互校：对照多个权威版本，确定异体字/通假字/疑难处的定本文字 |
| [COR5](../COR5-orthography-convert.md) | orthography-convert | 繁简/异体字处理：繁简转换与异体字统一，建立规范化映射表 |
| [COR6](../COR6-punctuation-collation.md) | punctuation-collation | 句读和标点校勘：AI 辅助断句、已标点版本质量反思、标点规范确定 |
| [COR4](../COR4-phonetic-annotate.md) | phonetic-annotate | 拼音标注：为特殊读音字词标注拼音，处理多音字消歧，使用 `<ruby>` 标签 |
| [COR7](../COR7-classical-translate.md) | classical-translate | 文言白话翻译：按段落（PN）将古籍翻译为现代白话，保持语义准确 |
| [COR3](../COR3-table-collation.md) | table-collation | 表格校勘：年表/世家类章节的表格数据与原文一致性校对 |
| [COR8](../COR8-annotation-symbol-lint.md) | annotation-symbol-lint | 标注符号合规检查：确保标注符号（〖〗⟦⟧等）与标点、Markdown 完全分离 |
| [COR1](../COR1-text-integrity-lint.md) | text-integrity-lint | 标注完整性验证：去除所有标注符号后，检查文本是否与原始底本逐字相同（P0 质量门禁） |
| [COR9](../COR9-offline-citation-integrity.md) | offline-citation-integrity | 离线引文真实性检测：核查语料中引用是否真实存在于本地文件，排除幻觉引文 |

**执行顺序**：COR2（定本）→ COR5（字形统一）→ COR6（句读）→ COR4（拼音）→ COR7（翻译，可选）→ COR3（表格）→ COR8（标注符号）→ COR1（完整性门禁）→ COR9（引文核查）

---

## 阶段四：语料结构化

将连续文本切分为带编号的可检索单元，建立 wiki 全程依赖的底层索引。

| 基因 | 简名 | 一句话定义 |
|------|------|-----------|
| [PRE8](../PRE8-chapter-semantic-sectioning.md) | chapter-semantic-sectioning | 章节语义分节：按叙事/逻辑边界在章节内划分语义小节 |
| [PRE2](../PRE2-split-long-paragraph.md) | split-long-paragraph | 超长段落拆分：将超过阈值的段落按语义边界拆为适合 PN 编号的单元 |
| [PRE7](../PRE7-chapter-pn-assign.md) | chapter-pn-assign | 章节 PN 编号标注：对全量章节页进行段落编号（PN）全量标注，建立引文坐标系 |
| [PRE20](../PRE20-build-pn-source.md) | build-pn-source | 构建 PN 统一检索源：整合所有章节的 PN 段落，建立统一检索接口 |
| [PRE1](../PRE1-build-sentence-index.md) | build-sentence-index | 句子库构建：将 PN 段落进一步拆分为句子级索引，支持精确引文检索 |
| [SRH1](../SRH1-build-fts-index.md) | build-fts-index | 全文搜索索引构建：基于句子库建立全文搜索（FTS）索引，支持 wiki 内语义检索 |

**执行顺序**：PRE8（分节）→ PRE2（拆段）→ PRE7（PN 编号）→ PRE20（检索源）→ PRE1（句子库）→ SRH1（FTS 索引）

---

## 全阶段流程图

```
原始文件（PDF/epub/扫描）
    │
    ▼ 阶段一：获取与转换
PRE17 / PRE19 → PRE16
    │
    ▼ 阶段二：清洗与修复
PRE9 → COR10 → PRE6 → PRE18 → PRE12/13/14/10 → PRE15
    │
    ▼ 阶段三：古籍校勘（古籍专用）
COR2 → COR5 → COR6 → COR4 → COR7 → COR3 → COR8 → COR1 → COR9
    │
    ▼ 阶段四：结构化
PRE8 → PRE2 → PRE7 → PRE20 → PRE1 → SRH1
    │
    ▼
语料库就绪 → 进入知识抽取阶段
```

---

## 使用指南

### 最小化路径（现代文献 / 电子书）

```
PRE19 → PRE6 → PRE18 → PRE7 → PRE1 → SRH1
```

### 完整路径（古籍扫描版）

```
PRE17 → PRE9 → COR10 → PRE6 → PRE18 → PRE12~14 →
COR2 → COR5 → COR6 → COR1 →
PRE8 → PRE2 → PRE7 → PRE20 → PRE1 → SRH1
```

### 选择指南

| 场景 | 推荐基因 |
|------|---------|
| PDF 电子版（文字层完整） | PRE17 → PRE6 → PRE18 |
| PDF 扫描版（OCR 来源） | PRE9 → COR10 → PRE6 |
| epub 来源 | PRE19 → PRE12 |
| 古籍版本存疑 | COR2 → COR5 → COR6 |
| 建立引文系统 | PRE7 → PRE20 → PRE1 |
| 支持全文搜索 | SRH1（依赖 PRE1 完成） |
