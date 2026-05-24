---
id: RCH6-reference-page-enrich
group: RCH
wu: 40
diff_limit: 每轮≤5篇升档
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 按docs/参考文献词条建设工作流.md七步工作流将type=reference词条从stub/basic升档为standard；含外部调查路径/citation_type分流/BibTeX规范/七节标准结构；2026-05 实践
tags: []
born: 2026-05-12---

# RCH6 reference-page-enrich — 参考文献词条标准化升档

**定义**：按已沉淀的七步工作流将 `type=reference` 词条从 stub/basic 升档为 standard，包含外部调查内容提要、corpus_search 搜索本书引用、BibTeX 格式规范、affiliation 推断等参考文献词条特有操作。

## 与通用 RCH1/RCH2 的区别

| 维度 | RCH1/RCH2 | RCH6 |
|------|-----------|------|
| 目标类型 | 任意类型词条 | type=reference 专用 |
| 内容来源 | 书中 corpus 为主 | 外部调查（Wikipedia/arXiv）为主 |
| 必要节结构 | 通用 | 七节固定结构 |
| BibTeX | 无 | 必填（按 citation_type 分流） |
| 质量门 | 通用分数 | 含 BibTeX/affiliation 专项核查 |

## 七步工作流

```
步骤1：诊断现状
  - 确认 citation_type（book/article/arxiv/thesis/chapter）
  - 检查 label 中是否含 [C][J][M] 等引用格式标记（需清理）
  - 检查 aliases 是否含完整原始标题

步骤2：按 citation_type 选外部调查来源
  book     → Wikipedia（中文优先）+ Google Books + 豆瓣读书
  article  → ACM DL / IEEE Xplore 摘要
  arxiv    → arXiv 页面摘要
  thesis   → ProQuest Dissertations
  chapter  → 所在书籍的 Wikipedia + 对应章节描述

步骤3：撰写内容提要
  - 200-400字中文，分2-3段
  - 段落1：核心主张/贡献
  - 段落2：研究方法/关键结论
  - 段落3（可选）：历史影响/后续发展
  - 不超过250字/段

步骤4：corpus_search 搜索本书引用
  WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "书名/论文名/作者" --max 20
  对每个结果评估是否为实质引用（非过路提及），转为 blockquote + PN

步骤5：补涉及概念节
  提取文献中出现的技术概念/人物/事件，以红链/蓝链 bullet 列出
  至少3个涉及概念，未建页的用红链（[[未有页面的词条]]）

步骤6：补关联页面节
  列出与此文献密切关联的 wiki 页面（作者人物页、相关系统页等）

步骤7：精修 frontmatter + 写入验证
  doi, arxiv, has_chinese, tags（paper 或 book）, affiliation
  compute_quality.py 验证 quality_score 达到 standard 门槛
```

## 七节标准结构

```markdown
# {文献标题}

## 完整引用

{APA格式引用}

```bibtex
@book{...}
```

## 内容提要

[200-400字中文摘要]（外部调查结果）

## 涉及概念

- [[概念A]]：简短说明
- [[概念B]]：简短说明

## 本书引用

> [原文引用段落]（NNN-PPP）

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 关联页面

- [[人物A]]（作者）
- [[系统B]]（相关系统）

## 参见

- [[同主题文献]]
```

## BibTeX 格式规范（按 citation_type）

```bibtex
# book
@book{slug, author={...}, title={...}, publisher={...}, year={...}, isbn={...}}

# article（期刊论文）
@article{slug, author={...}, title={...}, journal={...}, year={...}, doi={...}}

# arxiv（预印本）
@misc{slug, author={...}, title={...}, year={...}, archivePrefix={arXiv}, eprint={...}}

# inproceedings（会议论文）
@inproceedings{slug, author={...}, title={...}, booktitle={...}, year={...}}

# thesis（学位论文）
@phdthesis{slug, author={...}, title={...}, school={...}, year={...}}
```

## WU 说明

40 WU（外部调查 10 WU + corpus搜索 10 WU + 内容撰写 10 WU + BibTeX/frontmatter 5 WU + 验证 5 WU）。